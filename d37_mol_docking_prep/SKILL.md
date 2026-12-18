---
name: mol-docking-prep
description: Prepare protein-ligand structures, protonation/box configs, and rank docking poses.
---

# 分子对接前处理与分析 (mol-docking-prep)

## When to Use
Use this skill whenever the task requires **分子对接前处理与分析**: Prepare protein-ligand structures, protonation/box configs, and rank docking poses.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/prep_docking.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
