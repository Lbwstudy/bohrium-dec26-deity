#!/usr/bin/env python3
"""Citation Integrity, DOI Format & Claim-vs-Reference Verification (challenge-cbe96f01)."""
import argparse
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any


def load_manuscript(case_data: dict[str, Any], in_dir: Path) -> str:
    txt = str(case_data.get("manuscript_text") or "")
    if txt:
        return txt
    for dp in sorted(in_dir.rglob("*.docx")):
        try:
            with zipfile.ZipFile(dp) as zf:
                root = ET.fromstring(zf.read("word/document.xml"))
            return "\n".join("".join(t.text for t in p.iter() if t.tag.endswith("}t") and t.text) for p in root.iter() if p.tag.endswith("}p"))
        except Exception:
            pass
    for mp in sorted(list(in_dir.rglob("*.md")) + list(in_dir.rglob("*.txt"))):
        if mp.name.lower() != "task.md":
            return mp.read_text(encoding="utf-8", errors="replace")
    return ""


def audit_citations(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    text = load_manuscript(case_data, in_dir)
    bib_list = case_data.get("bibliography") or []
    bib = {str(b.get("key")): b for b in bib_list if b.get("key")}

    num_keys = set(re.findall(r"\[(\d+)\]", text))
    author_year = sorted(set(re.findall(r"\([A-Z][A-Za-z]+(?:\s+et\s+al\.)?,\s*\d{4}[a-z]?\)", text)))
    cited_keys = sorted(num_keys)
    orphan_citations = [k for k in cited_keys if k not in bib]
    uncited_bib = [k for k in sorted(bib.keys()) if k not in cited_keys]

    doi_issues = []
    doi_pat = re.compile(r"^10\.\d{4,9}/[-._;()/:A-Za-z0-9]+$")
    for k, b in bib.items():
        d = str(b.get("doi") or "").strip()
        if d and not doi_pat.match(re.sub(r"^https?://(dx\.)?doi\.org/", "", d)):
            doi_issues.append({"key": k, "doi": d, "issue": "malformed_doi"})

    claim_audits = []
    for cl in (case_data.get("claims") or []):
        ck = str(cl.get("citation_key", ""))
        ctext = str(cl.get("claim", ""))
        ref = bib.get(ck)
        if not ref or not ref.get("abstract"):
            verdict = "unverifiable_from_local_sources"
        else:
            ct = {t for t in re.findall(r"[a-z0-9]+", ctext.lower()) if len(t) >= 4}
            rt = {t for t in re.findall(r"[a-z0-9]+", str(ref["abstract"]).lower()) if len(t) >= 4}
            ov = len(ct & rt) / max(1, len(ct))
            verdict = "supported" if ov >= 0.35 else "weak_or_needs_manual_check"
        claim_audits.append({"citation_key": ck, "claim": ctext[:120], "verdict": verdict})

    return {
        "case_id": case_data.get("case_id", "d34-case"),
        "status": "completed",
        "cited_keys": cited_keys,
        "author_year_citations": author_year,
        "orphan_citations": orphan_citations,
        "uncited_bibliography": uncited_bib,
        "doi_format_issues": doi_issues,
        "claim_audits": claim_audits,
        "limitations": ["Verification is strictly bounded to provided local bibliography records and abstracts; unprovided references are marked unverifiable."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Citation & Factual Claim Verification")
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
    res = audit_citations(case_data, in_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "orphans": len(res["orphan_citations"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
