#!/usr/bin/env python3
"""Search Coverage & Omission Audit (challenge-0467f5db)."""
import argparse
import json
import re
from pathlib import Path
from typing import Any


def norm_id(rec: dict[str, Any]) -> str:
    doi = str(rec.get("doi") or "").strip().lower()
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi)
    if doi:
        return f"doi:{doi}"
    title = re.sub(r"[^a-z0-9]+", "", str(rec.get("title") or "").lower())
    return f"title:{title}" if title else f"id:{rec.get('id', 'unknown')}"


def diagnose_omission(seed: dict[str, Any], query_terms: list[str], date_range: dict[str, Any]) -> list[str]:
    reasons: list[str] = []
    text = f"{seed.get('title', '')} {seed.get('abstract', '')} {' '.join(seed.get('keywords', []))}".lower()
    if query_terms and not any(t.lower() in text for t in query_terms):
        reasons.append("missing_synonym_or_keyword_in_query")
    yr = seed.get("year")
    if yr and date_range:
        y_min, y_max = date_range.get("start_year"), date_range.get("end_year")
        if (y_min and int(yr) < int(y_min)) or (y_max and int(yr) > int(y_max)):
            reasons.append("outside_query_date_range")
    if seed.get("source") and seed.get("source") not in (seed.get("queried_sources") or [seed.get("source")]):
        reasons.append("database_not_queried")
    return reasons or ["ranking_or_boolean_filter_exclusion"]


def run_coverage_audit(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    sources = case_data.get("search_results_by_source") or {}
    if not sources and (in_dir / "search_results.json").is_file():
        sources = json.loads((in_dir / "search_results.json").read_text(encoding="utf-8"))
    gold_seeds = case_data.get("reference_seeds") or []
    query_terms = case_data.get("query_terms") or []
    date_range = case_data.get("date_range") or {}

    source_sets: dict[str, set[str]] = {}
    all_retrieved: set[str] = set()
    for src, recs in sources.items():
        s = {norm_id(r) for r in recs}
        source_sets[src] = s
        all_retrieved |= s

    seed_map = {norm_id(s): s for s in gold_seeds}
    seed_ids = set(seed_map.keys())
    recalled = sorted(seed_ids & all_retrieved)
    missed = sorted(seed_ids - all_retrieved)
    recall = round(len(recalled) / len(seed_ids), 4) if seed_ids else None

    jaccard: dict[str, dict[str, float]] = {}
    src_names = sorted(source_sets.keys())
    for a in src_names:
        jaccard[a] = {}
        for b in src_names:
            u = len(source_sets[a] | source_sets[b])
            jaccard[a][b] = round(len(source_sets[a] & source_sets[b]) / u, 4) if u else 0.0

    missed_diag = [
        {"id": mid, "title": seed_map[mid].get("title"), "reasons": diagnose_omission(seed_map[mid], query_terms, date_range)}
        for mid in missed
    ]

    return {
        "case_id": case_data.get("case_id", "d17-case"),
        "status": "completed",
        "per_source_counts": {k: len(v) for k, v in source_sets.items()},
        "total_unique_retrieved": len(all_retrieved),
        "seed_recall": recall,
        "missed_papers": missed_diag,
        "source_overlap_jaccard": jaccard,
        "recommended_refinements": [
            "Add missing synonyms/MeSH terms from missed_papers titles/keywords.",
            "Widen date_range if relevant seminal papers fall outside start_year.",
        ] if missed_diag else ["Current query achieves full recall on provided reference seeds."],
        "limitations": ["Source-bound to local search snapshots and reference seeds; no live remote database queries."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Search Coverage & Omission Audit")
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

    res = run_coverage_audit(case_data, in_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "recall": res["seed_recall"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
