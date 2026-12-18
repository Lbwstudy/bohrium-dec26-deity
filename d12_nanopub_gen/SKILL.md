---
name: nanopub-gen
description: Generate RDF/TriG Nanopublications with assertion, provenance, and pubinfo graphs plus URI validation.
---

# Nanopublication (nanopub-gen)

## When to Use
Use this skill whenever the task requires **Nanopublication**: Generate RDF/TriG Nanopublications with assertion, provenance, and pubinfo graphs plus URI validation.

## Workflow
1. **Intake**: Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`.
2. **Execute**: Run `python3 scripts/build_nanopub.py --input-dir /input --out-dir /app/output`.
3. **Verify**: Run `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`.

## Rules & Guardrails
- Follow `/input/case.json` `output_contract` strictly.
- Preserve all factual claims, citations, and numerical values without fabrication.
- Ensure all generated artifacts exist and are non-empty.
