# 科研写作｜讨论起草中的冗余防御性表达预防 (challenge-b54a152b) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER strip legitimate scientific limitations, negative results, or statistical uncertainty bounds just to sound confident.
- NEVER use stacked defensive hedges (`might possibly tend to`, `在一定程度上或许可能`, `或多或少可能略微`).
- STRICTLY satisfy any target word/character count range declared in `C01`/`C02`/`C03`.

## Edge-Case Matrix
- **Null / negative experimental result**: Report directly (`no statistically significant difference was observed`) without apologetic filler
- **Strict C01-C03 length window**: Verify `within_word_range == true` before finalizing
- **Mixed Chinese/English materials**: Track both `word_count` and `zh_char_count` accurately
