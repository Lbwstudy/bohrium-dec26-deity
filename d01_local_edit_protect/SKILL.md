---
name: local-edit-version-protection-skill
description: Harbor skill for 局部修改与连续版本保护 (challenge-0000dcf9) reading /input/case.json and writing verified outputs + result.json to /app/output/.
---
# 局部修改与连续版本保护
1. `python3 scripts/intake.py --case-json /input/case.json --out /app/work/intake.json`
2. `python3 scripts/edit_figure.py ... --out-dir /app/output`
3. `python3 scripts/verify_and_package.py --case-json /input/case.json --summary-json /app/output/summary.json --out-result /app/output/result.json`
