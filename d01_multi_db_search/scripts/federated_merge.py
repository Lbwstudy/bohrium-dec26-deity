#!/usr/bin/env python3
"""Phase 2 Core: Federated multi-database normalization, deduplication, merge, and provenance."""
from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path
from typing import Any

SOURCE_PRIORITY = {"crossref": 5, "pubmed": 4, "europepmc": 3, "openalex": 2, "publisher": 1}


def norm_doi(val: Any) -> str:
    if not val:
        return ""
    s = str(val).strip().lower()
    s = re.sub(r"^https?://(dx\.)?doi\.org/", "", s)
    return re.sub(r"^doi:\s*", "", s)


def norm_text(val: Any) -> str:
    if not val:
        return ""
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", str(val).lower())


def load_records(in_dir: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]], str]:
    case_id = "unknown"
    case_p = in_dir / "case.json"
    if case_p.is_file():
        cdata = json.loads(case_p.read_text(encoding="utf-8"))
        case_id = str(cdata.get("case_id", "unknown"))

    records: list[dict[str, Any]] = []
    degraded: list[dict[str, Any]] = []

    for p in sorted(in_dir.rglob("*")):
        if not p.is_file() or p.name in ("case.json", "task.md"):
            continue
        if p.suffix.lower() == ".json":
            try:
                obj = json.loads(p.read_text(encoding="utf-8"))
            except Exception as e:
                degraded.append({"source": p.stem, "status": "parse_error", "detail": str(e)})
                continue
            if isinstance(obj, dict) and obj.get("status") in ("error", "timeout", "rate_limited", "unavailable"):
                degraded.append({"source": obj.get("source", p.stem), "status": obj.get("status"), "detail": obj.get("error", "")})
                continue
            items = obj.get("records", obj.get("items", obj.get("results", []))) if isinstance(obj, dict) else (obj if isinstance(obj, list) else [])
            src_name = obj.get("source", p.stem) if isinstance(obj, dict) else p.stem
            q_str = obj.get("query", "") if isinstance(obj, dict) else ""
            for idx, it in enumerate(items):
                if isinstance(it, dict):
                    it["_source"] = it.get("source", src_name)
                    it["_query"] = it.get("query", q_str)
                    it["_raw_id"] = it.get("id", it.get("raw_id", f"{src_name}:{idx}"))
                    records.append(it)
        elif p.suffix.lower() == ".csv":
            with p.open("r", encoding="utf-8-sig", newline="") as f:
                for idx, row in enumerate(csv.DictReader(f)):
                    row["_source"] = row.get("source", p.stem)
                    row["_query"] = row.get("query", "")
                    row["_raw_id"] = row.get("id", f"{p.stem}:{idx}")
                    records.append(row)
    return records, degraded, case_id


def merge_records(records: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    groups: dict[str, list[dict[str, Any]]] = {}
    for rec in records:
        doi = norm_doi(rec.get("doi") or rec.get("DOI"))
        pmid = str(rec.get("pmid") or "").strip()
        title = norm_text(rec.get("title"))
        year = str(rec.get("year") or rec.get("pub_year") or "").strip()
        if doi:
            key = f"doi:{doi}"
        elif pmid:
            key = f"pmid:{pmid}"
        else:
            key = f"ty:{title}:{year}"
        groups.setdefault(key, []).append(rec)

    merged: list[dict[str, Any]] = []
    single_source_count = 0
    for key, grp in groups.items():
        grp_sorted = sorted(grp, key=lambda r: SOURCE_PRIORITY.get(str(r.get("_source", "")).lower(), 0), reverse=True)
        sources_hit = sorted({str(r.get("_source", "unknown")) for r in grp_sorted})
        if len(sources_hit) == 1:
            single_source_count += 1
        out: dict[str, Any] = {
            "dedup_key": key,
            "match_method": "exact_id" if key.startswith(("doi:", "pmid:")) else "fuzzy_title_year",
            "sources_hit": sources_hit,
            "field_provenance": {},
        }
        for field in ("title", "doi", "pmid", "year", "journal", "authors", "doc_type"):
            val = None
            src_used = None
            for r in grp_sorted:
                cand = r.get(field) or (r.get("DOI") if field == "doi" else None) or (r.get("pub_year") if field == "year" else None)
                if cand not in (None, "", []):
                    val = norm_doi(cand) if field == "doi" else cand
                    src_used = r.get("_source")
                    break
            out[field] = val
            out["field_provenance"][field] = {"source": src_used, "raw_id": grp_sorted[0].get("_raw_id")}
        merged.append(out)

    stats = {
        "raw_record_count": len(records),
        "merged_record_count": len(merged),
        "duplicates_removed": len(records) - len(merged),
        "single_source_only_count": single_source_count,
    }
    return merged, stats


def main() -> int:
    ap = argparse.ArgumentParser(description="Federated multi-database literature merge & provenance.")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--out", default="/app/output/result.json")
    args = ap.parse_args()

    records, degraded, case_id = load_records(Path(args.input_dir))
    merged, stats = merge_records(records)
    result = {
        "case_id": case_id,
        "status": "completed" if not degraded else "partial_with_degraded_sources",
        "merged_records": merged,
        "evidence_records": [{"dedup_key": m["dedup_key"], "sources_hit": m["sources_hit"], "field_provenance": m["field_provenance"]} for m in merged],
        "degraded_sources": degraded,
        "stats": stats,
        "uncertainty": ["Finite local snapshot only; no live remote database coverage claimed."],
    }
    out_p = Path(args.out)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": True, **stats, "degraded": len(degraded)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
