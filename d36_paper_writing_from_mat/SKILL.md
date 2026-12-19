---
name: paper-writing-from-mat
description: "Assemble source-grounded IMRaD scientific manuscripts from heterogeneous research materials (notes, tables, code/metrics, references) with strict claim-to-material traceability and explicit [MISSING_MATERIAL] gap markers for challenge-308a6fdc."
---

# 基于研究材料撰写科研论文 (`paper-writing-from-mat` / `challenge-308a6fdc`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **基于研究材料撰写科研论文** (`challenge-308a6fdc`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Inventory ALL research materials in `/input/` (tables `.csv`, experiment logs, code/config files, literature notes `.md`/`.txt`, `.bib`, and `case.json`).
- Check target venue/genre, section requirements, and length/format constraints in `task.md` and `case.json`.
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **Build Material-to-Section Map First**: Assign each source file/record to Introduction, Methods, Results, or Discussion before drafting prose.
2. **Write Strictly Grounded IMRaD Prose**: Every quantitative number, baseline comparison, figure/table callout, and citation MUST trace to an exact `[Source: material_id]` entry in `evidence_map.json`.
3. **Cross-Check Cross-Section Consistency**: Ensure sample size `n`, dataset names, metrics, and conclusions match verbatim across Abstract, Methods, Results, and Discussion.
4. **Mark Material Gaps Explicitly**: When a required experimental detail, figure caption, or reference is missing from `/input/`, insert `[MISSING_MATERIAL: ...]` and list it in `missing_sections` — NEVER invent numbers or citations.
5. **Verify Artifacts & Contract**: Run `scripts/draft_paper_from_materials.py` and `scripts/verify_and_package.py` to guarantee non-empty `manuscript_draft.md`, `evidence_map.json`, and valid `result.json`.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/draft_paper_from_materials.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: NEVER fabricate experimental metrics, p-values, sample sizes, or bibliographic citations not present in `/input/`.
- **STRICT**: NEVER resolve conflicting numbers between a table and a note silently — surface the conflict explicitly.
- **STRICT**: Preserve exact technical terminology and units from the input materials.

## 6. Output Deliverables & Contract Mapping
- `/app/output/manuscript_draft.md` (editable IMRaD manuscript with `[Source: ...]` anchors) and `/app/output/evidence_map.json`.
- `/app/output/result.json` with `case_id`, `status`, `evidence_map`, `missing_sections`, `artifacts`, and `limitations`.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Missing figure caption or full-text citation | Insert `[MISSING_MATERIAL]` placeholder and list in `missing_sections` |
| Conflict between table metric and prose note | Report exact values from both sources and flag for author adjudication |
| Partial materials (e.g. only Methods & Results) | Draft available sections completely; set `status='partial_missing_materials'` |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/imrad_grounding_guide.md`
- `references/material_traceability_schema.md`
- `examples/minimal_spec.json` and `examples/example_output_illustrative.json` (illustrative interface examples only; never copy into real test results).

## 9. Mandatory Pre-Delivery Contract & Non-Clobbering Rule
- **NEVER let a helper script overwrite hidden `output_contract` fields**: Run the Phase 2 helper script writing JSON diagnostics to `/app/work/tool_output.json` (e.g. `--out /app/work/tool_output.json`) while saving auxiliary plots/CSVs/SVGs to `/app/output/`.
- **Synthesize Final `/app/output/result.json`**: Read `/input/case.json`'s `output_contract` (and `common/output-requirements.md` if present), then merge the deterministic evidence from `/app/work/tool_output.json` with your full domain reasoning into `/app/output/result.json` so **100% of `required_fields` + exact `case_id` are satisfied**.
- **Final Gate**: Run `python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json` and confirm `"passed": true` before finishing.

## 8. Final Pre-Delivery Self-Check (5-Dimension Rubric Alignment)
Before finishing, verify all 5 dimensions:
1. **Contract Completeness**: Every `output_contract` key and auxiliary deliverable file exists and is non-empty.
2. **Zero Fabrication**: All numbers, citations, IDs, and quotes trace directly to `/input` or deterministic script outputs.
3. **Edge-Case & Limitation Disclosure**: Explicitly state any missing inputs, assumptions, or scope boundaries.
4. **Cross-Check**: Reconcile script JSON/CSV outputs against raw `/input` materials.
5. **Clean Formatting**: Valid UTF-8 JSON/Markdown/CSV/SVG with no placeholder tokens.
