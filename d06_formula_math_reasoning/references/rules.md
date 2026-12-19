# 公式解析与数学推理核验 (challenge-7c37626c) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER invent definitions or units for symbols that are undefined in the paper.
- NEVER claim a derivation step is valid without checking sign errors, missing factors (e.g. `2`, `pi`), and dimensional consistency.

## Edge-Case Matrix
- **Division by zero or `log(<=0)` at test point**: Caught cleanly as `division_by_zero` / `domain_error` without crashing
- **Dimensionally mismatched LHS vs RHS**: Flagged `dimensional_audit.passed=false` with exact mismatch string
- **Symbol defined nowhere in paper**: Listed in `undefined_symbols` and `uncertainties`
