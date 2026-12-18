---
name: hypothesis-gen
description: Generate testable scientific hypotheses ranked by novelty, falsifiability, and experimental cost.
---

# 科学假设生成与评估 (hypothesis-gen)

## When to Use
Use this skill whenever the task requires **科学假设生成与评估**: Generate testable scientific hypotheses ranked by novelty, falsifiability, and experimental cost.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/gen_hypothesis.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
