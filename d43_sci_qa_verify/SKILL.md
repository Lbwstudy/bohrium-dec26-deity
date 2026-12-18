---
name: sci-qa-verify
description: Verify scientific claims against primary sources with confidence scores and contradiction flags.
---

# 科研问答与事实验证 (sci-qa-verify)

## When to Use
Use this skill whenever the task requires **科研问答与事实验证**: Verify scientific claims against primary sources with confidence scores and contradiction flags.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/verify_sci_qa.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
