---
name: classify-name-dedup
description: "Classify heterogeneous research libraries, generate deterministic collision-free canonical filenames, separate exact SHA-256 duplicates from near-duplicate version families, and emit a non-destructive workorder for challenge-666fefb0."
---

# 科研材料分类、命名与去重 (`classify-name-dedup` / `challenge-666fefb0`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **科研材料分类、命名与去重** (`challenge-666fefb0`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Scan `/input/` recursively with `scripts/intake.py` to discover all files, nested folders, aliases, and administrative workorders.
- Never delete or overwrite files inside `/input/` — emit an auditable non-destructive workorder.
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **7-Category Scientific Classification**: Classify every file into `paper`, `manuscript`, `dataset`, `code`, `figure`, `slide`, `note`, `bibliography`, or `config_or_data` using extension + content cues.
2. **Deterministic Canonical Naming**: Generate clean ASCII snake_case filenames (`<category>_<slug>.<ext>`) with automatic collision disambiguation (`_dupN`).
3. **2-Tier Deduplication**: Separate byte-identical exact duplicates (`SHA-256` match -> `quarantine_exact_duplicate`) from near-duplicate revisions (shared normalized stem with different hash -> `near_duplicate_candidates` for human review, NEVER auto-deleted!).
4. **Audit & Preserve Metadata**: Export complete `workorder`, `near_duplicate_candidates`, and `naming_collisions_resolved` into `/app/output/result.json`.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/classify_dedup_files.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: NEVER auto-delete near-duplicates with different SHA-256 hashes (they may be distinct revisions).
- **STRICT**: NEVER lose original relative path provenance (`original -> proposed_name`).

## 6. Output Deliverables & Contract Mapping
- `/app/output/result.json` with `total_files`, `duplicate_count`, `near_duplicate_candidates`, `naming_collisions_resolved`, `workorder`.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Two different files normalize to the same canonical name | Automatically disambiguated and logged in `naming_collisions_resolved` |
| Same stem with `v1`/`v2`/`final` suffix and different content | Flagged as `near_duplicate_candidates`, NOT exact duplicate |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/dedup_safety_rules.md`
- `references/naming_taxonomy.md`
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
