# 研究方法与统计审查 (challenge-9e7302fd) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER fabricate statistical flaws not evidenced in the manuscript text.

## Edge-Case Matrix
- **Multiple endpoints tested with unadjusted t-tests**: Flags both `multiple_comparisons_without_correction` (high) and `parametric_test_without_normality_check` (medium)
