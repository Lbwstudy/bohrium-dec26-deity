#!/usr/bin/env python3
"""Research Frontier & Trend Analysis (challenge-073af7d3)."""
import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any


def analyze_trends(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    records = case_data.get("records") or []
    if not records and (in_dir / "records.json").is_file():
        records = json.loads((in_dir / "records.json").read_text(encoding="utf-8"))

    years = [int(r["year"]) for r in records if r.get("year")]
    mid_year = (min(years) + max(years)) / 2.0 if years else 2023.0
    early_kw, late_kw = Counter(), Counter()
    for r in records:
        yr = int(r.get("year", mid_year))
        kws = [str(k).lower() for k in (r.get("keywords") or [])]
        (late_kw if yr >= mid_year else early_kw).update(kws)

    all_kws = sorted(set(early_kw.keys()) | set(late_kw.keys()))
    trends = []
    for k in all_kws:
        e, l = early_kw[k], late_kw[k]
        burst = round((l + 0.5) / (e + 0.5), 3)
        trends.append({"keyword": k, "early_count": e, "late_count": l, "burst_ratio": burst})
    trends.sort(key=lambda x: -x["burst_ratio"])

    return {
        "case_id": case_data.get("case_id", "d24-case"),
        "status": "completed",
        "total_records": len(records),
        "year_span": [min(years), max(years)] if years else [],
        "emerging_keywords": trends[:10],
        "limitations": ["Trend burst ratios are computed strictly over the provided local corpus."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Research Frontier & Trend Analysis")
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
    res = analyze_trends(case_data, in_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "records": res["total_records"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
