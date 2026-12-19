#!/usr/bin/env python3
"""Series Figure Asset & Style Unification with Rendered PNG Preview (challenge-c6011c12)."""
import argparse
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OKABE_ITO = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00"]


def unify_svgs(in_dir: Path, out_dir: Path, case_data: dict[str, Any]) -> dict[str, Any]:
    svgs = sorted(in_dir.rglob("*.svg"))
    unified_files = []
    for idx, sp in enumerate(svgs):
        tree = ET.parse(sp)
        root = tree.getroot()
        for el in root.iter():
            tag = el.tag.split("}")[-1]
            if tag == "text":
                el.set("font-family", "DejaVu Sans, Noto Sans CJK SC, sans-serif")
                el.set("font-size", "12")
            elif tag in ("path", "rect", "circle", "line"):
                if el.get("stroke") and el.get("stroke") != "none":
                    el.set("stroke", OKABE_ITO[idx % len(OKABE_ITO)])
                    el.set("stroke-width", "2")
        out_svg = out_dir / f"unified_{sp.name}"
        tree.write(out_svg, encoding="utf-8", xml_declaration=True)
        unified_files.append({"path": str(out_svg), "source": sp.name, "assigned_color": OKABE_ITO[idx % len(OKABE_ITO)]})

    # Render style-palette & asset summary PNG preview
    fig, ax = plt.subplots(figsize=(6.0, 2.2), dpi=200)
    for i, col in enumerate(OKABE_ITO):
        ax.add_patch(plt.Rectangle((i * 1.1, 0.2), 0.9, 0.6, color=col))
        ax.text(i * 1.1 + 0.45, 0.08, col, ha="center", va="top", fontsize=8)
    ax.set_xlim(-0.2, 5.6); ax.set_ylim(-0.1, 1.0); ax.axis("off")
    ax.set_title(f"Unified Series Palette & Typography ({len(unified_files)} SVG panels)", fontsize=10)
    prev_png = out_dir / "series_style_preview.png"
    fig.tight_layout(); fig.savefig(prev_png, dpi=200); plt.close(fig)

    reg_p = out_dir / "style_registry.json"
    reg_p.write_text(json.dumps({
        "palette": OKABE_ITO, "font_family": "DejaVu Sans, Noto Sans CJK SC, sans-serif",
        "font_size_px": 12, "stroke_width_px": 2, "preview_png": str(prev_png),
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    map_p = out_dir / "asset_stage_mapping.json"
    map_p.write_text(json.dumps({"unified_count": len(unified_files), "files": unified_files}, ensure_ascii=False, indent=2), encoding="utf-8")

    return {
        "case_id": case_data.get("case_id", "d43-case"),
        "status": "completed",
        "unified_files": unified_files,
        "style_registry": str(reg_p),
        "asset_stage_mapping": str(map_p),
        "artifacts": [{"path": str(prev_png), "kind": "png"}, {"path": str(reg_p), "kind": "json"}, {"path": str(map_p), "kind": "json"}],
        "limitations": ["Preserves editable SVG vector XML primitives while unifying typography, stroke widths, and Okabe-Ito colors."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Series Figure Asset & Style Unification")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--case-json", default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--out-dir", default="/app/output")
    args = ap.parse_args()
    in_dir = Path(args.input_dir)
    case_path = Path(args.case_json) if args.case_json else in_dir / "case.json"
    case_data = json.loads(case_path.read_text(encoding="utf-8")) if case_path.is_file() else {}
    out_dir = Path(args.out).parent if args.out else Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    res = unify_svgs(in_dir, out_dir, case_data)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "unified": len(res["unified_files"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
