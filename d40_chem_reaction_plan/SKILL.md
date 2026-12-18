---
name: chem-reaction-plan
description: Plan retrosynthetic routes with step-economy, reagent safety, and yield/condition notes.
---

# 化学合成路线规划 (chem-reaction-plan)

## When to Use
Use this skill whenever the task requires **化学合成路线规划**: Plan retrosynthetic routes with step-economy, reagent safety, and yield/condition notes.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/plan_synthesis.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
