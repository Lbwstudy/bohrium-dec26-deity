---
name: chart-digitize
description: Extract numerical data series from scientific chart images into CSV/JSON with axis calibration.
---

# 科研图表数据提取 (chart-digitize)

## When to Use
Use this skill whenever the task requires **科研图表数据提取**: Extract numerical data series from scientific chart images into CSV/JSON with axis calibration.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/digitize.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
