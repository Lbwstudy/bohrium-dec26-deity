# 统计分析与结果解读 (challenge-c0e1e220) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER claim observational correlation implies causation.
- NEVER relabel legacy paper baselines onto the current UCI/SQLite snapshot or claim unstated third-party approvals.
- Always report both parametric and non-parametric test results when assumptions are borderline.

## Edge-Case Matrix
- **Non-normal skewed variable**: Uses Spearman/Mann-Whitney/Kruskal alongside median + IQR
- **Multicollinearity (VIF > 5)**: Flagged explicitly in `ols_diagnostics.vif`
- **SQLite multi-table database**: Every table ingested and profiled separately
