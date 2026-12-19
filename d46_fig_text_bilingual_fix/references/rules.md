# 科研绘图·文字修正与中英双语排版 (challenge-f2630d48) — Operational Rules & Audit Gate

## Mandatory Guardrails
- Strictly obey the requested output language version (`中文` / `英文` / `中英双语`) — ZERO leftover wrong-language labels.
- Use the EXACT provided terminology spellings verbatim — never paraphrase given terms.
- Always visually verify every single Chinese character and English word before delivery.

## Edge-Case Matrix
- **Image model garbles small Chinese characters**: Use clean local box-fill + installed CJK TrueType font rendering via Pillow for 100% crisp glyphs
- **Bilingual label is wider than original monolingual box**: Stack `中文\nEnglish` on 2 clean centered lines with matched font hierarchy
