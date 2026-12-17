#!/usr/bin/env python3
"""Phase 2 Core: All-record literature screening & deterministic multi-factor ranking."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


def norm_key(rec: dict[str, Any]) -> str:
    doi = str(rec.get("doi") or "").strip().lower()
    if doi:
        return f"doi:{doi}"
    return "t:" + re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", str(rec.get("title") or "").lower())


def main() -> int:
    ap = argparse.ArgumentParser(description="Screen and rank finite literature candidate snapshot.")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--out", default="/app/output/result.json")
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    case_data: dict[str, Any] = {}
    if (in_dir / "case.json").is_file():
        case_data = json.loads((in_dir / "case.json").read_text(encoding="utf-8"))

    candidates = case_data.get("candidates", case_data.get("papers", []))
    seen: set[str] = set()
    included, excluded, duplicates = [], [], []

    for idx, rec in enumerate(candidates):
        if not isinstance(rec, dict):
            continue
        k = norm_key(rec)
        if k in seen:
            duplicates.append({"id": rec.get("id", idx), "dedup_key": k})
            continue
        seen.add(k)
        rel = float(rec.get("relevance_score", 50.0))
        rig = float(rec.get("rigor_score", 50.0))
        total = round(0.6 * rel + 0.4 * rig, 4)
        item = {
            "id": str(rec.get("id", f"rec-{idx}")),
            "title": rec.get("title", ""),
            "year": int(rec.get("year") or 0),
            "total_score": total,
            "rigor_score": rig,
            "tier": "include" if total >= 50.0 and not rec.get("excluded_reason") else "exclude",
            "reason": rec.get("excluded_reason") or "meets_screening_criteria",
        }
        if item["tier"] == "include":
            included.append(item)
        else:
            excluded.append(item)

    included.sort(key=lambda x: (-x["total_score"], -x["rigor_score"], -x["year"], x["id"]))
    for rank, it in enumerate(included, 1):
        it["rank"] = rank

    result = {
        "case_id": case_data.get("case_id", "unknown"),
        "status": "completed",
        "included": included,
        "excluded": excluded,
        "duplicates_removed": duplicates,
        "tie_break_rule": "total_score desc -> rigor_score desc -> year desc -> id asc",
        "uncertainty": ["Finite snapshot screening only; no live database recall claimed."],
    }
    out_p = Path(args.out)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": True, "included": len(included), "excluded": len(excluded), "dups": len(duplicates)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
