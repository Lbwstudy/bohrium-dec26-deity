---
name: peer-review-resp
description: Draft point-by-point peer-review rebuttal letters with manuscript diff anchors and polite tone.
---

# 审稿意见回复 (peer-review-resp)

## When to Use
Use this skill whenever the task requires **审稿意见回复**: Draft point-by-point peer-review rebuttal letters with manuscript diff anchors and polite tone.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/draft_rebuttal.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
