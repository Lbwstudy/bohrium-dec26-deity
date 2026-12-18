---
name: sci-figure-gen
description: Generate publication-grade scientific figures (SVG/matplotlib) with colorblind-safe palettes.
---

# 科研配图生成 (sci-figure-gen)

## When to Use
Use this skill whenever the task requires **科研配图生成**: Generate publication-grade scientific figures (SVG/matplotlib) with colorblind-safe palettes.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/gen_sci_figure.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
