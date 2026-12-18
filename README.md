# Bohrium AI Product Challenge (Dec 2026) — Deity Portfolio

Deterministic, source-grounded, and auditable scientific AI Skills built for the **Bohrium AI Product Challenge — Dec 2026** (`acct_deity`).

## Architecture & Engineering Principles
Every skill follows a strict **3-phase deterministic pipeline**:
1. **Intake (`scripts/intake.py`)**: Inspects `/input/case.json`, `task.md`, and all CSV/TSV/JSON/SQLite inputs with multi-encoding fallback.
2. **Core Solver (`scripts/<solver>.py`)**: Executes domain-specific computation, statistical testing, visualization, or provenance tracking with **zero fabrication** and **zero silent imputation**.
3. **Verify (`scripts/verify_and_package.py`)**: Enforces `case_id`, `output_contract` completeness, non-empty artifact checks, and zero-secret guardrails.

---

## Ready & Verified Submittable Skills (14/44)

| # | Package | Official Challenge ID | Core Script | Key Capabilities & Verification |
|-|-|-|-|-|
| 1 | `d01_multi_db_search` | `challenge-5c918ff0` | `federated_merge.py` | Multi-database federated search & deduplication (T1 E2E PASS) |
| 2 | `d02_latest_lit_tracking` | `challenge-1e85736f` | `track_incremental.py` | Snapshot diffing, DOI/arXiv/title dedup, version chains, delayed backfill (Domain E2E PASS) |
| 3 | `d03_exp_protocol_design` | `challenge-cf1995b5` | `design_protocol.py` | 3-version plan audit, finite domains, budget/booking arithmetic (Domain E2E PASS) |
| 4 | `d04_exp_feasibility_eval` | `challenge-2e2c5820` | `review_feasibility.py` | Experimental feasibility & confounder/control audit (T1 E2E PASS) |
| 5 | `d05_lit_screen_rank` | `challenge-2dd1f64c` | `screen_rank.py` | Dual-criteria literature screening & adjudication (T1 E2E PASS) |
| 6 | `d06_formula_math_reasoning` | `challenge-7c37626c` | `parse_verify_math.py` | Safe AST evaluation, symbol inventory, dimensional & singularity audit (Domain E2E PASS) |
| 7 | `d07_paper_repro_verify` | `challenge-da62e8d4` | `repro_verify.py` | Grid-refinement convergence order $p$ & Euler/RK4 ODE verification (Domain E2E PASS) |
| 8 | `d08_exp_param_optim` | `challenge-ec02b694` | `optimize_params.py` | Constrained experimental parameter optimization (T1 E2E PASS) |
| 9 | `d11_data_cleaning` | `challenge-a0e888fa` | `clean_sci_tables.py` | Multi-encoding (GBK/BOM/UTF-8), unit normalization, zero-imputation quarantine (Domain E2E PASS) |
| 10 | `d12_stat_analysis` | `challenge-c0e1e220` | `run_stat_analysis.py` | SQLite/CSV ingestion, Shapiro/Levene, parametric/non-parametric, Cohen's d, BH-FDR (Domain E2E PASS) |
| 11 | `d13_data_viz` | `challenge-9562cc8d` | `build_sci_viz.py` | 300-DPI PNG + SVG Okabe-Ito plots + PIL pixel-variance QA (Domain E2E PASS) |
| 12 | `d14_multistep_data_agent` | `agent-6aefb2fd` | `multistep_pipeline.py` | 4-stage leakage-free DAG, fold-internal standardization, 5-fold CV Ridge (Domain E2E PASS) |
| 13 | `d15_exp_anomaly_interp` | `challenge-8354c69a` | `interpret_anomalies.py` | MAD Z-score, flatline saturation, cross-trace drift, 5-section rubric (Domain E2E PASS) |
| 14 | `d16_lit_data_standardize` | `challenge-f4bca185` | `standardize_paper_data.py` | 6-dimension standardization, SI conversion, human-review routing, cell ledger (Domain E2E PASS) |

---

## Archived Skills (Quota 5/5 Reached)
- `d09_pdf_doc_parse` (`product-arena-08-3027d350`) — Archived (5/5 quota used)
- `d10_lit_translation` (`product-arena-01-5a9928c1`) — Archived (5/5 quota used)

---

## Remaining Submittable Roadmap (30/44)
- **Batch 2 (6)**: `challenge-0467f5db`, `challenge-ad3e9357`, `challenge-bace1c46`, `challenge-95061011`, `challenge-51977f9b`, `agent-f8fb8bda`
- **Batch 3 (6)**: `challenge-041f89c5`, `challenge-073af7d3`, `challenge-2bfd9194`, `challenge-666fefb0`, `challenge-c050aaed`, `challenge-80dd5ddc`
- **Batch 4 (6)**: `product-arena-09-0e8befd4`, `product-arena-10-760d1a0b`, `challenge-f35e4ca5`, `challenge-16d4414d`, `challenge-9e7302fd`, `challenge-cbe96f01`
- **Batch 5 (6)**: `challenge-de9f0708`, `challenge-308a6fdc`, `challenge-44dab433`, `challenge-b54a152b`, `challenge-4ca18f1d`, `ai-53cb5f80`
- **Batch 6 (6)**: `ai-e194e609`, `challenge-7817b701`, `challenge-c6011c12`, `challenge-1233bebf`, `challenge-0000dcf9`, `challenge-f2630d48` (+ `challenge-c429b75d` if counted in 44)
