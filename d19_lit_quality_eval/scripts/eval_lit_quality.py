#!/usr/bin/env python3
"""Literature Methodological Quality Appraisal (challenge-bace1c46)."""
import argparse
import json
from pathlib import Path
from typing import Any

DIMENSIONS = [
    ("study_design", 0.20),
    ("sample_size_power", 0.20),
    ("control_and_blinding", 0.20),
    ("statistical_validity", 0.20),
    ("reproducibility_data_code", 0.10),
    ("coi_disclosure", 0.10),
]


def appraise_paper(paper: dict[str, Any]) -> dict[str, Any]:
    scores = paper.get("quality_signals") or {}
    total = 0.0
    missing_dims: list[str] = []
    breakdown: dict[str, Any] = {}
    for dim, w in DIMENSIONS:
        val = scores.get(dim)
        if val is None:
            missing_dims.append(dim)
            breakdown[dim] = {"score": None, "weight": w, "status": "unclear_missing"}
        else:
            s = max(0.0, min(1.0, float(val)))
            total += s * w
            breakdown[dim] = {"score": s, "weight": w, "status": "assessed"}

    if len(missing_dims) >= 4:
        rob = "unclear"
    elif total >= 0.75:
        rob = "low"
    elif total >= 0.45:
        rob = "moderate"
    else:
        rob = "high"

    return {
        "paper_id": paper.get("id") or paper.get("doi") or paper.get("title"),
        "title": paper.get("title"),
        "weighted_score": round(total, 4),
        "risk_of_bias": rob,
        "missing_dimensions": missing_dims,
        "breakdown": breakdown,
    }


def run_quality_eval(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    papers = case_data.get("papers") or []
    if not papers and (in_dir / "papers.json").is_file():
        papers = json.loads((in_dir / "papers.json").read_text(encoding="utf-8"))

    appraisals = [appraise_paper(p) for p in papers]
    return {
        "case_id": case_data.get("case_id", "d19-case"),
        "status": "completed",
        "papers_evaluated": len(appraisals),
        "appraisals": appraisals,
        "limitations": ["Missing methodological metadata is marked 'unclear_missing' rather than penalized as absent."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Literature Methodological Quality Appraisal")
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

    res = run_quality_eval(case_data, in_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "papers": res["papers_evaluated"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
