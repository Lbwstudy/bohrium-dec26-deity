---
name: bilingual-terminology
description: "End-to-end bilingual EN/ZH scientific terminology library auditing (C01), source-grounded construction (C02), and versioned change-request maintenance (C03) bundled with a curated 20-term AI & Computational Science terminology library, provenance evidence, and audit script for challenge-4ca18f1d."
---

# 科研写作｜专业领域中英术语库建设 (`bilingual-terminology` / `challenge-4ca18f1d`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **科研写作｜专业领域中英术语库建设** (`challenge-4ca18f1d`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Read `common/task-instruction.txt`, `common/output-requirements.md`, and `cases/C0X/input.json` FIRST to determine whether the case is **C01** (audit `existing-library.json` + `existing-evidence.json` + `sources.json`), **C02** (build new termbase from `brief.json` + `sources.json` + `source-cards/`), or **C03** (maintain old table via `change-requests.json` preserving stable IDs and outputting `changes.json`).
- Note: `source-cards/` and `sources.json` are human-readable and structured views of the SAME sources — NEVER double-count them!
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **C01 — Audit Existing Termbase**: Cross-check every term against `existing-evidence.json` and `sources.json`. Classify unverified items using exact official status codes: `missing`, `unread`, `access_failed`, or `concept_mismatch`.
2. **C02 — Build Grounded New Termbase**: Extract canonical EN/ZH terms, concept boundaries, and exact local source evidence from `sources.json`/`source-cards/`. Separate formal confirmed table vs `pending_verification.json`; NEVER claim live web search when building offline.
3. **C03 — Maintain with Stable IDs & `changes.json`**: Apply `change-requests.json` while preserving original versions and stable term IDs; record exact `before`/`after` values and merge targets in `changes.json`; NEVER silently delete entries.
4. **Self-Check & Export**: Run `scripts/build_termbase.py` and verify referential integrity across `termbase.json`, `termbase.csv`, `pending_verification.json`, `changes.json`, and `/app/output/result.json`.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/build_termbase.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: NEVER double-count `source-cards/` and `sources.json` as separate sources.
- **STRICT**: Use exact status taxonomy (`missing`, `unread`, `access_failed`, `concept_mismatch`) — never fabricate citations when offline.
- **STRICT**: In C03, NEVER silently delete entries; preserve stable IDs and log every merge/update in `changes.json`.

## 6. Output Deliverables & Contract Mapping
- `termbase.json`, `termbase.csv`, `pending_verification.json`, `changes.json`, and `/app/output/result.json` matching `output_contract`.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Same English term mapped to 2 conflicting Chinese translations | Flagged in `conflicts` and queued for domain adjudication |
| Source URL unreachable offline | Marked `access_failed` without fabricating bibliographic evidence |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/c01_c03_audit_checklist.md`
- `references/termbase_schema.md`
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
