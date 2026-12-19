#!/usr/bin/env python3
"""Literature Annotation Normalization, Inverted Tag/Keyword Indexing & Provenance Retrieval (challenge-c050aaed)."""
import argparse
import csv
import json
import re
from pathlib import Path
from typing import Any


def load_annotations(case_data: dict[str, Any], in_dir: Path) -> list[dict[str, Any]]:
    notes = list(case_data.get("annotations") or [])
    if not notes:
        for p in sorted(in_dir.rglob("*")):
            if not p.is_file() or p.name.lower() in ("case.json", "task.md"):
                continue
            if p.suffix.lower() == ".json":
                try:
                    obj = json.loads(p.read_text(encoding="utf-8"))
                    if isinstance(obj, list):
                        notes.extend([x for x in obj if isinstance(x, dict)])
                    elif isinstance(obj, dict) and isinstance(obj.get("annotations"), list):
                        notes.extend(obj["annotations"])
                except Exception:
                    pass
            elif p.suffix.lower() == ".csv":
                with p.open("r", encoding="utf-8-sig", newline="") as f:
                    notes.extend(list(csv.DictReader(f)))
    return notes


def tokenize(text: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9\u4e00-\u9fff]+", text.lower()) if len(t) >= 2}


def organize_notes(case_data: dict[str, Any], in_dir: Path, out_dir: Path) -> dict[str, Any]:
    notes = load_annotations(case_data, in_dir)
    queries = case_data.get("queries") or []

    tag_index: dict[str, list[str]] = {}
    doc_index: dict[str, list[str]] = {}
    orphans: list[str] = []
    duplicates: list[dict[str, Any]] = []
    normalized: list[dict[str, Any]] = []
    seen_sigs: dict[tuple[str, str], str] = {}

    for i, n in enumerate(notes, start=1):
        nid = str(n.get("id") or f"ann_{i}")
        doc_id = n.get("doc_id") or n.get("source_id")
        quote = str(n.get("quote") or n.get("text") or n.get("note") or "").strip()
        sig = (str(doc_id or ""), quote.lower())
        if quote and sig in seen_sigs:
            duplicates.append({"duplicate_id": nid, "canonical_id": seen_sigs[sig]})
            continue
        if quote:
            seen_sigs[sig] = nid

        if not doc_id:
            orphans.append(nid)
        raw_tags = n.get("tags") or []
        if isinstance(raw_tags, str):
            raw_tags = [t.strip() for t in re.split(r"[,;]", raw_tags)]
        tags = sorted({str(t).strip().lower() for t in raw_tags if str(t).strip()})
        for t in tags:
            tag_index.setdefault(t, []).append(nid)
        if doc_id:
            doc_index.setdefault(str(doc_id), []).append(nid)

        normalized.append({
            "id": nid,
            "doc_id": doc_id,
            "page": n.get("page"),
            "section": n.get("section"),
            "tags": tags,
            "quote": quote,
            "comment": str(n.get("comment") or ""),
        })

    query_hits: dict[str, list[str]] = {}
    query_details: dict[str, list[dict[str, Any]]] = {}
    for q in queries:
        qs = str(q)
        ql = qs.lower()
        qtoks = tokenize(qs)
        scored = []
        for a in normalized:
            hay = f"{a['quote']} {a['comment']} {' '.join(a['tags'])}".lower()
            score = (3 if ql in a["tags"] else 0) + (2 if ql in hay else 0) + len(qtoks & tokenize(hay))
            if score > 0:
                scored.append((score, a))
        scored.sort(key=lambda x: (-x[0], x[1]["id"]))
        query_hits[qs] = [a["id"] for _, a in scored]
        query_details[qs] = [{"id": a["id"], "doc_id": a["doc_id"], "page": a["page"], "score": sc} for sc, a in scored[:10]]

    idx_p = out_dir / "annotation_index.json"
    idx_p.write_text(json.dumps({"annotations": normalized, "tag_index": tag_index, "doc_index": doc_index}, ensure_ascii=False, indent=2), encoding="utf-8")

    return {
        "case_id": case_data.get("case_id", "d27-case"),
        "status": "completed",
        "annotation_count": len(normalized),
        "duplicate_count": len(duplicates),
        "tag_index": tag_index,
        "doc_index": doc_index,
        "orphan_annotations": orphans,
        "duplicates": duplicates,
        "query_hits": query_hits,
        "query_details": query_details,
        "artifacts": [{"path": str(idx_p), "kind": "json"}],
        "limitations": ["Operates strictly on provided local annotation library; unlinked annotations are preserved and flagged as orphans."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Organizing & Retrieving Literature Annotations")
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

    res = organize_notes(case_data, in_dir, out_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "annotations": res["annotation_count"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
