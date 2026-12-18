---
name: methods-exp-write
description: Draft reproducible Methods and Experiments sections from protocol/code/config inputs with parameter tables.
---

# 方法与实验章节写作 (methods-exp-write)

## When to Use
Use this skill whenever the task requires **方法与实验章节写作**: Draft reproducible Methods and Experiments sections from protocol/code/config inputs with parameter tables.

## Workflow
1. **Intake**: Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`.
2. **Execute**: Run `python3 scripts/draft_methods.py --input-dir /input --out-dir /app/output`.
3. **Verify**: Run `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`.

## Rules & Guardrails
- Follow `/input/case.json` `output_contract` strictly.
- Preserve all factual claims, citations, and numerical values without fabrication.
- Ensure all generated artifacts exist and are non-empty.
