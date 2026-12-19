# 科研写作｜语境判别：AI 特征是否构成编辑问题 (ai-53cb5f80) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER rewrite the original manuscript text — this task is strictly contextual triage (`不改写原文`).
- NEVER add, drop, or rename candidate IDs (`不扩大候选范围`).
- Binary label MUST be strictly `应修改` or `应保留` — never output ambiguous third categories like `视情况而定`.
- Protect necessary scientific hedging, negative results, methods sequencing, and author-locked spans against false-positive over-editing (`防止严重误伤`).

## Edge-Case Matrix
- **Parallel numbering (`首先/其次/再次`) in Methods**: Legitimate procedural ordering -> `应保留`
- **Contrastive sentence (`不仅...而且...` / `whereas`) comparing Control vs Treatment**: Genuine experimental contrast -> `应保留`
- **Author-locked or out-of-scope span containing AI cliché**: Boundary protection overrides style preference -> `应保留`
- **Empty hype (`开创性`/`unprecedented`) unsupported by results**: Editorial defect -> `应修改` with direction only (no rewrite)
