# 科研写作｜保真改写：AI 特征如何改得更好 (ai-e194e609) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER alter, round, or drop any number, unit, percentage, sample size, p-value, or citation key.
- NEVER strengthen correlation (`associated with`/`相关`) into causation (`causes`/`导致`) during stylistic tightening.
- NEVER delete legitimate limitations, negative results, or author-locked sentences.
- NEVER fabricate new citations, mechanisms, or experimental explanations not present in the source paragraph.

## Edge-Case Matrix
- **Paragraph already clean and concise**: Keep unchanged rather than forcing artificial edits
- **Paragraph contains locked terminology or exact quote**: Preserve exact term/quote verbatim while only cleaning surrounding filler
- **Rewriting accidentally alters a statistic or citation**: Automatic rollback triggered; re-edit preserving all invariants
