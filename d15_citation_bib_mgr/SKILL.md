---
name: citation-bib-mgr
description: Parse, deduplicate, normalize, and format BibTeX/CSL-JSON citations with missing-field diagnostics.
---

# 参考文献与引用管理 (citation-bib-mgr)

## When to Use
Use this skill whenever the task requires **参考文献与引用管理**: Parse, deduplicate, normalize, and format BibTeX/CSL-JSON citations with missing-field diagnostics.

## Workflow
1. **Intake**: Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`.
2. **Execute**: Run `python3 scripts/manage_bib.py --input-dir /input --out-dir /app/output`.
3. **Verify**: Run `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`.

## Rules & Guardrails
- Follow `/input/case.json` `output_contract` strictly.
- Preserve all factual claims, citations, and numerical values without fabrication.
- Ensure all generated artifacts exist and are non-empty.
