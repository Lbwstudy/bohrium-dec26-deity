#!/usr/bin/env python3
"""Phase 2 Core: Incremental literature tracking, snapshot diff, and preprint-journal linking."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


def norm_title(t: Any) -> str:
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", str(t or "").lower())


def make_key(rec: dict[str, Any]) -> str:
    doi = str(rec.get("doi") or "").strip().lower()
    if doi:
        return f"doi:{doi}"
    return f"t:{norm_title(rec.get('title'))}"


def main() -> int:
    ap = argparse.ArgumentParser(description="Incremental literature snapshot diff & version tracking.")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--out", default="/app/output/result.json")
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    case_data: dict[str, Any] = {}
    if (in_dir / "case.json").is_file():
        case_data = json.loads((in_dir / "case.json").read_text(encoding="utf-8"))

    prior = case_data.get("prior_snapshot", [])
    current = case_data.get("current_records", [])
    for p in sorted(in_dir.glob("*.json")):
        if p.name == "case.json":
            continue
        obj = json.loads(p.read_text(encoding="utf-8"))
        if "prior" in p.stem and isinstance(obj, list):
            prior = obj
        elif "current" in p.stem and isinstance(obj, list):
            current = obj

    prior_keys = {make_key(r): r for r in prior if isinstance(r, dict)}
    prior_titles = {norm_title(r.get("title")): r for r in prior if isinstance(r, dict) and r.get("title")}

    new_items, updated_versions, suppressed, retracted = [], [], [], []
    seen_now: set[str] = set()

    for rec in current:
        if not isinstance(rec, dict):
            continue
        k = make_key(rec)
        if k in seen_now:
            suppressed.append({"key": k, "reason": "duplicate_in_current_window"})
            continue
        seen_now.add(k)
        if rec.get("retracted") or str(rec.get("status", "")).lower() == "retracted":
            retracted.append(rec)
            continue
        if k in prior_keys:
            suppressed.append({"key": k, "reason": "already_in_prior_snapshot"})
        elif norm_title(rec.get("title")) in prior_titles:
            updated_versions.append({"new_record": rec, "prior_record": prior_titles[norm_title(rec.get("title"))], "relation": "preprint_to_published_or_version_update"})
        else:
            new_items.append(rec)

    result = {
        "case_id": case_data.get("case_id", "unknown"),
        "status": "completed" if new_items or updated_versions else "completed_empty_window",
        "window": {"start": case_data.get("window_start"), "end": case_data.get("window_end")},
        "new_items": new_items,
        "updated_versions": updated_versions,
        "suppressed_duplicates": suppressed,
        "retracted_or_corrected": retracted,
        "uncertainty": ["Finite snapshot diff only; no live global novelty claimed."],
    }
    out_p = Path(args.out)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": True, "new": len(new_items), "updated": len(updated_versions), "suppressed": len(suppressed)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
