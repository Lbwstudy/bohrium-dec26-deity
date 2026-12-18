---
name: model-eval-bench
description: Run reproducible model benchmarking with confidence intervals, ablation tables, and statistical tests.
---

# 模型评测与基准对比 (model-eval-bench)

## When to Use
Use this skill whenever the task requires **模型评测与基准对比**: Run reproducible model benchmarking with confidence intervals, ablation tables, and statistical tests.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/eval_benchmark.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
