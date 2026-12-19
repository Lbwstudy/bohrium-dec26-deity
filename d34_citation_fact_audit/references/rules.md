# 论文引用与事实核验 (challenge-cbe96f01) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER mark a claim `supported` if the cited reference text is missing from `/input/`.
- NEVER invent DOIs or external citations.

## Edge-Case Matrix
- **Citation key missing from bibliography**: Logged in `orphan_citations`
- **Reference abstract absent locally**: Marked `unverifiable_from_local_sources`
