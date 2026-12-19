---
name: paper-repro-verify
description: "Implement and execute deterministic numerical methods from research papers, compute empirical grid convergence order p, L1/L2/Linf error norms, CFL/stability diagnostics, and honest paper-target discrepancy audits for challenge-da62e8d4."
---

# 论文数值方法运行与验算 (`paper-repro-verify` / `challenge-da62e8d4`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **论文数值方法运行与验算** (`challenge-da62e8d4`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Read the paper's numerical algorithm, equations, initial/boundary conditions (ICs/BCs), mesh/time-step parameters, and target tables in `/input/`.
- Identify any unstated parameters (tolerance, seed, boundary stencil, preconditioner) BEFORE coding the solver.
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **Implement Deterministic Solver with Fixed Seeds**: Write clean NumPy/SciPy numerical solvers matching the paper's discretization (FD/FV/RK/iterative solver) with explicit float64 precision.
2. **Verify Stability & Conservation First**: Check CFL condition (`|lam*dt|`), mass/energy conservation residuals, and monotonic convergence before comparing to paper tables.
3. **Compute Quantitative Convergence & Error Norms**: Run `scripts/repro_verify.py` to compute empirical order $p = \log(e_1/e_2)/\log(h_1/h_2)$, L1/L2/Linf norms, and relative/absolute deltas against paper-reported targets.
4. **Report Discrepancies & Missing Specs Honestly**: If computed values deviate from paper tables or ICs/BCs are underspecified, document exact deltas and hypotheses rather than tuning parameters blindly to fake a match.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/repro_verify.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: NEVER fabricate numerical outputs or copy paper table values into computed results.
- **STRICT**: Always report exact `dt`, `h`, solver order, random seed, and relative error against targets.

## 6. Output Deliverables & Contract Mapping
- `/app/output/result.json` with `convergence_orders`, `mean_observed_order`, `ode_verification`, `error_norms`, `target_checks`, and `missing_specs`.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Explicit time-stepper violates CFL stability | Report blow-up/stability factor and recommend smaller `dt` or implicit scheme |
| Missing initial or boundary condition in paper | Log in `missing_specs` and state exact assumption used for sensitivity test |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/numerical_repro_rubric.md`
- `references/stability_and_seed_guide.md`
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
