# 科研资料库入库与版本归档 (challenge-2bfd9194) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER delete or mutate files inside `/input/`.
- Always preserve original relative paths and SHA-256 hashes.

## Edge-Case Matrix
- **Byte-identical files with different names**: Grouped in `exact_duplicates` while preserving both paths in manifest
