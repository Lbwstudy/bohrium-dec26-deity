#!/usr/bin/env python3
"""Phase 2 Core: Cross-source normalizer, 2-stage dedup with arbitration, priority merge, and coverage matrix."""
from __future__ import annotations

import argparse
import csv
import difflib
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
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", str(val or "").lower())


def extract_field(rec: dict[str, Any], field: str) -> Any:
    if field == "doi":
        return norm_doi(rec.get("doi") or rec.get("DOI")) or None
    if field == "title":
        t = rec.get("title")
        return t[0] if isinstance(t, list) and t else t
    if field == "journal":
        j = rec.get("journal") or rec.get("journalTitle") or rec.get("container-title")
        return j[0] if isinstance(j, list) and j else j
    if field == "year":
        y = rec.get("year") or rec.get("pubYear") or rec.get("pub_year")
        if not y and isinstance(rec.get("issued"), dict):
            dp = rec["issued"].get("date-parts")
            if isinstance(dp, list) and dp and isinstance(dp[0], list) and dp[0]:
                y = dp[0][0]
        return y
    return rec.get(field)


def main() -> int:
    ap = argparse.ArgumentParser(description="Federated multi-database normalize, dedup, merge & coverage matrix.")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--out-dir", default="/app/output")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    res_path = Path(args.out) if args.out else Path(args.out_dir) / "result.json"
    out_dir = res_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    case_data = json.loads((in_dir / "case.json").read_text(encoding="utf-8")) if (in_dir / "case.json").is_file() else {}
    records, degraded = [], []
    for p in sorted(in_dir.rglob("*")):
        if not p.is_file() or p.name in ("case.json", "task.md"):
            continue
        if p.suffix.lower() == ".json":
            obj = json.loads(p.read_text(encoding="utf-8"))
            if isinstance(obj, dict) and obj.get("status") in ("error", "timeout", "rate_limited", "unavailable"):
                degraded.append({"source": obj.get("source", p.stem), "status": obj.get("status"), "detail": obj.get("error", "")})
                continue
            items = obj.get("records", obj.get("items", obj.get("results", []))) if isinstance(obj, dict) else (obj if isinstance(obj, list) else [])
            src = obj.get("source", p.stem) if isinstance(obj, dict) else p.stem
            for idx, it in enumerate(items):
                if isinstance(it, dict):
                    it["_source"] = it.get("source", src)
                    it["_raw_id"] = it.get("id", f"{src}:{idx}")
                    records.append(it)
        elif p.suffix.lower() == ".csv":
            with p.open("r", encoding="utf-8-sig", newline="") as f:
                for idx, row in enumerate(csv.DictReader(f)):
                    row["_source"] = row.get("source", p.stem)
                    row["_raw_id"] = row.get("id", f"{p.stem}:{idx}")
                    records.append(row)

    groups: list[list[dict[str, Any]]] = []
    for rec in records:
        doi = extract_field(rec, "doi")
        pmid = str(rec.get("pmid") or "").strip()
        nt = norm_text(extract_field(rec, "title"))
        placed = False
        for grp in groups:
            g0 = grp[0]
            g_doi = extract_field(g0, "doi")
            g_pmid = str(g0.get("pmid") or "").strip()
            g_nt = norm_text(extract_field(g0, "title"))
            if (doi and g_doi and doi == g_doi) or (pmid and g_pmid and pmid == g_pmid):
                grp.append(rec)
                placed = True
                break
            if nt and g_nt and difflib.SequenceMatcher(None, nt, g_nt).ratio() >= 0.90:
                grp.append(rec)
                placed = True
                break
        if not placed:
            groups.append([rec])

    merged, single_src = [], 0
    for grp in groups:
        grp_s = sorted(grp, key=lambda r: SOURCE_PRIORITY.get(str(r.get("_source", "")).lower(), 0), reverse=True)
        sources_hit = sorted({str(r.get("_source", "unknown")) for r in grp_s})
        if len(sources_hit) == 1:
            single_src += 1
        dois_in_grp = {extract_field(r, "doi") for r in grp_s if extract_field(r, "doi")}
        needs_arb = len(dois_in_grp) > 1
        out: dict[str, Any] = {
            "sources_hit": sources_hit,
            "needs_arbitration": needs_arb,
            "retracted": any(bool(r.get("retracted")) for r in grp_s),
            "field_provenance": {},
            "alternate_values": {},
        }
        for f in ("title", "doi", "pmid", "year", "journal", "authors", "doc_type"):
            vals = [(r.get("_source"), r.get("_raw_id"), extract_field(r, f)) for r in grp_s if extract_field(r, f) not in (None, "", [])]
            out[f] = vals[0][2] if vals else None
            out["field_provenance"][f] = {"source": vals[0][0], "raw_id": vals[0][1]} if vals else None
            distinct = []
            for s, _, v in vals:
                if v not in [x["value"] for x in distinct]:
                    distinct.append({"source": s, "value": v})
            if len(distinct) > 1:
                out["alternate_values"][f] = distinct
        merged.append(out)

    cov = {"raw_record_count": len(records), "merged_record_count": len(merged), "single_source_only_count": single_src, "degraded_sources": degraded}
    (out_dir / "coverage_matrix.json").write_text(json.dumps(cov, ensure_ascii=False, indent=2), encoding="utf-8")
    result = {
        "case_id": case_data.get("case_id", "unknown"),
        "status": "completed" if not degraded else "partial_with_degraded_sources",
        "merged_records": merged,
        "degraded_sources": degraded,
        "stats": cov,
        "artifacts": {"coverage_matrix": str(out_dir / "coverage_matrix.json")},
        "uncertainty": ["Finite local snapshot only; no live remote database coverage claimed."],
    }
    res_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": True, **cov, "degraded": len(degraded)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
