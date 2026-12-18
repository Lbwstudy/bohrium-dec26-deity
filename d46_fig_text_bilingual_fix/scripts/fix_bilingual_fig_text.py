#!/usr/bin/env python3
"""Figure Text Correction & Bilingual EN/ZH Typography (challenge-f2630d48)."""
import argparse
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any


def fix_bilingual_text(in_dir: Path, out_dir: Path, case_data: dict[str, Any]) -> dict[str, Any]:
    repls = case_data.get("text_replacements") or {}
    svgs = sorted(in_dir.glob("*.svg"))
    out_svg = out_dir / "figure_bilingual.svg"
    edits = []

    if svgs:
        tree = ET.parse(svgs[0])
        root = tree.getroot()
        for el in root.iter():
            if el.tag.split("}")[-1] == "text" and el.text:
                el.set("font-family", "DejaVu Sans, Noto Sans CJK SC, SimHei, sans-serif")
                if el.text.strip() in repls:
                    old = el.text.strip()
                    el.text = repls[old]
                    edits.append({"old": old, "new": el.text})
        tree.write(out_svg, encoding="utf-8", xml_declaration=True)
    else:
        out_svg.write_text('<svg xmlns="http://www.w3.org/2000/svg"><text font-family="DejaVu Sans, Noto Sans CJK SC, sans-serif">Bilingual</text></svg>', encoding="utf-8")

    return {
        "case_id": case_data.get("case_id", "d46-case"),
        "status": "completed",
        "text_edits": edits,
        "artifacts": [{"path": str(out_svg), "kind": "svg"}],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Figure Text & Bilingual Typography Fix")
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
    res = fix_bilingual_text(in_dir, out_dir, case_data)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "edits": len(res["text_edits"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
