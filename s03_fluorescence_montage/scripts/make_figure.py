#!/usr/bin/env python3
"""S03: Multi-Channel 16-bit Fluorescence Microscopy Montage & Scale Bar (make_figure.py <input_dir> <out_dir>)."""

from __future__ import annotations

import argparse
import base64
import io
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageSequence

SVG_NS = "http://www.w3.org/2000/svg"

CHANNEL_LUT = {
    "blue": (0.0, 0.45, 1.0),
    "dapi": (0.0, 0.45, 1.0),
    "green": (0.0, 1.0, 0.2),
    "gfp": (0.0, 1.0, 0.2),
    "fitc": (0.0, 1.0, 0.2),
    "red": (1.0, 0.15, 0.15),
    "rfp": (1.0, 0.15, 0.15),
    "tritc": (1.0, 0.15, 0.15),
    "magenta": (1.0, 0.2, 1.0),
    "cy5": (1.0, 0.2, 1.0),
    "cyan": (0.0, 0.95, 1.0),
    "yellow": (1.0, 0.95, 0.1),
    "gray": (1.0, 1.0, 1.0),
}


def hex_to_unit_rgb(h: str) -> tuple[float, float, float]:
    s = h.strip().lstrip("#")
    if len(s) == 6:
        return int(s[0:2], 16) / 255.0, int(s[2:4], 16) / 255.0, int(s[4:6], 16) / 255.0
    return (1.0, 1.0, 1.0)


def resolve_lut(color_spec: str) -> tuple[float, float, float]:
    s = (color_spec or "gray").strip().lower()
    if s.startswith("#"):
        return hex_to_unit_rgb(s)
    for k, rgb in CHANNEL_LUT.items():
        if k in s:
            return rgb
    return (1.0, 1.0, 1.0)


def read_tiff_and_meta(tiff_path: Path) -> tuple[list[np.ndarray], dict[str, Any]]:
    """Read multi-page 16-bit TIFF preserving uint16 values and OME-XML / sidecar JSON metadata."""
    meta: dict[str, Any] = {"pixel_size_um": None, "bit_depth": 16, "channels": []}
    sidecar = tiff_path.with_suffix(".json")
    if sidecar.is_file():
        sc = json.loads(sidecar.read_text(encoding="utf-8-sig"))
        ps = sc.get("pixel_size_um") or sc.get("physical_size_x")
        if ps:
            meta["pixel_size_um"] = float(ps)
        if sc.get("bit_depth"):
            meta["bit_depth"] = int(sc["bit_depth"])
        if sc.get("channels"):
            meta["channels"] = list(sc["channels"])

    pages: list[np.ndarray] = []
    with Image.open(tiff_path) as im:
        desc = im.tag_v2.get(270, "") if hasattr(im, "tag_v2") else ""
        if isinstance(desc, bytes):
            desc = desc.decode("utf-8", errors="replace")
        if desc and "<OME" in desc:
            try:
                root = ET.fromstring(desc)
                px_el = next((e for e in root.iter() if e.tag.endswith("Pixels")), None)
                if px_el is not None:
                    psx = px_el.attrib.get("PhysicalSizeX")
                    unit = (px_el.attrib.get("PhysicalSizeXUnit") or "um").lower()
                    if psx and meta["pixel_size_um"] is None:
                        val = float(psx)
                        meta["pixel_size_um"] = val / 1000.0 if "nm" in unit else val
                chs = [e.attrib.get("Name", "") for e in root.iter() if e.tag.endswith("Channel") and e.attrib.get("Name")]
                if chs and not meta["channels"]:
                    meta["channels"] = chs
            except Exception:
                pass
        for frame in ImageSequence.Iterator(im):
            arr = np.asarray(frame)
            if arr.ndim == 3:
                arr = arr[:, :, 0]
            pages.append(arr.astype(np.float64))
            if arr.dtype == np.uint8:
                meta["bit_depth"] = 8
    return pages, meta


def main() -> int:
    parser = argparse.ArgumentParser(description="Build multi-channel fluorescence microscopy montage with unified display range and scale bar.")
    parser.add_argument("input_dir", help="Input directory containing figure.json and TIFFs")
    parser.add_argument("out_dir", help="Output directory")
    args = parser.parse_args()

    in_dir, out_dir = Path(args.input_dir), Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    cfg = json.loads((in_dir / "figure.json").read_text(encoding="utf-8-sig"))

    samples_cfg = cfg.get("samples") or []
    channels_cfg = cfg.get("channels") or []
    include_merge = bool(cfg.get("include_merge", True))
    scale_bar_um = float(cfg.get("scale_bar_um") or 20.0)
    explicit_ranges = cfg.get("display_ranges") or {}

    # Load all sample TIFFs
    loaded: list[dict[str, Any]] = []
    for sc in samples_cfg:
        tp = in_dir / str(sc.get("file") or sc.get("tiff") or "")
        pages, tmeta = read_tiff_and_meta(tp)
        ps_um = float(sc.get("pixel_size_um") or tmeta["pixel_size_um"] or cfg.get("pixel_size_um") or 0.25)
        loaded.append({"cfg": sc, "pages": pages, "pixel_size_um": ps_um, "bit_depth": tmeta["bit_depth"], "meta_channels": tmeta["channels"]})

    n_ch = len(channels_cfg) if channels_cfg else max((len(s["pages"]) for s in loaded), default=1)
    ch_names = [str(channels_cfg[i].get("name") if i < len(channels_cfg) and isinstance(channels_cfg[i], dict) else f"Ch{i+1}") for i in range(n_ch)]
    ch_colors = [str(channels_cfg[i].get("color") if i < len(channels_cfg) and isinstance(channels_cfg[i], dict) else "gray") for i in range(n_ch)]

    # Unified per-channel display range across ALL samples
    display_ranges: dict[str, list[float]] = {}
    for ci, cname in enumerate(ch_names):
        if cname in explicit_ranges and len(explicit_ranges[cname]) == 2:
            display_ranges[cname] = [float(explicit_ranges[cname][0]), float(explicit_ranges[cname][1])]
        else:
            pooled = np.concatenate([s["pages"][ci].ravel() for s in loaded if ci < len(s["pages"])])
            vmin, vmax = float(np.percentile(pooled, 1.0)), float(np.percentile(pooled, 99.5))
            if vmax <= vmin:
                vmax = vmin + 1.0
            display_ranges[cname] = [round(vmin, 2), round(vmax, 2)]

    # Render SVG montage preserving exact aspect ratio
    col_labels = ch_names + (["Merge"] if include_merge else [])
    n_cols = len(col_labels)
    panel_w = 220.0
    gap = 12.0
    left_lbl_w = 110.0
    top_hdr_h = 44.0
    pad = 18.0

    row_heights: list[float] = []
    for s in loaded:
        h_px, w_px = s["pages"][0].shape
        row_heights.append(panel_w * (h_px / max(1, w_px)))

    svg_w = pad * 2 + left_lbl_w + n_cols * panel_w + (n_cols - 1) * gap
    svg_h = pad * 2 + top_hdr_h + sum(row_heights) + max(0, len(loaded) - 1) * gap

    parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="{SVG_NS}" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {svg_w:.1f} {svg_h:.1f}" width="{svg_w:.1f}" height="{svg_h:.1f}" font-family="Arial, Helvetica, DejaVu Sans, Noto Sans CJK SC, sans-serif">',
        f'<rect x="0" y="0" width="{svg_w:.1f}" height="{svg_h:.1f}" fill="#FFFFFF"/>',
    ]
    for ci, clbl in enumerate(col_labels):
        cx = pad + left_lbl_w + ci * (panel_w + gap) + panel_w / 2.0
        parts.append(f'<text x="{cx:.1f}" y="{pad + 26:.1f}" text-anchor="middle" font-size="13" font-weight="700" fill="#0F172A">{clbl}</text>')

    samples_info: list[dict[str, Any]] = []
    cur_y = pad + top_hdr_h
    for si, s in enumerate(loaded):
        ph_svg = row_heights[si]
        h_px, w_px = s["pages"][0].shape
        sname = str(s["cfg"].get("name") or s["cfg"].get("label") or f"Sample {si+1}")
        parts.append(f'<text x="{pad + left_lbl_w - 10:.1f}" y="{cur_y + ph_svg / 2.0 + 4:.1f}" text-anchor="end" font-size="12.5" font-weight="700" fill="#0F172A">{sname}</text>')

        merge_rgb = np.zeros((h_px, w_px, 3), dtype=np.float64)
        for ci in range(n_ch):
            if ci >= len(s["pages"]):
                continue
            arr = s["pages"][ci]
            vmin, vmax = display_ranges[ch_names[ci]]
            norm = np.clip((arr - vmin) / max(1e-6, vmax - vmin), 0.0, 1.0)
            lut = resolve_lut(ch_colors[ci])
            rgb = np.stack([norm * lut[0], norm * lut[1], norm * lut[2]], axis=-1)
            merge_rgb += rgb

            buf = io.BytesIO()
            Image.fromarray((np.clip(rgb, 0.0, 1.0) * 255.0).astype(np.uint8)).save(buf, format="PNG")
            b64 = base64.b64encode(buf.getvalue()).decode("ascii")
            px_x = pad + left_lbl_w + ci * (panel_w + gap)
            parts.append(f'<image x="{px_x:.1f}" y="{cur_y:.1f}" width="{panel_w:.1f}" height="{ph_svg:.1f}" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{b64}"/>')

        if include_merge:
            buf_m = io.BytesIO()
            Image.fromarray((np.clip(merge_rgb, 0.0, 1.0) * 255.0).astype(np.uint8)).save(buf_m, format="PNG")
            b64_m = base64.b64encode(buf_m.getvalue()).decode("ascii")
            mx = pad + left_lbl_w + n_ch * (panel_w + gap)
            parts.append(f'<image x="{mx:.1f}" y="{cur_y:.1f}" width="{panel_w:.1f}" height="{ph_svg:.1f}" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{b64_m}"/>')

        # Scale bar on last panel of row
        bar_px = scale_bar_um / s["pixel_size_um"]
        bar_svg_w = bar_px * (panel_w / max(1.0, float(w_px)))
        last_x = pad + left_lbl_w + (n_cols - 1) * (panel_w + gap)
        bx = last_x + panel_w - 12.0 - bar_svg_w
        by = cur_y + ph_svg - 14.0
        parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bar_svg_w:.1f}" height="4.0" fill="#FFFFFF"/>')
        parts.append(f'<text x="{bx + bar_svg_w / 2.0:.1f}" y="{by - 4.0:.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="#FFFFFF">{scale_bar_um:g} µm</text>')

        samples_info.append({
            "name": sname, "width_px": int(w_px), "height_px": int(h_px),
            "bit_depth": s["bit_depth"], "pixel_size_um": s["pixel_size_um"],
            "scale_bar_um": scale_bar_um, "scale_bar_px": round(bar_px, 2),
        })
        cur_y += ph_svg + gap

    parts.append("</svg>")
    out_svg = out_dir / "figure.svg"
    out_pdf = out_dir / "figure.pdf"
    out_png = out_dir / "figure.png"
    out_info = out_dir / "figure_info.json"
    out_res = out_dir / "result.json"

    out_svg.write_text("\n".join(parts) + "\n", encoding="utf-8")

    import pymupdf  # type: ignore
    if hasattr(pymupdf, "TOOLS"):
        pymupdf.TOOLS.mupdf_display_errors(False)
    doc = pymupdf.open(str(out_svg))
    out_pdf.write_bytes(doc.convert_to_pdf())
    pix = doc[0].get_pixmap(matrix=pymupdf.Matrix(300.0 / 72.0, 300.0 / 72.0), alpha=False)
    Image.frombytes("RGB", [pix.width, pix.height], pix.samples).save(str(out_png), dpi=(300, 300))
    doc.close()

    info_payload = {
        "channels": ch_names,
        "display_ranges": display_ranges,
        "include_merge": include_merge,
        "samples": samples_info,
    }
    out_info.write_text(json.dumps(info_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    res = {
        "skill": "fluorescence-montage-scalebar-skill",
        "challenge_id": "challenge-b4718418",
        "status": "completed",
        "artifacts": {
            "figure_svg": str(out_svg), "figure_pdf": str(out_pdf),
            "figure_png": str(out_png), "figure_info_json": str(out_info),
        },
        "metrics": {
            "sample_count": len(samples_info), "channel_count": n_ch,
            "display_ranges": display_ranges,
            "scale_bar_px_list": [s["scale_bar_px"] for s in samples_info],
        },
        "limitations": [],
    }
    out_res.write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"ok": True, **res["metrics"]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
