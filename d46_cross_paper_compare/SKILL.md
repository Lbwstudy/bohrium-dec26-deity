---
name: cross-paper-compare
description: Build structured comparison matrices across multiple papers (methods, datasets, metrics, limitations).
---

# 多篇文献对比分析 (cross-paper-compare)

## When to Use
Use this skill whenever the task requires **多篇文献对比分析**: Build structured comparison matrices across multiple papers (methods, datasets, metrics, limitations).

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/compare_papers.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
