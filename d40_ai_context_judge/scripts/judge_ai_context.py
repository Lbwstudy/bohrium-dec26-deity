#!/usr/bin/env python3
"""AI-Feature Context Judgment — Strict No-Rewrite Mode (ai-53cb5f80)."""
import argparse
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any

HYPE_PATTERNS = [
    r"\b(groundbreaking|revolutioniz\w*|unprecedented|game[- ]changing|paradigm[- ]shifting|delve into|testament to|tapestry of|it is worth noting that|in the realm of)\b",
    r"(开创性|颠覆性|前所未有|具有里程碑意义|值得注意的是|显而易见的是|不可否认的是|总而言之，综上所述|宛如|织就)",
]
LEGIT_SCI_PATTERNS = [
    r"\b(p\s*[<=>]|n\s*=|ci\s*=|r\^?2|anova|t-test|mann-whitney|whereas|compared with|first,|second,|third,|however,\s+limited to|does not support|no significant difference)\b",
    r"(显著差异|对照组|实验组|首先|其次|再次|局限性|样本量|仅适用于|未能证实|阴性结果|定义如下|步骤如下|显著高于|无统计学意义)",
]
LOCK_KEYWORDS = ("lock", "locked", "do not edit", "禁止修改", "锁定", "不可修改", "保留原文")


def extract_docx_paragraphs(path: Path) -> list[str]:
    try:
        with zipfile.ZipFile(path) as zf:
            root = ET.fromstring(zf.read("word/document.xml"))
        out = []
        for p in root.iter():
            if p.tag.endswith("}p"):
                txt = "".join(t.text for t in p.iter() if t.tag.endswith("}t") and t.text).strip()
                if txt:
                    out.append(txt)
        return out
    except Exception:
        return []


def load_candidates(case_data: dict[str, Any], in_dir: Path) -> list[dict[str, Any]]:
    for key in ("candidates", "items", "anchors", "candidate_list"):
        if isinstance(case_data.get(key), list) and case_data[key]:
            return case_data[key]
    for p in sorted(in_dir.rglob("*.json")):
        if p.name in ("case.json", "intake_manifest.json"):
            continue
        try:
            obj = json.loads(p.read_text(encoding="utf-8"))
            if isinstance(obj, dict):
                for key in ("candidates", "items", "anchors"):
                    if isinstance(obj.get(key), list) and obj[key]:
                        return obj[key]
            elif isinstance(obj, list) and obj and isinstance(obj[0], dict):
                if any(k in obj[0] for k in ("candidate_id", "id", "text", "snippet")):
                    return obj
        except Exception:
            continue
    return []


def evaluate_candidate(c: dict[str, Any]) -> dict[str, Any]:
    cid = c.get("candidate_id") or c.get("id") or "unknown"
    txt = str(c.get("text") or c.get("snippet") or c.get("excerpt") or "")
    ctx = str(c.get("context") or c.get("surrounding_text") or "")
    sec = str(c.get("section") or "").lower()
    lock_note = str(c.get("lock_status") or c.get("scope_note") or c.get("author_note") or "").lower()
    combined = f"{txt} {ctx}".lower()

    is_locked = bool(c.get("locked")) or any(k in lock_note for k in LOCK_KEYWORDS)
    hype_hits = [p for p in HYPE_PATTERNS if re.search(p, txt, re.I)]
    sci_hits = [p for p in LEGIT_SCI_PATTERNS if re.search(p, combined, re.I)]
    in_methods_or_def = any(k in sec for k in ("method", "方法", "definition", "定义", "result", "结果", "limit", "局限"))

    if is_locked:
        decision = "应保留"
        feature = "locked_or_out_of_scope_anchor"
        func = "author_locked_boundary_protected"
        direction = "尊重作者锁定范围，保持原文不动"
    elif hype_hits and not sci_hits:
        decision = "应修改"
        feature = "empty_hype_or_formulaic_ai_filler"
        func = "rhetorical_amplification_without_evidence"
        direction = "建议去除空泛修辞与套话，替换为具体定量或文献依据（本轮仅判别，不改写原文）"
    elif hype_hits and sci_hits and not in_methods_or_def:
        decision = "应修改"
        feature = "mixed_scientific_claim_with_ai_cliche"
        func = "overclaiming_overlay_on_factual_sentence"
        direction = "保留科学限定与定量信息，仅建议后续环节删除夸大或套话前缀（本轮不改写）"
    else:
        decision = "应保留"
        feature = "contextually_functional_academic_structure"
        func = "methods_order_definition_or_evidence_boundary"
        direction = "形式触发不构成编辑问题，承担明确学术功能，建议保留原文"

    return {
        "candidate_id": cid,
        "observed_feature": feature,
        "decision": decision,
        "context_function": func,
        "traceable_evidence": f"section={sec or 'unspecified'}; text='{txt[:140]}'; hype_hits={len(hype_hits)}; sci_hits={len(sci_hits)}; locked={is_locked}",
        "handling_direction": direction,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="AI-Feature Context Judgment (Strict No-Rewrite)")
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

    docx_info = {p.name: len(extract_docx_paragraphs(p)) for p in sorted(in_dir.rglob("*.docx"))}
    cands = load_candidates(case_data, in_dir)
    judgments = [evaluate_candidate(c) for c in cands]

    res: dict[str, Any] = {
        "case_id": case_data.get("case_id", "d40-case"),
        "status": "completed",
        "no_rewrite_enforced": True,
        "candidate_scope_expanded": False,
        "docx_files_inspected": docx_info,
        "judgments": judgments,
        "summary": {
            "total_candidates": len(judgments),
            "should_modify": sum(1 for j in judgments if j["decision"] == "应修改"),
            "should_keep": sum(1 for j in judgments if j["decision"] == "应保留"),
        },
        "limitations": [
            "Strict no-rewrite mode: outputs binary judgments and handling directions only without altering source text.",
            "Form-triggered candidates are never automatically classified as editorial defects without discourse-context verification.",
        ],
    }
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "judged": len(judgments)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
