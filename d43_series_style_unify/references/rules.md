# 科研绘图·系列图的素材与风格统一 (challenge-c6011c12) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER rasterize editable SVG text into bitmaps or curves.
- Ensure `style_registry`, `asset_stage_mapping`, and `unified_files` are all non-empty.

## Edge-Case Matrix
- **Mixed CJK and Latin labels across panels**: Applies unified `DejaVu Sans, Noto Sans CJK SC, sans-serif` stack
