#!/usr/bin/env python3
"""Argument & Cross-Section Numerical/Claim Consistency Auditor (challenge-16d4414d)."""
import argparse
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any


def split_sections_from_text(raw: str) -> dict[str, str]:
    secs: dict[str, str] = {}
    cur = "Body"
    buf: list[str] = []
    hdr = re.compile(r"^#{1,3}\s*(Abstract|Introduction|Methods?|Materials?\s+and\s+Methods?|Results?|Discussion|Conclusions?)\b", re.I)
    for ln in raw.splitlines():
        m = hdr.match(ln.strip())
        if m:
            if buf:
                secs[cur] = "\n".join(buf).strip()
            cur = m.group(1).title()
            buf = []
        else:
            buf.append(ln)
    if buf:
        secs[cur] = "\n".join(buf).strip()
    return secs


def load_sections(case_data: dict[str, Any], in_dir: Path) -> dict[str, str]:
    if isinstance(case_data.get("sections"), dict) and case_data["sections"]:
        return {str(k): str(v) for k, v in case_data["sections"].items()}
    for dp in sorted(in_dir.rglob("*.docx")):
        try:
            with zipfile.ZipFile(dp) as zf:
                root = ET.fromstring(zf.read("word/document.xml"))
            raw = "\n".join("".join(t.text for t in p.iter() if t.tag.endswith("}t") and t.text) for p in root.iter() if p.tag.endswith("}p"))
            if raw.strip():
                return split_sections_from_text(raw)
        except Exception:
            pass
    for mp in sorted(list(in_dir.rglob("*.md")) + list(in_dir.rglob("*.txt"))):
        if mp.name.lower() != "task.md":
            return split_sections_from_text(mp.read_text(encoding="utf-8", errors="replace"))
    return {}


def audit_consistency(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    sections = load_sections(case_data, in_dir)
    n_by_sec = {sec: [int(m.group(1)) for m in re.finditer(r"\bn\s*=\s*(\d+)", txt, re.I)] for sec, txt in sections.items()}
    pct_by_sec = {sec: re.findall(r"\b\d+(?:\.\d+)?%", txt) for sec, txt in sections.items()}
    p_by_sec = {sec: re.findall(r"p\s*[<=>]\s*0?\.\d+", txt, re.I) for sec, txt in sections.items()}

    all_n = {n for ns in n_by_sec.values() for n in ns}
    contradictions = []
    if len(all_n) > 1:
        contradictions.append({"type": "sample_size_mismatch_across_sections", "severity": "high", "n_by_section": n_by_sec})

    # Detect overclaiming in Conclusion/Abstract when Results contain null findings
    res_txt = " ".join(v for k, v in sections.items() if "result" in k.lower()).lower()
    conc_txt = " ".join(v for k, v in sections.items() if any(w in k.lower() for w in ("conclus", "abstract"))).lower()
    if any(k in res_txt for k in ("not significant", "p > 0.05", "no difference")) and any(k in conc_txt for k in ("proves", "definitively demonstrates", "significant improvement across all")):
        contradictions.append({"type": "overclaiming_relative_to_null_results", "severity": "high", "note": "Conclusion/Abstract overstates non-significant Results"})

    return {
        "case_id": case_data.get("case_id", "d32-case"),
        "status": "completed",
        "sections_audited": sorted(sections.keys()),
        "n_claims_by_section": n_by_sec,
        "percentage_claims_by_section": pct_by_sec,
        "p_value_claims_by_section": p_by_sec,
        "contradictions": contradictions,
        "limitations": ["Cross-section numerical and claim audit bounded strictly to provided manuscript text."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Argument & Cross-Section Consistency Audit")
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
    res = audit_consistency(case_data, in_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "contradictions": len(res["contradictions"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
