#!/usr/bin/env python3
"""Multi-Document Comparison & Synthesis Matrix (challenge-95061011)."""
import argparse
import json
from pathlib import Path
from typing import Any


def compare_papers(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    papers = case_data.get("papers") or []
    if not papers and (in_dir / "papers.json").is_file():
        papers = json.loads((in_dir / "papers.json").read_text(encoding="utf-8"))

    matrix = []
    metric_map: dict[str, list[tuple[str, Any]]] = {}
    for p in papers:
        pid = str(p.get("paper_id") or p.get("id") or p.get("title"))
        matrix.append({
            "paper_id": pid,
            "question": p.get("question", ""),
            "dataset": p.get("dataset", ""),
            "method": p.get("method", ""),
            "metrics": p.get("metrics") or {},
            "finding": p.get("finding", ""),
            "limitations": p.get("limitations", ""),
        })
        for mk, mv in (p.get("metrics") or {}).items():
            metric_map.setdefault(mk, []).append((pid, mv))

    contradictions = []
    for mk, vals in metric_map.items():
        if len(vals) >= 2:
            nums = [v for _, v in vals if isinstance(v, (int, float))]
            if len(nums) >= 2 and (max(nums) - min(nums)) > 0.2 * max(1.0, abs(max(nums))):
                contradictions.append({"metric": mk, "values": vals, "note": "substantial_quantitative_spread"})

    return {
        "case_id": case_data.get("case_id", "d20-case"),
        "status": "completed",
        "comparison_matrix": matrix,
        "contradictions_or_spread": contradictions,
        "limitations": ["Cross-paper metric comparisons preserve original evaluation splits without assuming comparability."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Multi-Document Comparison & Synthesis")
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

    res = compare_papers(case_data, in_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "papers": len(res["comparison_matrix"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
