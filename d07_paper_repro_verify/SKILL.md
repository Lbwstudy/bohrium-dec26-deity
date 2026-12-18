---
name: paper-repro-verify
description: Run deterministic numerical verification, empirical grid-refinement convergence order p, and ODE Euler/RK4 residual checks for challenge-da62e8d4.
---

# 论文数值方法运行与验算 (`paper-repro-verify`)

## When to Use
Use this skill for **running and validating numerical methods from research papers** (`challenge-da62e8d4`).

## 3-Phase CLI Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/repro_verify.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`

## Output Contract Mapping
- `convergence_orders`: Pairwise empirical order $p = \log(e_1/e_2)/\log(h_1/h_2)$.
- `mean_observed_order`: Average observed convergence order.
- `ode_verification`: Exact vs Euler vs RK4 comparison when ODE test spec is provided.
- `missing_specs`: Honest reporting of missing ICs/BCs/hyperparameters.
## Execution & Verification Rules
- Always run `scripts/intake.py` first to inspect `/input/case.json` and all tabular/JSON/SQLite inputs.
- Preserve `case_id` and every required `output_contract` field in `/app/output/result.json`.
- Never fabricate missing experimental values, citations, or statistical significance.
- Run `scripts/verify_and_package.py` after execution to confirm schema, non-empty artifacts, and zero secrets.

## Edge-Case Handling
- **Missing or empty inputs**: Report explicit `limitations` or `missing_specs` without crashing.
- **Out-of-range / unrecognized units**: Route to quarantine / `needs_human_review.csv` instead of silent coercion.
- **Non-normal / unequal variance**: Automatically fall back to non-parametric tests (Spearman, Mann-Whitney U, Kruskal-Wallis).
