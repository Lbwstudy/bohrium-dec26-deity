---
name: bio-pathway-fig
description: Generate publication-ready biological mechanism and signaling pathway diagrams (SVG + JSON layout spec).
---

# 生物机制图与通路图 (bio-pathway-fig)

## When to Use
Use this skill whenever the task requires **生物机制图与通路图**: Generate publication-ready biological mechanism and signaling pathway diagrams (SVG + JSON layout spec).

## Workflow
1. **Intake**: Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`.
2. **Execute**: Run `python3 scripts/render_pathway.py --input-dir /input --out-dir /app/output`.
3. **Verify**: Run `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`.

## Rules & Guardrails
- Follow `/input/case.json` `output_contract` strictly.
- Preserve all factual claims, citations, and numerical values without fabrication.
- Ensure all generated artifacts exist and are non-empty.
