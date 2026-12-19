# 实验结果解读与异常排查 (challenge-8354c69a) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER fabricate wet-lab measurements, physical causes, or replicates.
- Explicitly retain all source unit, method, and threshold ambiguities.

## Edge-Case Matrix
- **12-sheet Excel workbook without openpyxl**: Native zipfile XML parser lists all sheets cleanly
- **Flatline sensor saturation**: Detected via `flat_ratio > 0.50` even when variance is 0
