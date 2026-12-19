# 科研写作｜专业领域中英术语库建设 (challenge-4ca18f1d) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER double-count `source-cards/` and `sources.json` as separate sources.
- Use exact status taxonomy (`missing`, `unread`, `access_failed`, `concept_mismatch`) — never fabricate citations when offline.
- In C03, NEVER silently delete entries; preserve stable IDs and log every merge/update in `changes.json`.

## Edge-Case Matrix
- **Same English term mapped to 2 conflicting Chinese translations**: Flagged in `conflicts` and queued for domain adjudication
- **Source URL unreachable offline**: Marked `access_failed` without fabricating bibliographic evidence
