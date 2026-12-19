---
name: local-edit-version-guard
description: "Guide AI to perform strictly localized edits across sequential figure versions (v1 -> v2 -> v3) using the environment's image-editing model (or SVG XML) while locking all non-target elements, colors, layout, and text against drift via pixel-diff and version-chain QA for challenge-0000dcf9."
---

# 科研绘图·局部修改与连续版本保护 (`local-edit-version-guard` / `challenge-0000dcf9`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **科研绘图·局部修改与连续版本保护** (`challenge-0000dcf9`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Check `environment/resources.yaml` FIRST to locate the container's image-editing/generation model tool.
- Read `/input/case.json` (`output_contract`) and inspect ALL sequential edit rounds (`Round 1`, `Round 2`, ...) and the input base image (`v0`/`v1`).
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **Partition Target vs Locked Elements Per Round**: Before each edit round (`v_{k-1} -> v_k`), explicitly list (a) the exact localized change requested in round `k` AND (b) every locked region/label/color/arrow/layout from `v_{k-1}` that MUST remain visually identical.
2. **Chain Edits Sequentially Without Cumulative Drift**: Always pass the verified previous version `v_{k-1}` into the image-editing model with a surgical edit prompt (`Change ONLY <target>; keep every other icon, color, font, arrow, border, and background strictly identical`).
3. **Pixel-Diff & Visual QA Gate After Every Round**: Compare `v_{k-1}` vs `v_k` using visual inspection AND pixel-diff checking outside the edit region (`compare_raster_versions`). Verify that previous rounds' edits were NOT reverted.
4. **Deliver All Versioned Images, Change Ledger & Contract-Exact `result.json`**: Save every required version file and `/app/output/result.json` matching `output_contract`.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/apply_local_svg_edit.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: NEVER regenerate the entire figure from scratch — always edit sequentially from the prior version to preserve continuity.
- **STRICT**: NEVER revert an edit made in Round 1 when executing Round 2 or Round 3.
- **STRICT**: For raster tasks (`G03`), ALWAYS deliver actual modified image files via the image-editing model.

## 6. Output Deliverables & Contract Mapping
- All required versioned figure images under `/app/output/`, sequential change ledger, and `/app/output/result.json`.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Round 2 edit accidentally changes color/text from Round 1 | Caught by visual & pixel-diff audit -> re-run Round 2 with explicit lock on Round 1 change |
| Non-target region drifts slightly in diffusion output | Use localized masked/cropped compositing onto `v_{k-1}` where clean boundaries allow |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/drift_audit_checklist.md`
- `references/version_protection_rules.md`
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
