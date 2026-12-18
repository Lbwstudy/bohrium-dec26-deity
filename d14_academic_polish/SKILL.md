---
name: academic-polish
description: Academic English/Chinese polishing with terminology preservation, diff tracking, and zero-hallucination guardrails.
---

# 学术语言润色 (academic-polish)

## When to Use
Use this skill whenever the task requires **学术语言润色**: Academic English/Chinese polishing with terminology preservation, diff tracking, and zero-hallucination guardrails.

## Workflow
1. **Intake**: Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`.
2. **Execute**: Run `python3 scripts/polish_text.py --input-dir /input --out-dir /app/output`.
3. **Verify**: Run `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`.

## Rules & Guardrails
- Follow `/input/case.json` `output_contract` strictly.
- Preserve all factual claims, citations, and numerical values without fabrication.
- Ensure all generated artifacts exist and are non-empty.
