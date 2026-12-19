# CJK & Formula QA Checklist
- [ ] Zero garbled strokes
- [ ] Exact match to provided terminology table
- [ ] Zero box overflow or overlap with plot lines

## Verbatim Replacement & CJK Kerning Gate
- Construct a strict `original_span -> exact_target_text` diff table before image editing.
- Verify CJK strokes are crisp (no tofu/garbled glyphs), EN/ZH baseline alignment is level, and background texture is preserved.
