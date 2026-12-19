#!/usr/bin/env python3
"""Research Methods & Statistical Rigor Reviewer (challenge-9e7302fd)."""
import argparse
import json
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any


def load_methods_results(case_data: dict[str, Any], in_dir: Path) -> str:
    txt = str(case_data.get("methods_text", "") + " " + case_data.get("results_text", "")).strip()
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


def review_methods(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    raw = load_methods_results(case_data, in_dir)
    text = raw.lower()
    flags = []
    if ("t-test" in text or "anova" in text) and not any(k in text for k in ("shapiro", "normal", "kolmogorov", "q-q")):
        flags.append({"severity": "medium", "issue": "parametric_test_without_normality_check", "recommendation": "Verify normality (Shapiro-Wilk) or pair with Mann-Whitney/Kruskal-Wallis."})
    if any(k in text for k in ("multiple", "endpoints", "pairwise", "genes", "features")) and not any(k in text for k in ("fdr", "bonferroni", "holm", "benjamini", "tukey")):
        flags.append({"severity": "high", "issue": "multiple_comparisons_without_correction", "recommendation": "Apply Benjamini-Hochberg FDR or Holm-Bonferroni adjustment."})
    if not any(k in text for k in ("power", "sample size", "g*power", "样本量")):
        flags.append({"severity": "medium", "issue": "missing_sample_size_or_power_justification", "recommendation": "Report a priori power/sample-size calculation or minimum detectable effect."})
    if any(k in text for k in ("machine learning", "classifier", "regression", "random forest", "neural")) and not any(k in text for k in ("cross-validation", "test set", "held-out", "validation split")):
        flags.append({"severity": "high", "issue": "predictive_model_without_validation_split", "recommendation": "Evaluate on strictly held-out test set or nested cross-validation."})
    if not any(k in text for k in ("effect size", "cohen", "eta", "confidence interval", "95% ci", "ci")):
        flags.append({"severity": "low", "issue": "missing_effect_size_or_ci", "recommendation": "Pair p-values with effect sizes and 95% confidence intervals."})

    return {
        "case_id": case_data.get("case_id", "d33-case"),
        "status": "completed",
        "method_stat_flags": flags,
        "flag_count": len(flags),
        "high_severity_count": sum(1 for f in flags if f["severity"] == "high"),
        "limitations": ["Review findings are strictly grounded in the provided manuscript Methods/Results text."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Research Methods & Statistics Audit")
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
    res = review_methods(case_data, in_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "flags": res["flag_count"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
