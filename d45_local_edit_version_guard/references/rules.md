# 科研绘图·局部修改与连续版本保护 (challenge-0000dcf9) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER regenerate the entire figure from scratch — always edit sequentially from the prior version to preserve continuity.
- NEVER revert an edit made in Round 1 when executing Round 2 or Round 3.
- For raster tasks (`G03`), ALWAYS deliver actual modified image files via the image-editing model.

## Edge-Case Matrix
- **Round 2 edit accidentally changes color/text from Round 1**: Caught by visual & pixel-diff audit -> re-run Round 2 with explicit lock on Round 1 change
- **Non-target region drifts slightly in diffusion output**: Use localized masked/cropped compositing onto `v_{k-1}` where clean boundaries allow
