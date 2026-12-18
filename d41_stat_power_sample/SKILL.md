---
name: stat-power-sample
description: Compute statistical power, minimum sample size, effect size, and multiple-testing corrections.
---

# 统计检验与样本量计算 (stat-power-sample)

## When to Use
Use this skill whenever the task requires **统计检验与样本量计算**: Compute statistical power, minimum sample size, effect size, and multiple-testing corrections.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/calc_power.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
