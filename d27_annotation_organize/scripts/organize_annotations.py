#!/usr/bin/env python3
"""Organizing & Retrieving Literature Annotations (challenge-c050aaed)."""
import argparse
import json
from pathlib import Path
from typing import Any


def organize_notes(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    notes = case_data.get("annotations") or []
    if not notes and (in_dir / "annotations.json").is_file():
        notes = json.loads((in_dir / "annotations.json").read_text(encoding="utf-8"))
    queries = case_data.get("queries") or []

    tag_index: dict[str, list[str]] = {}
    orphans = []
    normalized = []
    for i, n in enumerate(notes, start=1):
        nid = str(n.get("id") or f"ann_{i}")
        doc_id = n.get("doc_id")
        if not doc_id:
            orphans.append(nid)
        tags = sorted({str(t).strip().lower() for t in (n.get("tags") or []) if str(t).strip()})
        for t in tags:
            tag_index.setdefault(t, []).append(nid)
        normalized.append({"id": nid, "doc_id": doc_id, "page": n.get("page"), "tags": tags, "quote": n.get("quote", "")})

    query_hits = {}
    for q in queries:
        ql = str(q).lower()
        hits = [a["id"] for a in normalized if ql in a["quote"].lower() or ql in a["tags"]]
        query_hits[str(q)] = hits

    return {
        "case_id": case_data.get("case_id", "d27-case"),
        "status": "completed",
        "annotation_count": len(normalized),
        "tag_index": tag_index,
        "orphan_annotations": orphans,
        "query_hits": query_hits,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Organizing Literature Annotations")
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
    res = organize_notes(case_data, in_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "annotations": res["annotation_count"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
