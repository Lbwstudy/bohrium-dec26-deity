---
name: ppt-gen-edit
description: Generate and iteratively edit academic PPTX slide specs, speaker notes, and layout templates.
---

# 学术 PPT 生成与编辑 (ppt-gen-edit)

## When to Use
Use this skill whenever the task requires **学术 PPT 生成与编辑**: Generate and iteratively edit academic PPTX slide specs, speaker notes, and layout templates.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/edit_ppt.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
