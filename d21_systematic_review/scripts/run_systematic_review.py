#!/usr/bin/env python3
"""PRISMA Systematic Literature Review Pipeline (challenge-51977f9b)."""
import argparse
import json
from pathlib import Path
from typing import Any


def run_prisma(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    records = case_data.get("records") or []
    if not records and (in_dir / "records.json").is_file():
        records = json.loads((in_dir / "records.json").read_text(encoding="utf-8"))

    criteria = case_data.get("inclusion_criteria") or {}
    min_year = criteria.get("min_year")
    req_design = criteria.get("required_design")

    seen: set[str] = set()
    deduped: list[dict[str, Any]] = []
    for r in records:
        key = str(r.get("doi") or r.get("title") or "").strip().lower()
        if key and key not in seen:
            seen.add(key)
            deduped.append(r)

    included: list[dict[str, Any]] = []
    excluded: list[dict[str, Any]] = []
    for r in deduped:
        reasons = []
        if min_year and r.get("year") and int(r["year"]) < int(min_year):
            reasons.append(f"year_below_{min_year}")
        if req_design and str(r.get("design", "")).lower() != str(req_design).lower():
            reasons.append(f"design_mismatch:{r.get('design')}")
        if r.get("exclude_reason"):
            reasons.append(str(r["exclude_reason"]))
        if reasons:
            excluded.append({"id": r.get("id") or r.get("title"), "reasons": reasons})
        else:
            included.append(r)

    return {
        "case_id": case_data.get("case_id", "d21-case"),
        "status": "completed",
        "prisma_flow": {
            "identified": len(records),
            "deduplicated": len(deduped),
            "screened": len(deduped),
            "excluded": len(excluded),
            "included": len(included),
        },
        "included_studies": included,
        "excluded_studies": excluded,
        "limitations": ["Source-bound to local multi-source corpus and prospective screening protocol."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="PRISMA Systematic Literature Review")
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

    res = run_prisma(case_data, in_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "included": res["prisma_flow"]["included"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
