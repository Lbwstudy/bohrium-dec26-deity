---
name: ppt-template-adapt
description: Adapt academic slide content across conference/university templates with font, margin, and ratio checks.
---

# 学术 PPT 模板与格式适配 (ppt-template-adapt)

## When to Use
Use this skill whenever the task requires **学术 PPT 模板与格式适配**: Adapt academic slide content across conference/university templates with font, margin, and ratio checks.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/adapt_ppt_template.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
