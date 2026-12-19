# 系统性文献综述 (challenge-51977f9b) — Operational Rules & Audit Gate

## Mandatory Guardrails
- Source-bound to local multi-source corpus only; NO live remote search claims.

## Edge-Case Matrix
- **Duplicate records across two sources**: Deduplicated prior to screening so PRISMA counts remain exact

## PRISMA Arithmetic Invariant
- Enforce `identified - duplicates == screened == excluded_title_abs + full_text_assessed` with zero silent drops.
