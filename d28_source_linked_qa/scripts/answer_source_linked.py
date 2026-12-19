#!/usr/bin/env python3
"""Source-Linked Question Answering over Research Libraries with TF-IDF Chunk Retrieval (challenge-80dd5ddc)."""
import argparse
import json
import math
import re
from collections import Counter
from pathlib import Path
from typing import Any


def toks(s: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9\u4e00-\u9fff]+", s.lower()) if len(t) >= 2]


def load_chunks(case_data: dict[str, Any], in_dir: Path) -> list[dict[str, str]]:
    chunks = []
    for d in (case_data.get("documents") or []):
        did = str(d.get("doc_id") or d.get("id") or "doc")
        txt = str(d.get("text") or d.get("content") or "")
        for idx, para in enumerate([p.strip() for p in re.split(r"\n{2,}", txt) if p.strip()], start=1):
            chunks.append({"doc_id": did, "chunk_id": f"{did}#c{idx}", "text": para})
    if not chunks:
        for p in sorted(list(in_dir.rglob("*.md")) + list(in_dir.rglob("*.txt"))):
            if p.name.lower() == "task.md":
                continue
            txt = p.read_text(encoding="utf-8", errors="replace")
            for idx, para in enumerate([x.strip() for x in re.split(r"\n{2,}", txt) if x.strip()], start=1):
                chunks.append({"doc_id": p.name, "chunk_id": f"{p.name}#c{idx}", "text": para[:500]})
    return chunks


def answer_questions(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    chunks = load_chunks(case_data, in_dir)
    questions = case_data.get("questions") or []
    n_docs = max(1, len(chunks))
    df_counts: Counter[str] = Counter()
    chunk_tf = []
    for c in chunks:
        tlist = toks(c["text"])
        tf = Counter(tlist)
        chunk_tf.append(tf)
        df_counts.update(tf.keys())

    answers = []
    for q in questions:
        q_str = q.get("question") if isinstance(q, dict) else str(q)
        qt = set(toks(q_str))
        scored = []
        for c, tf in zip(chunks, chunk_tf):
            score = sum(tf[t] * math.log((n_docs + 1) / (df_counts[t] + 1) + 1.0) for t in qt if t in tf)
            if score > 0:
                scored.append((round(score, 4), c["doc_id"], c["chunk_id"], c["text"][:260]))
        scored.sort(reverse=True)
        if not scored:
            answers.append({"question": q_str, "status": "insufficient_evidence", "answer": "No supporting passage found in the local library.", "citations": []})
        else:
            top = scored[:3]
            anchors = ", ".join(f"[{cid}]" for _, _, cid, _ in top)
            answers.append({
                "question": q_str, "status": "answered",
                "answer": f"Grounded in {anchors}: {top[0][3]}",
                "citations": [{"doc_id": did, "chunk_id": cid, "score": sc, "snippet": sn} for sc, did, cid, sn in top],
            })

    return {
        "case_id": case_data.get("case_id", "d28-case"),
        "status": "completed",
        "chunks_indexed": len(chunks),
        "answers": answers,
        "limitations": ["Answers are strictly grounded in retrieved local chunks; unsupported queries return 'insufficient_evidence'."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Source-Linked QA over Research Libraries")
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
    res = answer_questions(case_data, in_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "questions": len(res["answers"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
