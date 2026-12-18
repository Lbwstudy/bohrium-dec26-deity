#!/usr/bin/env python3
"""Latest Literature Discovery & Incremental Tracking (challenge-1e85736f)."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def norm_doi(raw: str | None) -> str:
    if not raw:
        return ""
    s = str(raw).strip().lower()
    s = re.sub(r"^https?://(dx\.)?doi\.org/", "", s)
    return s.strip()


def norm_arxiv(raw: str | None) -> str:
    if not raw:
        return ""
    s = str(raw).strip().lower()
    s = re.sub(r"^arxiv:", "", s)
    s = re.sub(r"v\d+$", "", s)
    return s.strip()


def norm_title_year(title: str | None, year: Any) -> str:
    t = re.sub(r"[^a-z0-9]+", "", str(title or "").lower())
    y = str(year or "").strip()[:4]
    return f"{t}::{y}" if t else ""


def dedup_key(rec: dict[str, Any]) -> str:
    d = norm_doi(rec.get("doi"))
    if d:
        return f"doi:{d}"
    ax = norm_arxiv(rec.get("arxiv_id") or rec.get("arxiv"))
    if ax:
        return f"arxiv:{ax}"
    ty = norm_title_year(rec.get("title"), rec.get("year") or rec.get("published_date"))
    if ty:
        return f"ty:{ty}"
    return f"id:{rec.get('id') or hashlib.sha1(json.dumps(rec, sort_keys=True).encode()).hexdigest()[:12]}"


def parse_dt(val: str | None) -> datetime | None:
    if not val:
        return None
    s = str(val).strip()
    for fmt in ("%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%d"):
        try:
            dt = datetime.strptime(s[:25], fmt)
            return dt.replace(tzinfo=timezone.utc) if dt.tzinfo is None else dt.astimezone(timezone.utc)
        except ValueError:
            continue
    return None


def load_records(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        return data.get("records") or data.get("items") or data.get("articles") or []
    return []


def run_tracking(case_data: dict[str, Any], in_dir: Path, out_dir: Path) -> dict[str, Any]:
    prev_recs = case_data.get("previous_snapshot") or load_records(in_dir / "previous_snapshot.json")
    curr_recs = case_data.get("current_snapshot") or load_records(in_dir / "current_snapshot.json")
    win = case_data.get("window") or {}
    w_start = parse_dt(win.get("start"))
    w_end = parse_dt(win.get("end"))

    prev_map: dict[str, dict[str, Any]] = {}
    for r in prev_recs:
        prev_map[dedup_key(r)] = r

    seen_curr: dict[str, dict[str, Any]] = {}
    new_items: list[dict[str, Any]] = []
    updated_items: list[dict[str, Any]] = []
    suppressed_duplicates: list[dict[str, Any]] = []
    retractions_or_corrections: list[dict[str, Any]] = []
    delayed_backfill: list[dict[str, Any]] = []

    for r in curr_recs:
        k = dedup_key(r)
        if k in seen_curr:
            suppressed_duplicates.append({"dedup_key": k, "title": r.get("title"), "reason": "duplicate_in_current_snapshot"})
            continue
        seen_curr[k] = r

        status = str(r.get("status", "active")).lower()
        if status in ("retracted", "retraction", "erratum", "corrigendum", "corrected"):
            retractions_or_corrections.append({"dedup_key": k, "title": r.get("title"), "status": status})

        pub_dt = parse_dt(r.get("published_date") or r.get("date"))
        idx_dt = parse_dt(r.get("indexed_date"))
        is_delayed = bool(w_start and pub_dt and pub_dt < w_start and idx_dt and idx_dt >= w_start)

        if k not in prev_map:
            entry = {
                "dedup_key": k,
                "title": r.get("title"),
                "doi": norm_doi(r.get("doi")),
                "arxiv_id": norm_arxiv(r.get("arxiv_id")),
                "source": r.get("source"),
                "version_stage": r.get("version_stage", "unknown"),
                "delayed_backfill": is_delayed,
                "evidence": f"absent_in_previous_snapshot; in_window={not bool(w_end and idx_dt and idx_dt > w_end)}",
            }
            new_items.append(entry)
            if is_delayed:
                delayed_backfill.append(entry)
        else:
            old = prev_map[k]
            old_stage = str(old.get("version_stage", "")).lower()
            new_stage = str(r.get("version_stage", "")).lower()
            if (old_stage and new_stage and old_stage != new_stage) or (old.get("version") != r.get("version")):
                updated_items.append({
                    "dedup_key": k,
                    "title": r.get("title"),
                    "from_stage": old_stage or old.get("version"),
                    "to_stage": new_stage or r.get("version"),
                    "evidence": "version_or_stage_transition",
                })
            else:
                suppressed_duplicates.append({"dedup_key": k, "title": r.get("title"), "reason": "already_seen_in_previous_snapshot"})

    replay_hash = hashlib.sha256(
        json.dumps({"prev": sorted(prev_map.keys()), "curr": sorted(seen_curr.keys()), "win": win}, sort_keys=True).encode()
    ).hexdigest()[:16]

    res: dict[str, Any] = {
        "case_id": case_data.get("case_id", "d02-case"),
        "status": "completed",
        "new_items": new_items,
        "updated_items": updated_items,
        "suppressed_duplicates": suppressed_duplicates,
        "retractions_or_corrections": retractions_or_corrections,
        "delayed_backfill": delayed_backfill,
        "window_audit": {
            "window": win,
            "previous_count": len(prev_recs),
            "current_raw_count": len(curr_recs),
            "unique_current_count": len(seen_curr),
            "idempotent_replay_hash": replay_hash,
        },
        "alert_digest": f"New={len(new_items)}, Updated={len(updated_items)}, Retractions/Errata={len(retractions_or_corrections)}, Suppressed={len(suppressed_duplicates)}",
        "limitations": [
            "Source-bound to organizer-local incremental snapshots; no live remote database crawling.",
            "Does not claim global novelty or completeness beyond provided sources.",
        ],
    }
    return res


def main() -> int:
    ap = argparse.ArgumentParser(description="Latest Literature Discovery & Incremental Tracking")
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

    res = run_tracking(case_data, in_dir, out_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "out": str(out_file), "new": len(res["new_items"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
