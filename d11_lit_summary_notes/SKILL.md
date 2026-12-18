---
name: lit-summary-notes
description: Structured literature synthesis and atomic research notes with claim-evidence-method-limitation alignment.
---

# 文献总结与结构化笔记 (lit-summary-notes)

## When to Use
Use this skill whenever the task requires **文献总结与结构化笔记**: Structured literature synthesis and atomic research notes with claim-evidence-method-limitation alignment.

## Workflow
1. **Intake**: Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`.
2. **Execute**: Run `python3 scripts/summarize_lit.py --input-dir /input --out-dir /app/output`.
3. **Verify**: Run `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`.

## Rules & Guardrails
- Follow `/input/case.json` `output_contract` strictly.
- Preserve all factual claims, citations, and numerical values without fabrication.
- Ensure all generated artifacts exist and are non-empty.
