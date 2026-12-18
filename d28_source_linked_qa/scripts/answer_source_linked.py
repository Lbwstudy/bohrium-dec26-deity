#!/usr/bin/env python3
"""Source-Linked Question Answering over Research Libraries (challenge-80dd5ddc)."""
import argparse
import json
import re
from pathlib import Path
from typing import Any


def toks(s: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9]+", s.lower()) if len(t) >= 3}


def answer_questions(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    docs = case_data.get("documents") or []
    if not docs and (in_dir / "documents.json").is_file():
        docs = json.loads((in_dir / "documents.json").read_text(encoding="utf-8"))
    questions = case_data.get("questions") or []

    answers = []
    for q in questions:
        q_str = q.get("question") if isinstance(q, dict) else str(q)
        qt = toks(q_str)
        scored = []
        for d in docs:
            did = d.get("doc_id") or d.get("id") or "doc"
            txt = str(d.get("text") or d.get("content") or "")
            dt = toks(txt)
            overlap = len(qt & dt)
            if overlap > 0:
                scored.append((overlap, did, txt[:220]))
        scored.sort(reverse=True)
        if not scored:
            answers.append({"question": q_str, "status": "insufficient_evidence", "citations": []})
        else:
            answers.append({
                "question": q_str,
                "status": "answered",
                "citations": [{"doc_id": did, "score": sc, "snippet": sn} for sc, did, sn in scored[:3]],
            })
    return {
        "case_id": case_data.get("case_id", "d28-case"),
        "status": "completed",
        "answers": answers,
        "limitations": ["Answers strictly grounded in local library documents."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Source-Linked Question Answering")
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
