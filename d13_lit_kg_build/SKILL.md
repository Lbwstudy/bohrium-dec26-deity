---
name: lit-kg-build
description: Extract typed entities and relations from literature into a deduplicated knowledge graph (nodes, edges, triples).
---

# 文献知识图谱构建 (lit-kg-build)

## When to Use
Use this skill whenever the task requires **文献知识图谱构建**: Extract typed entities and relations from literature into a deduplicated knowledge graph (nodes, edges, triples).

## Workflow
1. **Intake**: Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`.
2. **Execute**: Run `python3 scripts/build_kg.py --input-dir /input --out-dir /app/output`.
3. **Verify**: Run `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`.

## Rules & Guardrails
- Follow `/input/case.json` `output_contract` strictly.
- Preserve all factual claims, citations, and numerical values without fabrication.
- Ensure all generated artifacts exist and are non-empty.
