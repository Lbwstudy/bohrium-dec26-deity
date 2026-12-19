# 专利与技术文献检索 (challenge-ad3e9357) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER fabricate USPTO patent numbers, claims, or legal FTO clearance opinions.
- Always verify exact `priority_date < target_filing_date`.

## Edge-Case Matrix
- **Patent published after target filing date**: Flagged `is_prior_art=false`
- **Missing claim text in facsimile**: Notes partial text limitation honestly
