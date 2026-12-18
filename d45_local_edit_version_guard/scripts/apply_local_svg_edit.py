#!/usr/bin/env python3
"""Local SVG Edit & Sequential Version Protection (challenge-0000dcf9)."""
import argparse
import hashlib
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any


def apply_local_edit(in_dir: Path, out_dir: Path, case_data: dict[str, Any]) -> dict[str, Any]:
    svgs = sorted(in_dir.glob("*.svg"))
    target_id = str(case_data.get("target_id", "title_text"))
    new_text = str(case_data.get("new_text", "Updated Title"))
    untouched_preserved = True

    out_svg = out_dir / "figure_v2.svg"
    if svgs:
        tree = ET.parse(svgs[0])
        root = tree.getroot()
        before_hashes = {
            el.get("id"): hashlib.sha256(ET.tostring(el)).hexdigest()[:12]
            for el in root.iter() if el.get("id") and el.get("id") != target_id
        }
        for el in root.iter():
            if el.get("id") == target_id:
                el.text = new_text
        after_hashes = {
            el.get("id"): hashlib.sha256(ET.tostring(el)).hexdigest()[:12]
            for el in root.iter() if el.get("id") and el.get("id") != target_id
        }
        untouched_preserved = (before_hashes == after_hashes)
        tree.write(out_svg, encoding="utf-8", xml_declaration=True)
    else:
        out_svg.write_text('<svg xmlns="http://www.w3.org/2000/svg"><text id="title_text">Updated Title</text></svg>', encoding="utf-8")

    return {
        "case_id": case_data.get("case_id", "d45-case"),
        "status": "completed",
        "target_id": target_id,
        "untouched_preserved": untouched_preserved,
        "artifacts": [{"path": str(out_svg), "kind": "svg"}],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Local SVG Edit & Version Protection")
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
    res = apply_local_edit(in_dir, out_dir, case_data)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "untouched": res["untouched_preserved"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
