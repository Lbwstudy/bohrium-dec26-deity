---
name: sci-stat-analysis
description: "Assumption-first statistical analysis over CSV/TSV and SQLite databases: Shapiro-Wilk, Levene, Pearson/Spearman, Welch/Mann-Whitney, ANOVA/Kruskal, Cohen's d, eta-squared, 95% CI, BH-FDR, and OLS/VIF residual diagnostics for challenge-c0e1e220."
---

# 统计分析与结果解读 (`sci-stat-analysis` / `challenge-c0e1e220`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **统计分析与结果解读** (`challenge-c0e1e220`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Inspect all `.csv`, `.tsv`, and `.db`/`.sqlite` databases in `/input/` (including UCI Concrete 1030, Bezdek Iris 150, Wine 178 snapshots).
- Check exact row counts, missingness, and explicit dataset source attribution before selecting tests.
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **Test Assumptions FIRST**: Run Shapiro-Wilk normality and Levene homogeneity-of-variance diagnostics on every variable/group.
2. **Auto-Select Parametric vs Non-Parametric Tests**: Use Pearson/Student-t/ANOVA when assumptions hold; switch to Spearman/Welch-t/Mann-Whitney U/Kruskal-Wallis when violated.
3. **Report Effect Sizes + 95% CI + BH-FDR**: Always pair p-values with Cohen's d / $\eta^2$ / $r$, 95% confidence intervals, and Benjamini-Hochberg FDR q-values.
4. **Run OLS & Multicollinearity Diagnostics**: Report $R^2$, adjusted $R^2$, RMSE, residual Shapiro-Wilk p-value, and VIF (`VIF > 5` flagged).
5. **Separate Statistical Significance from Practical & Causal Claims**: Explicitly avoid causal language on observational datasets and preserve dataset-version attribution.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/run_stat_analysis.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: NEVER claim observational correlation implies causation.
- **STRICT**: NEVER relabel legacy paper baselines onto the current UCI/SQLite snapshot or claim unstated third-party approvals.
- **STRICT**: Always report both parametric and non-parametric test results when assumptions are borderline.

## 6. Output Deliverables & Contract Mapping
- `/app/output/stat_tables.json`, `/app/output/stat_report.md`, and `/app/output/result.json` preserving `case_id` and all `output_contract` fields.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Non-normal skewed variable | Uses Spearman/Mann-Whitney/Kruskal alongside median + IQR |
| Multicollinearity (VIF > 5) | Flagged explicitly in `ols_diagnostics.vif` |
| SQLite multi-table database | Every table ingested and profiled separately |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/stat_decision_tree.md`
- `references/uci_attribution_notes.md`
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
