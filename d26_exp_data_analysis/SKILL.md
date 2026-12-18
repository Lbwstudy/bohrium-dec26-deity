---
name: exp-data-analysis
description: Perform statistical analysis, outlier detection, and hypothesis testing on experimental datasets.
---

# 实验数据分析 (exp-data-analysis)

## When to Use
Use this skill whenever the task requires **实验数据分析**: Perform statistical analysis, outlier detection, and hypothesis testing on experimental datasets.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/analyze_exp_data.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
