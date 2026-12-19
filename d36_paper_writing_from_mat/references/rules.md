# 基于研究材料撰写科研论文 (challenge-308a6fdc) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER fabricate experimental metrics, p-values, sample sizes, or bibliographic citations not present in `/input/`.
- NEVER resolve conflicting numbers between a table and a note silently — surface the conflict explicitly.
- Preserve exact technical terminology and units from the input materials.

## Edge-Case Matrix
- **Missing figure caption or full-text citation**: Insert `[MISSING_MATERIAL]` placeholder and list in `missing_sections`
- **Conflict between table metric and prose note**: Report exact values from both sources and flag for author adjudication
- **Partial materials (e.g. only Methods & Results)**: Draft available sections completely; set `status='partial_missing_materials'`
