---
name: grant-proposal
description: Structure NSFC/NIH/ERC-style grant proposals with立项依据, research plan, innovation, and budget.
---

# 基金申请书撰写 (grant-proposal)

## When to Use
Use this skill whenever the task requires **基金申请书撰写**: Structure NSFC/NIH/ERC-style grant proposals with立项依据, research plan, innovation, and budget.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/draft_grant.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
