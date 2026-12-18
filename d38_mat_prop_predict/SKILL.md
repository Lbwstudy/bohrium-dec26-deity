---
name: mat-prop-predict
description: Screen candidate materials by composition/structure descriptors and target property constraints.
---

# 材料性质预测与筛选 (mat-prop-predict)

## When to Use
Use this skill whenever the task requires **材料性质预测与筛选**: Screen candidate materials by composition/structure descriptors and target property constraints.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/predict_mat_prop.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
