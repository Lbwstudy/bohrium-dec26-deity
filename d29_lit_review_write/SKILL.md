---
name: lit-review-write
description: Synthesize systematic literature reviews with PRISMA-style screening, thematic taxonomy, and open challenges.
---

# 综述论文撰写 (lit-review-write)

## When to Use
Use this skill whenever the task requires **综述论文撰写**: Synthesize systematic literature reviews with PRISMA-style screening, thematic taxonomy, and open challenges.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/write_review.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
