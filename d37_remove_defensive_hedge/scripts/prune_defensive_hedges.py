#!/usr/bin/env python3
"""Remove Redundant Defensive Hedging While Preserving Necessary Scientific Qualifiers (challenge-44dab433)."""
import argparse
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any

REDUNDANT_PATS = [
    (r"\bmight possibly tend to\b", "may"),
    (r"\bcould potentially perhaps\b", "could"),
    (r"\bit is worth noting that\b\s*", ""),
    (r"\bneedless to say,\s*", ""),
    (r"\bto some extent,? it may appear that\b", "it appears that"),
    (r"在一定程度上或许可能", "可能"),
    (r"或多或少可能略微", "可能"),
    (r"(值得注意的是，|不可否认的是，)", ""),
]


def load_text(case_data: dict[str, Any], in_dir: Path) -> str:
    txt = str(case_data.get("manuscript_text") or case_data.get("text") or "")
    if txt:
        return txt
    for dp in sorted(in_dir.rglob("*.docx")):
        try:
            with zipfile.ZipFile(dp) as zf:
                root = ET.fromstring(zf.read("word/document.xml"))
            return "\n".join("".join(t.text for t in p.iter() if t.tag.endswith("}t") and t.text) for p in root.iter() if p.tag.endswith("}p"))
        except Exception:
            pass
    return ""


def prune_hedges(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    text = load_text(case_data, in_dir)
    nums_before = re.findall(r"\b\d+(?:\.\d+)?%?\b", text)
    revised = text
    diffs = []
    for pat, repl in REDUNDANT_PATS:
        if re.search(pat, revised, re.I):
            revised = re.sub(pat, repl, revised, flags=re.I)
            diffs.append({"pattern": pat, "replacement": repl})
    revised = re.sub(r"[ \t]{2,}", " ", revised).strip()
    nums_after = re.findall(r"\b\d+(?:\.\d+)?%?\b", revised)

    return {
        "case_id": case_data.get("case_id", "d37-case"),
        "status": "completed",
        "original_text": text,
        "revised_text": revised,
        "diffs": diffs,
        "preservation_audit": {"numbers_intact": nums_before == nums_after},
        "limitations": ["Only stacked redundant defensive hedges are pruned; necessary scope qualifiers and negative results remain intact."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Remove Redundant Defensive Hedging")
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
    res = prune_hedges(case_data, in_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "diffs": len(res["diffs"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
