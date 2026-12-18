---
name: graphical-abstract
description: Design high-impact Graphical Abstracts with visual hierarchy, color palette, and SVG/JSON layout.
---

# Graphical Abstract（图形摘要） (graphical-abstract)

## When to Use
Use this skill whenever the task requires **Graphical Abstract（图形摘要）**: Design high-impact Graphical Abstracts with visual hierarchy, color palette, and SVG/JSON layout.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/render_ga.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
