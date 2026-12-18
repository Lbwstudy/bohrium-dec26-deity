---
name: patent-drafting
description: Draft invention disclosure and patent claims/embodiments with technical problem-solution-effect structure.
---

# 专利交底书撰写 (patent-drafting)

## When to Use
Use this skill whenever the task requires **专利交底书撰写**: Draft invention disclosure and patent claims/embodiments with technical problem-solution-effect structure.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/draft_patent.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
