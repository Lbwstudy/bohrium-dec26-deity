# 科研绘图·关系图的箭头校正与版面重排 (challenge-1233bebf) — Operational Rules & Audit Gate

## Mandatory Guardrails
- This is a **raster image-input task (`调用生图模型完成修改`)** — ALWAYS produce the actual modified diagram image (`.png`/`.jpg`) via the environment's image-editing/generation model.
- NEVER alter, drop, or invent scientific nodes or relationships beyond the input specification.
- ALWAYS visually verify EVERY arrowhead direction and endpoint on the generated image before finishing.

## Edge-Case Matrix
- **Landscape-to-portrait reflow causes cramped labels**: Switch to clean top-to-bottom tiered layers with generous vertical spacing and wrapped multi-line box labels
- **Generated image reverses 1 arrow or misspells 1 label**: Detect in Visual QA and regenerate with explicit negative constraint ('do NOT point arrow from B to A; arrow MUST point from A to B')
