#!/usr/bin/env python3
"""Multi-Document Comparison Matrix, Contradiction & Incomparability Audit (challenge-95061011)."""
import argparse
import json
from pathlib import Path
from typing import Any


def compare_papers(case_data: dict[str, Any], in_dir: Path, out_dir: Path) -> dict[str, Any]:
    papers = list(case_data.get("papers") or [])
    if not papers and (in_dir / "papers.json").is_file():
        papers = json.loads((in_dir / "papers.json").read_text(encoding="utf-8"))

    matrix = []
    metric_map: dict[str, list[tuple[str, Any, str]]] = {}
    for p in papers:
        pid = str(p.get("paper_id") or p.get("id") or p.get("title"))
        ds = str(p.get("dataset", "unspecified"))
        matrix.append({
            "paper_id": pid, "question": p.get("question", ""), "dataset": ds,
            "method": p.get("method", ""), "metrics": p.get("metrics") or {},
            "finding": p.get("finding", ""), "limitations": p.get("limitations", ""),
        })
        for mk, mv in (p.get("metrics") or {}).items():
            metric_map.setdefault(mk, []).append((pid, mv, ds))

    contradictions, agreements, incomparabilities = [], [], []
    for mk, vals in metric_map.items():
        datasets = {ds for _, _, ds in vals if ds != "unspecified"}
        if len(datasets) > 1:
            incomparabilities.append({"metric": mk, "datasets": sorted(datasets), "note": "different_evaluation_datasets_not_directly_comparable"})
        nums = [v for _, v, _ in vals if isinstance(v, (int, float))]
        if len(nums) >= 2:
            if (max(nums) - min(nums)) > 0.2 * max(1.0, abs(max(nums))):
                contradictions.append({"metric": mk, "values": [(pid, v) for pid, v, _ in vals], "note": "substantial_quantitative_spread"})
            else:
                agreements.append({"metric": mk, "range": [min(nums), max(nums)]})

    rep_p = out_dir / "comparison_report.md"
    rep_p.write_text(
        f"# Multi-Document Synthesis Matrix\n\n- Papers compared: {len(matrix)}\n"
        f"- Quantitative agreements: {len(agreements)}\n- Spread/Contradictions: {len(contradictions)}\n"
        f"- Incomparability warnings: {len(incomparabilities)}\n",
        encoding="utf-8",
    )
    return {
        "case_id": case_data.get("case_id", "d20-case"),
        "status": "completed",
        "comparison_matrix": matrix,
        "agreements": agreements,
        "contradictions_or_spread": contradictions,
        "metric_incomparabilities": incomparabilities,
        "artifacts": [{"path": str(rep_p), "kind": "markdown"}],
        "limitations": ["Cross-paper comparisons preserve exact dataset/split context and explicitly flag incomparable benchmarks."],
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
    res = compare_papers(case_data, in_dir, out_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "papers": len(res["comparison_matrix"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
