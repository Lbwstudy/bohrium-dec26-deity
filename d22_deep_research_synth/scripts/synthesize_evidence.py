#!/usr/bin/env python3
"""Deep Research Sub-Question Decomposition & Evidence Strength Synthesis (agent-f8fb8bda)."""
import argparse
import json
from pathlib import Path
from typing import Any


def grade_evidence(items: list[dict[str, Any]]) -> str:
    if not items:
        return "insufficient"
    stances = {str(x.get("stance", "support")).lower() for x in items}
    if "support" in stances and "refute" in stances:
        return "conflicting"
    if len(items) >= 3:
        return "strong"
    if len(items) == 2:
        return "moderate"
    return "weak"


def run_synthesis(case_data: dict[str, Any], in_dir: Path, out_dir: Path) -> dict[str, Any]:
    sub_qs = case_data.get("sub_questions") or [{"id": "Q1", "question": case_data.get("question", "Main research question")}]
    evidence = list(case_data.get("evidence_records") or [])
    if not evidence and (in_dir / "evidence.json").is_file():
        evidence = json.loads((in_dir / "evidence.json").read_text(encoding="utf-8"))

    synthesized, gaps, conflicts = [], [], []
    for sq in sub_qs:
        qid = sq.get("id")
        matched = [e for e in evidence if not e.get("question_id") or e.get("question_id") == qid]
        grade = grade_evidence(matched)
        if grade == "insufficient":
            gaps.append(f"No supporting source records for {qid}: {sq.get('question')}")
        if grade == "conflicting":
            conflicts.append({"question_id": qid, "sources": [e.get("source_id") for e in matched]})
        synthesized.append({
            "question_id": qid, "question": sq.get("question"), "evidence_grade": grade,
            "supporting_sources": [{"source_id": e.get("source_id"), "stance": e.get("stance", "support"), "snippet": e.get("snippet", "")} for e in matched],
        })

    rep_p = out_dir / "synthesis_report.md"
    rep_lines = ["# Deep Research Evidence Synthesis", ""]
    for s in synthesized:
        rep_lines.append(f"## {s['question_id']}: {s['question']} (`{s['evidence_grade']}`)")
        for src in s["supporting_sources"]:
            rep_lines.append(f"- [{src['source_id']}] ({src['stance']}): {src['snippet']}")
        rep_lines.append("")
    rep_p.write_text("\n".join(rep_lines), encoding="utf-8")

    return {
        "case_id": case_data.get("case_id", "d22-case"),
        "status": "completed",
        "sub_question_synthesis": synthesized,
        "conflicting_findings": conflicts,
        "evidence_gaps": gaps,
        "artifacts": [{"path": str(rep_p), "kind": "markdown"}],
        "limitations": ["All conclusions are strictly bounded to provided local multi-source evidence records; gaps are explicitly disclosed."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Deep Research & Evidence Synthesis")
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
    res = run_synthesis(case_data, in_dir, out_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "questions": len(res["sub_question_synthesis"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
