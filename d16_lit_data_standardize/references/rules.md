# 文献抽取数据清洗与标准化 (challenge-f4bca185) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER impute or fabricate missing extracted values.
- NEVER guess conversion factors for unknown units.

## Edge-Case Matrix
- **Unrecognized unit (`foo_unit`)**: Routed to `needs_human_review.csv` with `R_UNKNOWN_UNIT`
- **Missing value (`N/A`, `--`)**: Preserved empty with `R_MISSING_KEEP_EMPTY`
