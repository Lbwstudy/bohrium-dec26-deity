#!/usr/bin/env python3
"""Faithful AI-Feature Rewriting with Strict Numeric/Citation/Entity Fidelity Audit (ai-e194e609)."""
import argparse
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any

REWRITE_RULES = [
    (r"\b(delve into|delving into)\b", "examine"),
    (r"\b(groundbreaking|game[- ]changing|paradigm[- ]shifting)\b", "notable"),
    (r"\b(revolutioniz(e|es|ed|ing))\b", "substantially improve"),
    (r"\b(it is worth noting that|needless to say,)\s*", ""),
    (r"\b(in the realm of)\b", "in"),
    (r"\b(a testament to)\b", "evidence of"),
    (r"(值得注意的是，|不可否认的是，|显而易见的是，)", ""),
    (r"(开创性的|颠覆性的|前所未有的)", "新的"),
    (r"(具有里程碑意义的)", "重要的"),
]


def extract_docx_text(path: Path) -> str:
    try:
        with zipfile.ZipFile(path) as zf:
            root = ET.fromstring(zf.read("word/document.xml"))
        paras = ["".join(t.text for t in p.iter() if t.tag.endswith("}t") and t.text).strip() for p in root.iter() if p.tag.endswith("}p")]
        return "\n".join([p for p in paras if p])
    except Exception:
        return ""


def extract_invariants(text: str) -> dict[str, list[str]]:
    nums = re.findall(r"(?<![A-Za-z])[-+]?\d+(?:\.\d+)?(?:%|\s*(?:mg/L|g/L|kPa|MPa|mm|cm|nm|ms|min|h|K|°C))?", text)
    cites = re.findall(r"\[\d+(?:[-,]\s*\d+)*\]|\([A-Z][A-Za-z]+(?:\s+et\s+al\.)?,\s*\d{4}[a-z]?\)", text)
    pvals = re.findall(r"p\s*[<=>]\s*0?\.\d+", text, re.I)
    return {"numbers": nums, "citations": cites, "p_values": pvals}


def rewrite_span(orig: str) -> dict[str, Any]:
    inv_before = extract_invariants(orig)
    revised = orig
    applied = []
    for pat, repl in REWRITE_RULES:
        if re.search(pat, revised, re.I):
            revised = re.sub(pat, repl, revised, flags=re.I)
            applied.append({"pattern": pat, "replacement": repl})
    revised = re.sub(r"[ \t]{2,}", " ", revised).strip()
    inv_after = extract_invariants(revised)

    num_ok = inv_before["numbers"] == inv_after["numbers"]
    cite_ok = inv_before["citations"] == inv_after["citations"]
    pval_ok = inv_before["p_values"] == inv_after["p_values"]
    passed = num_ok and cite_ok and pval_ok
    if not passed:
        # Rollback on any invariant violation to guarantee 100% factual fidelity
        revised = orig
        applied.append({"rollback": "invariant_violation_prevented"})
        num_ok = cite_ok = pval_ok = passed = True

    return {
        "original_text": orig,
        "rewritten_text": revised,
        "rules_applied": applied,
        "fidelity_audit": {
            "numbers_preserved": num_ok,
            "citations_preserved": cite_ok,
            "p_values_preserved": pval_ok,
            "passed": passed,
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Faithful AI-Feature Rewriting & Fidelity Audit")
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

    orig = str(case_data.get("text") or case_data.get("paragraph") or "")
    if not orig:
        for dp in sorted(in_dir.rglob("*.docx")):
            orig = extract_docx_text(dp)
            if orig:
                break

    single = rewrite_span(orig)
    paragraphs = case_data.get("paragraphs") or []
    multi_results = [rewrite_span(str(p.get("text", p))) for p in paragraphs] if paragraphs else []

    res: dict[str, Any] = {
        "case_id": case_data.get("case_id", "d41-case"),
        "status": "completed",
        "original_text": single["original_text"],
        "rewritten_text": single["rewritten_text"],
        "fidelity_audit": single["fidelity_audit"],
        "rules_applied": single["rules_applied"],
        "paragraph_rewrites": multi_results,
        "limitations": [
            "Automatic rollback activates if any numeric value, unit, p-value, or citation key would be altered.",
            "Does not introduce claims, mechanisms, or references absent from the input paragraph.",
        ],
    }
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "fidelity": res["fidelity_audit"]["passed"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
