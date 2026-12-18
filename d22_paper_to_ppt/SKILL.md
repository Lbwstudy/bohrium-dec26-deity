---
name: paper-to-ppt
description: Convert full research papers into structured academic slide decks with figure/table/equation mapping.
---

# 论文转学术 PPT (paper-to-ppt)

## When to Use
Use this skill whenever the task requires **论文转学术 PPT**: Convert full research papers into structured academic slide decks with figure/table/equation mapping.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/paper2ppt.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
