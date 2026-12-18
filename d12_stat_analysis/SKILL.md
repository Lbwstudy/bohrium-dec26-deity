---
name: sci-stat-analysis
description: Assumption-aware statistical analysis (Shapiro-Wilk, Levene, Pearson/Spearman, Welch/Mann-Whitney, ANOVA/Kruskal, Cohen's d, BH-FDR) over CSV/TSV and SQLite databases for challenge-c0e1e220.
---

# 统计分析与结果解读 (`sci-stat-analysis`)

## When to Use
Use this skill for **statistical analysis and interpretation** (`challenge-c0e1e220`) over CSV/TSV and SQLite `.db` datasets (including UCI Concrete/Iris/Wine snapshots).

## 3-Phase CLI Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/run_stat_analysis.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`

## Output Contract Mapping
- `analyses`: Per-table descriptives, Shapiro-Wilk normality, Levene homogeneity, FDR-adjusted correlations, and effect sizes (`cohens_d`).
- `stat_tables.json`: Full structured statistical tables.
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
