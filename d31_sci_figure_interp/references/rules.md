# 科研图表解析与深度解读 (challenge-f35e4ca5) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER fabricate exact decimal readings from a raster plot unless explicitly printed as a data label or companion table.
- NEVER guess whether unlabeled error bars represent SD, SEM, or 95% CI — mark `unspecified_error_bar_type`.
- NEVER extrapolate trends beyond the plotted X-axis domain.

## Edge-Case Matrix
- **Truncated Y-axis or log scale**: Explicitly warn reader so visual slope is not misinterpreted as linear magnitude
- **Low-resolution or clipped text**: Flag `low_resolution_warning` and abstain on unreadable tick values
- **Caption-vs-plot discrepancy**: Report both caption claim and visual observation explicitly

## Panel-by-Panel Axis & Uncertainty Readback
- Inventory every panel (A, B, C...) with exact axis labels, units, scale (linear/log), and error-bar/CI meaning before interpreting trends.
