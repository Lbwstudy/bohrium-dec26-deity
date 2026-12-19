---
name: lit-data-standardize
description: "Six-dimension literature-extracted table standardization (field normalization, SI unit conversion, synonym canonicalization, zero-imputation missingness, composite deduplication, cell provenance ledger) for challenge-f4bca185."
---

# 文献抽取数据清洗与标准化 (`lit-data-standardize` / `challenge-f4bca185`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **文献抽取数据清洗与标准化** (`challenge-f4bca185`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Inspect all extracted CSV/TSV tables, column dictionaries, and unit/synonym specs in `/input/`.
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **Normalize Schema Headers**: Map heterogeneous paper column headers to snake_case canonical names.
2. **Convert Explicit SI Units Deterministically**: Apply `references/unit_conversion_table.json` with exact rule IDs; route ANY unrecognized unit to `needs_human_review.csv`.
3. **Canonicalize Synonyms**: Map controlled aliases (`WT`/`wild-type` -> `wild_type`) while preserving raw values in `change_ledger.json`.
4. **Zero-Imputation Missingness & Deduplication**: Keep missing values empty (``) and drop exact composite duplicates with audit entries.
5. **Complete Cell Provenance**: Ensure every standardized cell traces via `source_paper_id + input_row_id + rule_id` back to the original paper.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/standardize_paper_data.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: NEVER impute or fabricate missing extracted values.
- **STRICT**: NEVER guess conversion factors for unknown units.

## 6. Output Deliverables & Contract Mapping
- `standardized_table.csv`, `needs_human_review.csv`, `change_ledger.json`, and `result.json`.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Unrecognized unit (`foo_unit`) | Routed to `needs_human_review.csv` with `R_UNKNOWN_UNIT` |
| Missing value (`N/A`, `--`) | Preserved empty with `R_MISSING_KEEP_EMPTY` |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/field_synonym_rules.json`
- `references/unit_conversion_table.json`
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
