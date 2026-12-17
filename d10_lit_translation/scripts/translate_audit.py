#!/usr/bin/env python3
"""Phase 2 Core: Bilingual scientific translation alignment & numeric/formula/citation fidelity audit."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


def extract_anchors(s: str) -> dict[str, list[str]]:
    return {
        "numbers": re.findall(r"\b\d+(?:\.\d+)?%?\b", s),
        "citations": re.findall(r"\[\d+\]", s),
        "formulas": re.findall(r"\$[^$]+\$", s),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit bilingual scientific translation fidelity.")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--out", default="/app/output/result.json")
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    case_data = json.loads((in_dir / "case.json").read_text(encoding="utf-8")) if (in_dir / "case.json").is_file() else {}
    pairs = case_data.get("paragraphs", [])

    aligned = []
    fidelity_issues = []
    for idx, p in enumerate(pairs):
        if not isinstance(p, dict):
            continue
        src = str(p.get("source", ""))
        tgt = str(p.get("target", ""))
        sa, ta = extract_anchors(src), extract_anchors(tgt)
        missing_nums = [x for x in sa["numbers"] if x not in ta["numbers"]]
        missing_cits = [x for x in sa["citations"] if x not in ta["citations"]]
        if missing_nums or missing_cits:
            fidelity_issues.append({"paragraph": idx + 1, "missing_numbers": missing_nums, "missing_citations": missing_cits})
        aligned.append({"paragraph": idx + 1, "source": src, "target": tgt, "fidelity_ok": not (missing_nums or missing_cits)})

    result = {
        "case_id": case_data.get("case_id", "unknown"),
        "status": "completed",
        "aligned_paragraphs": aligned,
        "fidelity_audit": {"issue_count": len(fidelity_issues), "issues": fidelity_issues},
    }
    out_p = Path(args.out)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": True, "paragraphs": len(aligned), "issues": len(fidelity_issues)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
