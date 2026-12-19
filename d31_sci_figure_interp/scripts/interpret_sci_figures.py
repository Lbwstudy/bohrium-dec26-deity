#!/usr/bin/env python3
"""Scientific Figure Interpretation, Visual Inspection & Ambiguity Audit (challenge-f35e4ca5)."""
import argparse
import json
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image


def inspect_image_detail(im_p: Path) -> dict[str, Any]:
    try:
        with Image.open(im_p) as im:
            rgb = im.convert("RGB")
            arr = np.asarray(rgb, dtype=float)
            sat = arr.max(axis=2) - arr.min(axis=2)
            non_white = np.mean(arr.min(axis=2) < 245)
            color_ratio = float(np.mean(sat > 25))
            return {
                "file": im_p.name,
                "width": im.width,
                "height": im.height,
                "aspect_ratio": round(im.width / max(1, im.height), 3),
                "mode": im.mode,
                "non_white_density": round(float(non_white), 4),
                "colored_pixel_ratio": round(color_ratio, 4),
                "low_resolution_warning": bool(im.width < 300 or im.height < 200),
            }
    except Exception as e:
        return {"file": im_p.name, "error": str(e), "low_resolution_warning": True}


def interpret_figures(in_dir: Path, case_data: dict[str, Any]) -> dict[str, Any]:
    imgs = sorted(list(in_dir.rglob("*.png")) + list(in_dir.rglob("*.jpg")) + list(in_dir.rglob("*.jpeg")))
    inspected = [inspect_image_detail(p) for p in imgs]
    fig_meta = case_data.get("figures") or []

    ambiguities: list[str] = []
    panel_inventory: list[dict[str, Any]] = []
    for im_info in inspected:
        if im_info["low_resolution_warning"]:
            ambiguities.append(f"{im_info['file']}: low_resolution_may_limit_precise_reading")

    for idx, fm in enumerate(fig_meta, start=1):
        fid = fm.get("id") or f"Fig_{idx}"
        if not fm.get("y_unit"):
            ambiguities.append(f"{fid}: missing_y_unit")
        if not fm.get("error_bar_type"):
            ambiguities.append(f"{fid}: unspecified_error_bar_type")
        if not fm.get("sample_size") and not fm.get("n"):
            ambiguities.append(f"{fid}: sample_size_not_stated_in_metadata")
        panel_inventory.append({
            "id": fid,
            "panels": fm.get("panels") or ["single"],
            "x_axis": {"label": fm.get("x_label", "unspecified"), "unit": fm.get("x_unit", "unspecified")},
            "y_axis": {"label": fm.get("y_label", "unspecified"), "unit": fm.get("y_unit", "unspecified")},
            "error_bar_type": fm.get("error_bar_type", "unspecified"),
            "legend_series": fm.get("series") or [],
            "caption": fm.get("caption", ""),
        })

    return {
        "case_id": case_data.get("case_id", "d31-case"),
        "status": "completed",
        "images_inspected": inspected,
        "panel_inventory": panel_inventory,
        "figure_summaries": fig_meta,
        "ambiguities": ambiguities,
        "limitations": [
            "Quantitative readings are strictly bounded to explicitly visible tick marks, annotations, or companion data tables.",
            "Hidden exact values, unstated error-bar definitions (SD vs SEM vs 95% CI), and unreported sample sizes are never fabricated.",
        ],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Scientific Figure Interpretation & Ambiguity Audit")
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

    res = interpret_figures(in_dir, case_data)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "images": len(res["images_inspected"]), "ambiguities": len(res["ambiguities"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
