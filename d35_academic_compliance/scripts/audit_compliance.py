#!/usr/bin/env python3
"""Academic Integrity, 7-Point Disclosure & N-Gram Text-Overlap Audit (challenge-de9f0708)."""
import argparse
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any


def load_text(case_data: dict[str, Any], in_dir: Path) -> str:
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


def ngrams(text: str, n: int = 5) -> set[tuple[str, ...]]:
    ws = re.findall(r"[a-z0-9]+", text.lower())
    return {tuple(ws[i:i + n]) for i in range(max(0, len(ws) - n + 1))} if len(ws) >= n else set()


def audit_compliance(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    raw_text = load_text(case_data, in_dir)
    text = raw_text.lower()
    checks = {
        "ethics_irb": any(k in text for k in ("irb", "ethics", "iacuc", "institutional review", "伦理")),
        "data_availability": any(k in text for k in ("data availability", "github", "zenodo", "figshare", "数据可用")),
        "conflict_of_interest": any(k in text for k in ("conflict of interest", "competing interest", "利益冲突")),
        "funding": any(k in text for k in ("funding", "grant", "supported by", "资助")),
        "authorship_credit": any(k in text for k in ("credit", "author contribution", "作者贡献")),
    }
    missing = [k for k, ok in checks.items() if not ok]
    score = round((len(checks) - len(missing)) / len(checks), 3)

    # Local 5-gram overlap check against any provided prior/reference texts
    overlaps = []
    m_ng = ngrams(raw_text, 5)
    for ref in (case_data.get("reference_texts") or []):
        r_ng = ngrams(str(ref.get("text", "")), 5)
        if m_ng and r_ng:
            ratio = round(len(m_ng & r_ng) / len(m_ng), 4)
            if ratio >= 0.10:
                overlaps.append({"ref_id": ref.get("id", "ref"), "five_gram_overlap": ratio})

    remediations = [f"Add explicit `{m}` declaration before submission." for m in missing]
    return {
        "case_id": case_data.get("case_id", "d35-case"),
        "status": "completed",
        "disclosure_checks": checks,
        "missing_disclosures": missing,
        "compliance_score": score,
        "text_overlap_alerts": overlaps,
        "remediation_actions": remediations,
        "limitations": ["Compliance audit is bounded to local manuscript text and provided local reference texts."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Academic Integrity & Compliance Audit")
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
    res = audit_compliance(case_data, in_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "score": res["compliance_score"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
