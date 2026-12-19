---
name: annotation-organize
description: "Normalize, deduplicate, tag-index, and retrieve literature annotations/highlights with exact doc_id/page/section anchors and orphan detection for challenge-c050aaed."
---

# 文献批注整理与溯源检索 (`annotation-organize` / `challenge-c050aaed`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **文献批注整理与溯源检索** (`challenge-c050aaed`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Scan `/input/` for annotation JSON, CSV, Markdown highlight exports, and `case.json` retrieval queries.
- Preserve original `doc_id`, `page`, `section`, and verbatim `quote` fields without silently dropping unlinked items.
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **Ingest & Deduplicate**: Load all local annotation records across JSON/CSV, deduplicating identical `(doc_id, quote)` pairs while logging canonical IDs.
2. **Normalize Controlled Tags**: Lowercase/trim tags, split delimiter-joined tags, and build an inverted `tag_index` + `doc_index`.
3. **Flag Orphan Annotations**: Any highlight missing `doc_id` or page anchor is preserved and explicitly surfaced in `orphan_annotations`.
4. **Execute Provenance-Anchored Retrieval**: Rank annotations for each query using exact tag match + phrase match + token overlap, returning `id`, `doc_id`, `page`, and verbatim snippet.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/organize_annotations.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: NEVER fabricate `doc_id` or page numbers for orphan annotations.
- **STRICT**: NEVER modify verbatim highlight quotes during tag normalization.

## 6. Output Deliverables & Contract Mapping
- `/app/output/annotation_index.json` and `/app/output/result.json` with `tag_index`, `doc_index`, `orphan_annotations`, `query_hits`, `query_details`.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Orphan highlight without `doc_id` | Retained in index and explicitly listed in `orphan_annotations` |
| Duplicate highlights across exports | Merged cleanly with provenance logged in `duplicates` |
| Query with zero matching annotations | Returns empty list `[]` honestly without fabricating hits |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/annotation_schema.md`
- `references/retrieval_ranking_rules.md`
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
