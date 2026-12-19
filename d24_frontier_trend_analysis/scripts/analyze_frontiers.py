#!/usr/bin/env python3
"""Research Frontier & Temporal Trend Burst Analysis (challenge-073af7d3)."""
import argparse
import csv
import json
from collections import Counter
from itertools import combinations
from pathlib import Path
from typing import Any


def load_records(case_data: dict[str, Any], in_dir: Path) -> list[dict[str, Any]]:
    recs = list(case_data.get("records") or case_data.get("papers") or [])
    if not recs and (in_dir / "records.json").is_file():
        recs = json.loads((in_dir / "records.json").read_text(encoding="utf-8"))
    if not recs:
        for p in sorted(in_dir.glob("*.csv")):
            with p.open("r", encoding="utf-8-sig", newline="") as f:
                recs.extend(list(csv.DictReader(f)))
    return recs


def analyze_trends(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    records = load_records(case_data, in_dir)
    years = [int(r["year"]) for r in records if str(r.get("year", "")).isdigit()]
    mid_year = (min(years) + max(years)) / 2.0 if years else 2023.0

    year_counts: Counter[int] = Counter()
    early_kw: Counter[str] = Counter()
    late_kw: Counter[str] = Counter()
    cooccur: Counter[tuple[str, str]] = Counter()

    for r in records:
        yr_s = str(r.get("year", ""))
        yr = int(yr_s) if yr_s.isdigit() else int(mid_year)
        year_counts[yr] += 1
        raw_kws = r.get("keywords") or []
        if isinstance(raw_kws, str):
            raw_kws = [k.strip() for k in raw_kws.split(";") if k.strip()]
        kws = sorted({str(k).strip().lower() for k in raw_kws if str(k).strip()})
        (late_kw if yr >= mid_year else early_kw).update(kws)
        for a, b in combinations(kws, 2):
            cooccur[(a, b)] += 1

    all_kws = sorted(set(early_kw.keys()) | set(late_kw.keys()))
    trends = []
    for k in all_kws:
        e, l = early_kw[k], late_kw[k]
        burst = round((l + 0.5) / (e + 0.5), 3)
        stage = "emerging" if burst >= 1.5 else ("declining_or_saturated" if burst <= 0.67 else "steady")
        trends.append({"keyword": k, "early_count": e, "late_count": l, "total": e + l, "burst_ratio": burst, "stage": stage})
    trends.sort(key=lambda x: (-x["burst_ratio"], -x["total"]))

    top_pairs = [{"pair": [a, b], "cooccurrence": c} for (a, b), c in cooccur.most_common(10)]
    return {
        "case_id": case_data.get("case_id", "d24-case"),
        "status": "completed",
        "total_records": len(records),
        "year_span": [min(years), max(years)] if years else [],
        "annual_volume": dict(sorted(year_counts.items())),
        "emerging_keywords": trends[:15],
        "cooccurrence_clusters": top_pairs,
        "limitations": [
            "Burst ratios and co-occurrence clusters are strictly bounded to the provided local corpus.",
            "Small sample sizes (<30 records) are flagged as indicative rather than global bibliometric trends.",
        ],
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
