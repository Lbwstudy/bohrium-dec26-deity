---
name: sci-figure-interp
description: "Structured scientific figure reading: panel inventory, axis/scale/unit extraction, visual-trend vs caption alignment, error-bar/sample-size ambiguity auditing, and strict anti-fabrication for challenge-f35e4ca5."
---

# 科研图表解析与深度解读 (`sci-figure-interp` / `challenge-f35e4ca5`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **科研图表解析与深度解读** (`challenge-f35e4ca5`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Inspect all `.png`/`.jpg`/`.svg` figure files, captions, paper `.md`/`.pdf` text, and companion tables in `/input/`.
- Run `scripts/interpret_sci_figures.py` to record pixel dimensions, resolution warnings, color density, and metadata ambiguity flags.
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **Decompose Multi-Panel Structure First**: List every sub-panel (`a`, `b`, `c`, ...) separately; never merge trends across panels with different axes or units.
2. **Audit Axes, Scales & Units Before Reading Curves**: Explicitly check linear vs log scale, truncated Y-axis origins, dual Y-axes, and exact units.
3. **Read Qualitative & Bounded Quantitative Trends**: State direction, inflection points, crossovers, and approximate ranges anchored to visible ticks (`~X to Y`), clearly separating exact annotated numbers from visual estimates.
4. **Cross-Check Caption vs Visual Content**: Verify whether legend colors/markers, sample sizes `n`, significance stars (`*`, `**`), and error-bar definitions (SD vs SEM vs 95% CI) match between caption and plot.
5. **Flag All Visual Ambiguities Honestly**: Explicitly record overlapping markers, clipped error bars, missing units, low-resolution labels, or unstated statistical tests in `ambiguities`.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/interpret_sci_figures.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: NEVER fabricate exact decimal readings from a raster plot unless explicitly printed as a data label or companion table.
- **STRICT**: NEVER guess whether unlabeled error bars represent SD, SEM, or 95% CI — mark `unspecified_error_bar_type`.
- **STRICT**: NEVER extrapolate trends beyond the plotted X-axis domain.

## 6. Output Deliverables & Contract Mapping
- `/app/output/result.json` preserving `case_id`, all `output_contract` fields, `images_inspected`, `panel_inventory`, `ambiguities`, and `limitations`.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Truncated Y-axis or log scale | Explicitly warn reader so visual slope is not misinterpreted as linear magnitude |
| Low-resolution or clipped text | Flag `low_resolution_warning` and abstain on unreadable tick values |
| Caption-vs-plot discrepancy | Report both caption claim and visual observation explicitly |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/figure_reading_checklist.md`
- `references/visual_uncertainty_protocol.md`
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
