# 统计分析与结果解读 (challenge-c0e1e220) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER claim observational correlation implies causation.
- NEVER relabel legacy paper baselines onto the current UCI/SQLite snapshot or claim unstated third-party approvals.
- Always report both parametric and non-parametric test results when assumptions are borderline.

## Edge-Case Matrix
- **Non-normal skewed variable**: Uses Spearman/Mann-Whitney/Kruskal alongside median + IQR
- **Multicollinearity (VIF > 5)**: Flagged explicitly in `ols_diagnostics.vif`
- **SQLite multi-table database**: Every table ingested and profiled separately

## Assumption-First & SQLite Join Gate
- Inspect SQLite foreign keys and row counts before joining tables; report any dropped/null rows.
- Always run normality (Shapiro-Wilk) and homoscedasticity (Levene) checks before choosing parametric vs non-parametric tests.
