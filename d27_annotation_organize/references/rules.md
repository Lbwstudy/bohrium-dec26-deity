# 文献批注整理与溯源检索 (challenge-c050aaed) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER fabricate `doc_id` or page numbers for orphan annotations.
- NEVER modify verbatim highlight quotes during tag normalization.

## Edge-Case Matrix
- **Orphan highlight without `doc_id`**: Retained in index and explicitly listed in `orphan_annotations`
- **Duplicate highlights across exports**: Merged cleanly with provenance logged in `duplicates`
- **Query with zero matching annotations**: Returns empty list `[]` honestly without fabricating hits
