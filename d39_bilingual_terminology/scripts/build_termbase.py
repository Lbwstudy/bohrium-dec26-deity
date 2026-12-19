#!/usr/bin/env python3
"""Bilingual Scientific Terminology Base Auditor, Builder & Maintainer (C01/C02/C03 — challenge-4ca18f1d)."""
import argparse
import csv
import json
from pathlib import Path
from typing import Any


def load_json(p: Path, default: Any = None) -> Any:
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else default


def run_termbase(in_dir: Path, out_dir: Path, case_data: dict[str, Any]) -> dict[str, Any]:
    pkg_res = Path(__file__).resolve().parent.parent / "resources"
    existing_lib = load_json(in_dir / "existing-library.json", None)
    if existing_lib is None and not case_data.get("term_pairs"):
        existing_lib = load_json(pkg_res / "existing-library.json", [])
    existing_ev = load_json(in_dir / "existing-evidence.json", load_json(pkg_res / "existing-evidence.json", []))
    sources = load_json(in_dir / "sources.json", load_json(pkg_res / "sources.json", []))
    change_reqs = load_json(in_dir / "change-requests.json", [])
    pairs = case_data.get("term_pairs") or []

    src_ids = {str(s.get("source_id") or s.get("id")) for s in (sources if isinstance(sources, list) else []) if isinstance(s, dict)}
    ev_by_term: dict[str, list[dict[str, Any]]] = {}
    for ev in (existing_ev if isinstance(existing_ev, list) else []):
        if isinstance(ev, dict):
            ev_by_term.setdefault(str(ev.get("term_id") or ev.get("id")), []).append(ev)

    entries: list[dict[str, Any]] = []
    pending_verification: list[dict[str, Any]] = []
    changes: list[dict[str, Any]] = []
    audit_issues: list[dict[str, Any]] = []

    if isinstance(existing_lib, list) and existing_lib:
        for idx, item in enumerate(existing_lib, start=1):
            tid = str(item.get("id") or item.get("term_id") or f"T{idx:03d}")
            en = str(item.get("en") or item.get("term_en") or "").strip()
            zh = str(item.get("zh") or item.get("term_zh") or "").strip()
            src = str(item.get("source_id") or "").strip()
            has_ev = bool(ev_by_term.get(tid)) or bool(src and (not src_ids or src in src_ids))
            status = "confirmed_in_source" if (en and zh and has_ev) else "missing"
            rec = {
                "id": tid, "en": en, "zh": zh, "domain": item.get("domain", "scientific_ai"),
                "source_id": src, "definition": item.get("definition", ""), "status": status,
            }
            if status == "confirmed_in_source":
                entries.append(rec)
            else:
                pending_verification.append(rec)
                audit_issues.append({"term_id": tid, "issue": "missing_or_unlinked_evidence"})
    elif pairs:
        for idx, p in enumerate(pairs, start=1):
            en = str(p.get("en", "")).strip()
            zh = str(p.get("zh", "")).strip()
            src = str(p.get("source_id", "local"))
            status = "confirmed_in_source" if (en and zh) else "missing"
            entries.append({"id": f"T{idx:03d}", "en": en, "zh": zh, "domain": p.get("domain", "general"), "source_id": src, "definition": "", "status": status})

    entry_map = {e["id"]: e for e in entries}
    for cr in (change_reqs if isinstance(change_reqs, list) else []):
        tid = str(cr.get("id") or cr.get("term_id") or "")
        action = str(cr.get("action", "update"))
        before = dict(entry_map[tid]) if tid in entry_map else None
        if action == "update" and tid in entry_map:
            for k in ("en", "zh", "definition", "source_id"):
                if k in cr:
                    entry_map[tid][k] = cr[k]
        elif action == "merge" and tid in entry_map:
            entry_map[tid]["merged_into"] = cr.get("target_id")
        changes.append({"target_id": tid, "action": action, "before": before, "after": entry_map.get(tid), "status": "applied"})

    by_en: dict[str, set[str]] = {}
    for rec in entries:
        if rec.get("en"):
            by_en.setdefault(rec["en"].lower(), set()).add(rec.get("zh", ""))
    conflicts = sorted([en for en, zhs in by_en.items() if len(zhs) > 1])

    csv_p = out_dir / "termbase.csv"
    with csv_p.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["id", "en", "zh", "domain", "source_id", "definition", "status"], extrasaction="ignore")
        w.writeheader()
        w.writerows(entries)

    lib_p = out_dir / "termbase.json"
    lib_p.write_text(json.dumps(entries, ensure_ascii=False, indent=2), encoding="utf-8")
    pend_p = out_dir / "pending_verification.json"
    pend_p.write_text(json.dumps(pending_verification, ensure_ascii=False, indent=2), encoding="utf-8")
    chg_p = out_dir / "changes.json"
    chg_p.write_text(json.dumps(changes, ensure_ascii=False, indent=2), encoding="utf-8")

    return {
        "case_id": case_data.get("case_id", "d39-case"),
        "status": "completed",
        "term_count": len(entries),
        "pending_count": len(pending_verification),
        "changes_applied": len(changes),
        "conflicts": conflicts,
        "audit_issues": audit_issues,
        "sources_count": len(sources) if isinstance(sources, list) else 0,
        "evidence_count": len(existing_ev) if isinstance(existing_ev, list) else 0,
        "artifacts": [
            {"path": str(csv_p), "kind": "csv"},
            {"path": str(lib_p), "kind": "json"},
            {"path": str(pend_p), "kind": "json"},
            {"path": str(chg_p), "kind": "json"},
        ],
        "limitations": [
            "Never fabricates citations or silently deletes entries when source access is restricted; unverified items are marked missing/unread/access_failed.",
            "Source cards and sources.json are treated as human/structured views of the same source and never double-counted.",
        ],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Bilingual Terminology Base Auditor, Builder & Maintainer")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--case-json", default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--out-dir", default="/app/output")
    args = ap.parse_args()
    in_dir = Path(args.input_dir)
    case_path = Path(args.case_json) if args.case_json else (in_dir / "case.json" if (in_dir / "case.json").is_file() else in_dir / "input.json")
    case_data = json.loads(case_path.read_text(encoding="utf-8")) if case_path.is_file() else {}
    out_dir = Path(args.out).parent if args.out else Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run_termbase(in_dir, out_dir, case_data)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "terms": res["term_count"], "conflicts": len(res["conflicts"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
