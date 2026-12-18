---
name: lab-notebook-org
description: Structure raw lab notes into standardized ELN entries with timestamps, reagents, and observations.
---

# 电子实验记录整理 (lab-notebook-org)

## When to Use
Use this skill whenever the task requires **电子实验记录整理**: Structure raw lab notes into standardized ELN entries with timestamps, reagents, and observations.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/organize_eln.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
