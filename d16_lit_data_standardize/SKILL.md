---
name: lit-data-standardize
description: Standardize literature-extracted tables across 6 dimensions (field normalization, unit conversion, synonym canonicalization, zero-imputation missingness, deduplication, and cell-level provenance) for challenge-f4bca185.
---

# 文献抽取数据标准化 (`lit-data-standardize`)

## When to Use
Use this skill for **cleaning and standardizing data extracted from papers** (`challenge-f4bca185`).

## 3-Phase CLI Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/standardize_paper_data.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
## Execution & Verification Rules
- Always run `scripts/intake.py` first to inspect `/input/case.json` and all tabular/JSON/SQLite inputs.
- Preserve `case_id` and every required `output_contract` field in `/app/output/result.json`.
- Never fabricate missing experimental values, citations, or statistical significance.
- Run `scripts/verify_and_package.py` after execution to confirm schema, non-empty artifacts, and zero secrets.

## Edge-Case Handling
- **Missing or empty inputs**: Report explicit `limitations` or `missing_specs` without crashing.
- **Out-of-range / unrecognized units**: Route to quarantine / `needs_human_review.csv` instead of silent coercion.
- **Non-normal / unequal variance**: Automatically fall back to non-parametric tests (Spearman, Mann-Whitney U, Kruskal-Wallis).

## References & Examples
- See `references/` for domain rules and checklists.
- See `examples/minimal_spec.json` and `examples/example_output_illustrative.json`.
- Ensure all outputs are UTF-8 encoded and traceable.
- Do not skip intake or verification phases.
- Report any partial results or missing inputs honestly.
