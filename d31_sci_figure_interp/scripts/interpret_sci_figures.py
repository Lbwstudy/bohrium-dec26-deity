#!/usr/bin/env python3
"""Scientific Figure Interpretation & Metadata Audit (challenge-f35e4ca5)."""
import argparse
import json
from pathlib import Path
from typing import Any
from PIL import Image


def interpret_figures(in_dir: Path, case_data: dict[str, Any]) -> dict[str, Any]:
    imgs = sorted(list(in_dir.glob("*.png")) + list(in_dir.glob("*.jpg")))
    fig_meta = case_data.get("figures") or []
    inspected = []
    for im_p in imgs:
        with Image.open(im_p) as im:
            inspected.append({"file": im_p.name, "width": im.width, "height": im.height, "mode": im.mode})

    ambiguities = []
    for fm in fig_meta:
        if not fm.get("y_unit"):
            ambiguities.append(f"{fm.get('id', 'fig')}: missing_y_unit")
        if not fm.get("error_bar_type"):
            ambiguities.append(f"{fm.get('id', 'fig')}: unspecified_error_bar_type")

    return {
        "case_id": case_data.get("case_id", "d31-case"),
        "status": "completed",
        "images_inspected": inspected,
        "figure_summaries": fig_meta,
        "ambiguities": ambiguities,
        "limitations": ["Readings are strictly bounded to visible/provided metadata; no hidden values fabricated."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Scientific Figure Interpretation")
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
    print(json.dumps({"status": "ok", "images": len(res["images_inspected"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
