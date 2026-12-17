---
name: experimental-feasibility-eval-skill
description: Harbor skill for 实验方案可行性评估 (challenge-2e2c5820) reading /input/case.json and writing verified outputs + result.json to /app/output/.
---
# 实验方案可行性评估
1. `python3 scripts/intake.py --case-json /input/case.json --out /app/work/intake.json`
2. `python3 scripts/eval_feasibility.py ... --out-dir /app/output`
3. `python3 scripts/verify_and_package.py --case-json /input/case.json --summary-json /app/output/summary.json --out-result /app/output/result.json`
