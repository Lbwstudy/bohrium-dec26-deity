---
name: bilingual-figure-text-fix-skill
description: Harbor skill for 文字修正与中英双语排版 (challenge-f2630d48) reading /input/case.json and writing verified outputs + result.json to /app/output/.
---
# 文字修正与中英双语排版
1. `python3 scripts/intake.py --case-json /input/case.json --out /app/work/intake.json`
2. `python3 scripts/fix_labels.py ... --out-dir /app/output`
3. `python3 scripts/verify_and_package.py --case-json /input/case.json --summary-json /app/output/summary.json --out-result /app/output/result.json`
