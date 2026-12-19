# 科研材料分类、命名与去重 (challenge-666fefb0) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER auto-delete near-duplicates with different SHA-256 hashes (they may be distinct revisions).
- NEVER lose original relative path provenance (`original -> proposed_name`).

## Edge-Case Matrix
- **Two different files normalize to the same canonical name**: Automatically disambiguated and logged in `naming_collisions_resolved`
- **Same stem with `v1`/`v2`/`final` suffix and different content**: Flagged as `near_duplicate_candidates`, NOT exact duplicate
