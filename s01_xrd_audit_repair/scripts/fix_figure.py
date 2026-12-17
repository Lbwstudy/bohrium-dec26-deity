#!/usr/bin/env python3
"""S01: XRD Figure Audit & Repair (fix_figure.py <pkg_dir> <out_dir>).

Audits a two-panel XRD SVG template against ground-truth data.json:
1. Sample names (swapped or misspelled sample labels)
2. Peak annotations (2theta values and (hkl) Miller indices)
3. PDF standard card numbers & phase names
4. Legend swatch colors vs experimental curve stroke colors
Preserves all experimental curve geometry byte-for-byte (verified via SHA-256).
Outputs: figure.svg, figure.png, issues.json, result.json.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)


def local_name(el: ET.Element) -> str:
    return el.tag.split("}", 1)[-1] if "}" in el.tag else el.tag


def norm_color(c: str) -> str:
    c = (c or "").strip().upper()
    if len(c) == 4 and c.startswith("#"):
        return "#" + "".join(ch * 2 for ch in c[1:])
    return c


def parse_style(style: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for part in (style or "").split(";"):
        if ":" in part:
            k, v = part.split(":", 1)
            out[k.strip().lower()] = v.strip()
    return out


def get_attr_or_style(el: ET.Element, key: str) -> str:
    v = el.attrib.get(key, "").strip()
    if v:
        return v
    return parse_style(el.attrib.get("style", "")).get(key.lower(), "")


def set_color_attr(el: ET.Element, key: str, new_col: str) -> None:
    if key in el.attrib:
        el.attrib[key] = new_col
    st = parse_style(el.attrib.get("style", ""))
    if key.lower() in st:
        st[key.lower()] = new_col
        el.attrib["style"] = "; ".join(f"{k}: {v}" for k, v in st.items())
    elif key not in el.attrib:
        el.attrib[key] = new_col


def set_text(el: ET.Element, new_txt: str) -> None:
    for ch in list(el):
        el.remove(ch)
    el.text = new_txt


def curve_geometry_sha256(root: ET.Element) -> str:
    """Hash all experimental XRD curve <path>/<polyline> geometry (d, points)."""
    h = hashlib.sha256()
    for el in root.iter():
        ln = local_name(el)
        if ln not in ("path", "polyline"):
            continue
        eid = (el.attrib.get("id") or "").lower()
        cls = (el.attrib.get("class") or "").lower()
        role = (el.attrib.get("data-role") or "").lower()
        if "curve" in eid or "xrd" in eid or "sample" in eid or "curve" in cls or role == "xrd-curve" or el.attrib.get("data-sample"):
            d = el.attrib.get("d", "").strip()
            pts = el.attrib.get("points", "").strip()
            h.update(f"{eid}|{ln}|{d}|{pts}\n".encode("utf-8"))
    return h.hexdigest()


def parse_xy(el: ET.Element) -> tuple[float, float]:
    try:
        x = float(re.sub(r"[^0-9.\-+eE]", "", el.attrib.get("x", "0")) or 0.0)
    except ValueError:
        x = 0.0
    try:
        y = float(re.sub(r"[^0-9.\-+eE]", "", el.attrib.get("y", "0")) or 0.0)
    except ValueError:
        y = 0.0
    return x, y


def export_svg_to_png(svg_path: Path, png_path: Path, pkg_dir: Path) -> str:
    """Use pkg_dir/tools/svg2png.py if present, else rsvg-convert / cairosvg / pymupdf."""
    png_path.parent.mkdir(parents=True, exist_ok=True)
    tool = pkg_dir / "tools" / "svg2png.py"
    if tool.is_file():
        for cmd in (
            [sys.executable, "-B", str(tool), str(svg_path), str(png_path)],
            [sys.executable, "-B", str(tool), "--svg", str(svg_path), "--png", str(png_path)],
        ):
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            if p.returncode == 0 and png_path.is_file() and png_path.stat().st_size > 400:
                return "tools/svg2png.py"
    rsvg = shutil.which("rsvg-convert")
    if rsvg:
        p = subprocess.run([rsvg, "-f", "png", "-d", "200", "-p", "200", "-o", str(png_path), str(svg_path)], capture_output=True, timeout=60)
        if p.returncode == 0 and png_path.is_file() and png_path.stat().st_size > 400:
            return "rsvg-convert"
    try:
        import cairosvg  # type: ignore
        cairosvg.svg2png(url=str(svg_path), write_to=str(png_path), dpi=200)
        if png_path.is_file() and png_path.stat().st_size > 400:
            return "cairosvg"
    except Exception:
        pass
    import pymupdf  # type: ignore
    if hasattr(pymupdf, "TOOLS"):
        pymupdf.TOOLS.mupdf_display_errors(False)
    doc = pymupdf.open(str(svg_path))
    doc[0].get_pixmap(matrix=pymupdf.Matrix(2.5, 2.5), alpha=False).save(str(png_path))
    doc.close()
    return "pymupdf"


def audit_and_fix(pkg_dir: Path, out_dir: Path) -> dict[str, Any]:
    svg_in = pkg_dir / "figure.svg"
    data_in = pkg_dir / "data.json"
    if not svg_in.is_file() or not data_in.is_file():
        raise FileNotFoundError(f"Missing figure.svg or data.json in {pkg_dir}")

    data = json.loads(data_in.read_text(encoding="utf-8-sig"))
    tree = ET.parse(svg_in)
    root = tree.getroot()
    geom_before = curve_geometry_sha256(root)

    samples = data.get("samples") or data.get("curves") or data.get("patterns") or []
    peaks = data.get("peaks") or data.get("reflections") or data.get("annotations") or []
    cards = data.get("pdf_cards") or data.get("reference_cards") or data.get("standards") or data.get("cards") or []

    sample_by_id = {str(s.get("id") or f"s{i+1}"): s for i, s in enumerate(samples)}
    sample_names = [str(s.get("name") or s.get("label") or "") for s in samples]
    sample_colors = {str(s.get("name") or s.get("label") or ""): norm_color(str(s.get("color") or "")) for s in samples}

    issues: list[dict[str, Any]] = []
    checked = 0

    # Collect all <text> elements
    text_elems = [el for el in root.iter() if local_name(el) == "text"]

    # 1. Audit & fix Sample Labels
    for el in text_elems:
        eid = el.attrib.get("id", "")
        role = (el.attrib.get("data-role") or "").lower()
        sid = el.attrib.get("data-sample-id") or ""
        txt = "".join(el.itertext()).strip()
        if not txt:
            continue
        if role == "sample-label" or sid in sample_by_id or eid.startswith("sample-label-"):
            checked += 1
            if not sid and eid.startswith("sample-label-"):
                sid = eid.replace("sample-label-", "", 1)
            if sid in sample_by_id:
                exp = str(sample_by_id[sid].get("name") or sample_by_id[sid].get("label") or "")
                if exp and txt != exp:
                    set_text(el, exp)
                    issues.append({
                        "id": f"iss_{len(issues)+1}", "category": "sample_label",
                        "element_id": eid, "before": txt, "after": exp, "expected": exp,
                        "fixed": True, "evidence": f"data.json samples[{sid}].name",
                    })

    # 2. Audit & fix Peak Annotations (2theta and (hkl))
    for el in text_elems:
        eid = el.attrib.get("id", "")
        role = (el.attrib.get("data-role") or "").lower()
        pid = el.attrib.get("data-peak-id") or ""
        txt = "".join(el.itertext()).strip()
        if not txt:
            continue
        if role == "peak-label" or pid or eid.startswith("peak-label-"):
            checked += 1
            # Match peak by data-peak-id or nearest 2theta / index
            matched_pk = None
            if pid:
                matched_pk = next((p for p in peaks if str(p.get("id", "")) == pid), None)
            if matched_pk is None and eid.startswith("peak-label-"):
                tail = eid.replace("peak-label-", "", 1)
                matched_pk = next((p for p in peaks if str(p.get("id", "")) == tail), None)
                if matched_pk is None and tail.isdigit():
                    idx = int(tail) - 1
                    if 0 <= idx < len(peaks):
                        matched_pk = peaks[idx]
            if matched_pk is not None:
                exp_lbl = str(matched_pk.get("label") or "")
                if not exp_lbl:
                    hkl = str(matched_pk.get("hkl") or "").strip()
                    tt = matched_pk.get("two_theta") or matched_pk.get("2theta") or matched_pk.get("x")
                    exp_lbl = f"{hkl} ({tt}°)" if (hkl and tt is not None) else (hkl or f"{tt}°")
                if exp_lbl and txt != exp_lbl:
                    set_text(el, exp_lbl)
                    issues.append({
                        "id": f"iss_{len(issues)+1}", "category": "peak_label",
                        "element_id": eid, "before": txt, "after": exp_lbl, "expected": exp_lbl,
                        "fixed": True, "evidence": f"data.json peaks[{matched_pk.get('id', '')}]",
                    })

    # 3. Audit & fix PDF Standard Card Numbers & Phase Names
    for el in text_elems:
        eid = el.attrib.get("id", "")
        role = (el.attrib.get("data-role") or "").lower()
        cid = el.attrib.get("data-card-id") or ""
        txt = "".join(el.itertext()).strip()
        if not txt:
            continue
        if role == "pdf-card-label" or cid or eid.startswith("card-label-") or "PDF#" in txt or "JCPDS" in txt:
            checked += 1
            matched_c = None
            if cid:
                matched_c = next((c for c in cards if str(c.get("id", "")) == cid), None)
            if matched_c is None and eid.startswith("card-label-"):
                tail = eid.replace("card-label-", "", 1)
                matched_c = next((c for c in cards if str(c.get("id", "")) == tail), None)
                if matched_c is None and tail.isdigit() and int(tail) - 1 < len(cards):
                    matched_c = cards[int(tail) - 1]
            if matched_c is None and len(cards) == 1:
                matched_c = cards[0]
            if matched_c is not None:
                exp_c = str(matched_c.get("label") or "")
                if not exp_c:
                    phase = str(matched_c.get("phase") or matched_c.get("name") or "")
                    cnum = str(matched_c.get("card_no") or matched_c.get("pdf_no") or matched_c.get("number") or "")
                    exp_c = f"{phase} (PDF#{cnum})" if (phase and cnum) else (cnum or phase)
                if exp_c and txt != exp_c:
                    set_text(el, exp_c)
                    issues.append({
                        "id": f"iss_{len(issues)+1}", "category": "pdf_card",
                        "element_id": eid, "before": txt, "after": exp_c, "expected": exp_c,
                        "fixed": True, "evidence": f"data.json pdf_cards[{matched_c.get('id', '')}]",
                    })

    # 4. Audit & fix Legend Swatch Colors vs Sample Curve Colors
    for el in root.iter():
        eid = el.attrib.get("id", "")
        role = (el.attrib.get("data-role") or "").lower()
        sid = el.attrib.get("data-sample-id") or ""
        if role == "legend-swatch" or eid.startswith("legend-swatch-"):
            checked += 1
            if not sid and eid.startswith("legend-swatch-"):
                sid = eid.replace("legend-swatch-", "", 1)
            if sid in sample_by_id:
                exp_col = norm_color(str(sample_by_id[sid].get("color") or ""))
                cur_col = norm_color(get_attr_or_style(el, "stroke") or get_attr_or_style(el, "fill"))
                if exp_col and cur_col and cur_col != exp_col:
                    attr_k = "stroke" if get_attr_or_style(el, "stroke") else "fill"
                    set_color_attr(el, attr_k, exp_col)
                    issues.append({
                        "id": f"iss_{len(issues)+1}", "category": "legend_color",
                        "element_id": eid, "before": cur_col, "after": exp_col, "expected": exp_col,
                        "fixed": True, "evidence": f"data.json samples[{sid}].color",
                    })

    geom_after = curve_geometry_sha256(root)
    geom_ok = (geom_before == geom_after)
    if not geom_ok:
        raise RuntimeError("Experimental XRD curve geometry changed during repair!")

    out_dir.mkdir(parents=True, exist_ok=True)
    out_svg = out_dir / "figure.svg"
    out_png = out_dir / "figure.png"
    out_issues = out_dir / "issues.json"
    out_result = out_dir / "result.json"

    tree.write(str(out_svg), encoding="utf-8", xml_declaration=True)
    backend = export_svg_to_png(out_svg, out_png, pkg_dir)

    issues_payload = {
        "total_checked": checked,
        "issues_found": len(issues),
        "issues_fixed": sum(1 for i in issues if i.get("fixed")),
        "curve_geometry_preserved": geom_ok,
        "issues": issues,
    }
    out_issues.write_text(json.dumps(issues_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    result_payload = {
        "skill": "xrd-figure-audit-repair-skill",
        "challenge_id": "xrd-60bd1981",
        "status": "completed",
        "artifacts": {
            "figure_svg": str(out_svg),
            "figure_png": str(out_png),
            "issues_json": str(out_issues),
        },
        "metrics": {
            "total_checked": checked,
            "issues_found": len(issues),
            "issues_fixed": issues_payload["issues_fixed"],
            "curve_geometry_preserved": geom_ok,
            "png_backend": backend,
        },
        "limitations": [],
    }
    out_result.write_text(json.dumps(result_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return result_payload


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit and repair two-panel XRD SVG package against data.json.")
    parser.add_argument("pkg_dir", help="Input XRD figure package directory (contains figure.svg, data.json)")
    parser.add_argument("out_dir", help="Output directory for figure.svg, figure.png, issues.json, result.json")
    args = parser.parse_args()
    res = audit_and_fix(Path(args.pkg_dir), Path(args.out_dir))
    print(json.dumps({"ok": True, **res["metrics"]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
