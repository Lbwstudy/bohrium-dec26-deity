---
name: exp-setup-roadmap
description: Generate experimental apparatus diagrams and multi-stage technical roadmaps (SVG + JSON spec).
---

# 实验装置与技术路线图 (exp-setup-roadmap)

## When to Use
Use this skill whenever the task requires **实验装置与技术路线图**: Generate experimental apparatus diagrams and multi-stage technical roadmaps (SVG + JSON spec).

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/render_roadmap.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
