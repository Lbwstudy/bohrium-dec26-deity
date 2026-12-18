---
name: ppt-content-org
description: Structure academic presentation outlines, slide-by-slide talking points, and time-budgeted narrative.
---

# 学术汇报内容组织 (ppt-content-org)

## When to Use
Use this skill whenever the task requires **学术汇报内容组织**: Structure academic presentation outlines, slide-by-slide talking points, and time-budgeted narrative.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/organize_ppt.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
