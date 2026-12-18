---
name: research-trends
description: Analyze temporal publication trends, emerging topics, keyword bursts, and research frontier shifts.
---

# 研究趋势分析 (research-trends)

## When to Use
Use this skill whenever the task requires **研究趋势分析**: Analyze temporal publication trends, emerging topics, keyword bursts, and research frontier shifts.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/analyze_trends.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
