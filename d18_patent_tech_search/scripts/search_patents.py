#!/usr/bin/env python3
"""Patent & Technical Literature Prior-Art Claim-Chart Engine (challenge-ad3e9357)."""
import argparse
import json
import re
from pathlib import Path
from typing import Any


def tokenize(text: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9]+", text.lower()) if len(t) >= 3}


def run_patent_search(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    patents = list(case_data.get("patent_records") or [])
    papers = list(case_data.get("scientific_papers") or [])
    if not patents and (in_dir / "patents.json").is_file():
        patents = json.loads((in_dir / "patents.json").read_text(encoding="utf-8"))

    query_elements = case_data.get("claim_elements") or []
    filing_date = str(case_data.get("target_filing_date") or "9999-12-31")
    q_tokens = tokenize(" ".join(query_elements))

    ranked_patents: list[dict[str, Any]] = []
    ipc_clusters: dict[str, list[str]] = {}
    for p in patents:
        pid = str(p.get("patent_id") or p.get("id") or "unknown")
        p_text = f"{p.get('title', '')} {p.get('abstract', '')} {' '.join(p.get('claims', []))}"
        p_tokens = tokenize(p_text)
        overlap = sorted(q_tokens & p_tokens)
        cov = round(len(overlap) / max(1, len(q_tokens)), 4)
        p_date = str(p.get("priority_date") or p.get("publication_date") or "9999-12-31")
        is_prior_art = p_date < filing_date
        el_chart = [{"element": el, "matched": bool(tokenize(el) & p_tokens)} for el in query_elements]
        for code in (p.get("ipc_cpc") or []):
            ipc_clusters.setdefault(str(code), []).append(pid)
        ranked_patents.append({
            "patent_id": pid, "record_type": "patent", "ipc_cpc": p.get("ipc_cpc", []),
            "priority_date": p_date, "is_prior_art": is_prior_art,
            "element_coverage": cov, "matched_tokens": overlap[:15], "claim_chart": el_chart,
        })
    ranked_patents.sort(key=lambda x: (-int(x["is_prior_art"]), -x["element_coverage"]))

    paper_refs = [
        {"paper_id": r.get("id") or r.get("doi"), "title": r.get("title"), "year": r.get("year"), "record_type": "scientific_paper"}
        for r in papers
    ]

    return {
        "case_id": case_data.get("case_id", "d18-case"),
        "status": "completed",
        "target_filing_date": filing_date,
        "prior_art_patents": ranked_patents,
        "scientific_comparison_papers": paper_refs,
        "ipc_cpc_clusters": ipc_clusters,
        "limitations": [
            "Grounded strictly in finite local patent/paper corpus (e.g. USPTO facsimiles + comparison papers).",
            "Does not constitute formal legal FTO advice or live external USPTO/EPO registry search.",
        ],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Patent & Technical Literature Prior-Art Search")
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
    res = run_patent_search(case_data, in_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "patents": len(res["prior_art_patents"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
