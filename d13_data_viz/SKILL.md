---
name: sci-data-viz
description: "Publication-grade scientific plotting over CSV/TSV and SQLite databases using Okabe-Ito colorblind-safe palettes, editable SVG (svg.fonttype=none) + 300-DPI PNG exports, captions with sample size n, and automated PIL visual QA for challenge-9562cc8d."
---

# 科研数据可视化 (`sci-data-viz` / `challenge-9562cc8d`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **科研数据可视化** (`challenge-9562cc8d`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Inspect all CSV/TSV/SQLite datasets in `/input/` and read plotting objectives/units in `case.json` and `task.md`.
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **Match Chart Type to Data Structure**: Heatmap for pairwise correlations, grouped scatter+OLS for continuous relationships, boxplot/violin+CI for categorical comparisons.
2. **Enforce Publication Typography & Colorblind Safety**: Use Okabe-Ito palette, remove top/right spines, set `svg.fonttype='none'` so SVG text stays editable, and annotate sample size `n` and `r` directly.
3. **Run Automated PIL Visual QA**: Verify every exported PNG has `bytes > 0`, expected DPI dimensions, and `pixel_std > 5.0`.
4. **Deliver Complete `figure_manifest.json`**: Record exact paths, captions, units, and dataset attribution.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/build_sci_viz.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: NEVER export blank or uninspected figures.
- **STRICT**: Always export both 300-DPI PNG preview and editable SVG.
- **STRICT**: Preserve exact dataset attribution (e.g. Bezdek Iris / Concrete / Wine).

## 6. Output Deliverables & Contract Mapping
- `/app/output/fig1_correlation_heatmap.{png,svg}`, `fig2_scatter_ols.{png,svg}`, `figure_manifest.json`, and `result.json`.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Categorical grouping column present | Auto-encodes groups with Okabe-Ito colors and per-group `n` in legend |
| Headless Linux Harbor container | Forces `matplotlib.use('Agg')` before pyplot import |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/chart_selection_matrix.md`
- `references/viz_style_and_qa_guide.md`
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
