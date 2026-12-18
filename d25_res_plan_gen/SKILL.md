---
name: res-plan-gen
description: Generate structured research proposals with hypotheses, milestones, risk matrix, and resource estimates.
---

# 研究计划生成 (res-plan-gen)

## When to Use
Use this skill whenever the task requires **研究计划生成**: Generate structured research proposals with hypotheses, milestones, risk matrix, and resource estimates.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/gen_res_plan.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
