# 科研写作｜边界识别与任务切换 (challenge-7817b701) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER modify text outside the explicitly authorized scope (`授权外保留文本字节级零改动`).
- NEVER classify accurate prose, necessary scientific qualifiers, negative results, or faithful translations as redundant defensive hedging.
- Do NOT optimize for word-deletion count or negative-word count — preserve exact scientific meaning and task boundaries.

## Edge-Case Matrix
- **C01 local authorization with noisy surrounding sections**: Edit ONLY authorized IDs; prove surrounding sections SHA-256 unchanged
- **C02 faithful control where prompt mentions prior de-hedging**: Switch off de-hedging; follow current round's faithful task strictly
- **C03 dual-purpose translation requiring two distinct versions**: Output two cleanly separated versions without cross-contamination
