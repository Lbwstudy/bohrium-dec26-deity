# 多篇论文对照与整合 (challenge-95061011) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER rank methods across incompatible datasets/splits as a fair head-to-head win.
- NEVER fabricate unreported metrics.

## Edge-Case Matrix
- **Same metric on different datasets**: Flagged in `metric_incomparabilities`
- **Missing metric in one paper**: Marked `not_reported` without imputation
