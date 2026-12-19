# 科研数据可视化 (challenge-9562cc8d) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER export blank or uninspected figures.
- Always export both 300-DPI PNG preview and editable SVG.
- Preserve exact dataset attribution (e.g. Bezdek Iris / Concrete / Wine).

## Edge-Case Matrix
- **Categorical grouping column present**: Auto-encodes groups with Okabe-Ito colors and per-group `n` in legend
- **Headless Linux Harbor container**: Forces `matplotlib.use('Agg')` before pyplot import
