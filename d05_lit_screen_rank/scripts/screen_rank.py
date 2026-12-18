#!/usr/bin/env python3
"""Phase 2 Core: All-record 3-tier literature screening, conflict adjudication, and deterministic ranking."""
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
    ap = argparse.ArgumentParser(description="3-tier literature screening, conflict adjudication, and ranking.")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--out-dir", default="/app/output")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    res_path = Path(args.out) if args.out else Path(args.out_dir) / "result.json"
    out_dir = res_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    case_data = json.loads((in_dir / "case.json").read_text(encoding="utf-8")) if (in_dir / "case.json").is_file() else {}
    candidates = case_data.get("candidates", case_data.get("papers", []))

    seen: set[str] = set()
    included, borderline, excluded, duplicates, conflicts = [], [], [], [], []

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
        dir_sc = float(rec.get("directness_score", rel))
        total = round(0.5 * rel + 0.3 * rig + 0.2 * dir_sc, 4)

        opinions = rec.get("opinions") or rec.get("reviewer_labels") or []
        has_conflict = len(set(str(x) for x in opinions)) > 1
        if has_conflict:
            conflicts.append({"id": str(rec.get("id", f"rec-{idx}")), "opinions": opinions, "adjudication": "routed_to_borderline_for_human_review" if total < 75.0 else "included_with_conflict_note"})

        item = {
            "id": str(rec.get("id", f"rec-{idx}")),
            "title": rec.get("title", ""),
            "year": int(rec.get("year") or 0),
            "total_score": total,
            "relevance_score": rel,
            "rigor_score": rig,
            "human_review_required": has_conflict,
            "reason": rec.get("excluded_reason") or ("conflicting_opinions" if has_conflict else "meets_criteria"),
        }
        if rec.get("excluded_reason") or total < 45.0:
            item["tier"] = "exclude"
            excluded.append(item)
        elif total < 65.0 or (has_conflict and total < 75.0):
            item["tier"] = "borderline"
            borderline.append(item)
        else:
            item["tier"] = "include"
            included.append(item)

    included.sort(key=lambda x: (-x["total_score"], -x["relevance_score"], -x["rigor_score"], -x["year"], x["id"]))
    tie_notes = []
    for rank, it in enumerate(included, 1):
        it["rank"] = rank
        if rank > 1 and included[rank - 2]["total_score"] == it["total_score"]:
            tie_notes.append({"tied_score": it["total_score"], "winner": included[rank - 2]["id"], "runner_up": it["id"], "rule": "relevance -> rigor -> year -> id"})

    audit = {"unique_screened": len(seen), "included": len(included), "borderline": len(borderline), "excluded": len(excluded), "duplicates_removed": len(duplicates), "conflicts": len(conflicts)}
    (out_dir / "screening_audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8")

    result = {
        "case_id": case_data.get("case_id", "unknown"),
        "status": "completed",
        "included": included,
        "borderline": borderline,
        "excluded": excluded,
        "duplicates_removed": duplicates,
        "conflict_adjudication_log": conflicts,
        "tie_break_notes": tie_notes,
        "artifacts": {"screening_audit": str(out_dir / "screening_audit.json")},
        "uncertainty": ["Finite snapshot screening only; no live database recall claimed."],
    }
    res_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": True, **audit}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
