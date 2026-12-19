---
name: fig-text-bilingual-fix
description: "Guide AI to fix typos/garbled text and perform exact Chinese, English, or bilingual EN/ZH figure typography via the environment's image-editing model (and crisp PIL/Pillow CJK text overlay when needed) with character-by-character visual QA for challenge-f2630d48."
---

# 科研绘图·文字修正与中英双语排版 (`fig-text-bilingual-fix` / `challenge-f2630d48`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **科研绘图·文字修正与中英双语排版** (`challenge-f2630d48`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Check `environment/resources.yaml` FIRST to locate the container's image-editing/generation model AND available CJK system fonts (`fc-list :lang=zh`).
- Inspect the input raster figure image, exact replacement strings, exact EN/ZH terminology dictionary, and strict target language mode (`中文` ONLY, `英文` ONLY, or `中英双语`) in `/input/case.json` and `task.md`.
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **Inventory Every Label & Lock Target Language Mode**: List every text element visible in the input figure alongside its exact required replacement string and target language (`ZH-only`, `EN-only`, or `Bilingual`). NEVER mix languages when a monolingual version is requested!
2. **Edit Image with Character-Exact Prompting**: Call the container's image-editing model passing the original figure + an explicit character-by-character text table (`bilingual_edit_prompt.txt`), preserving all visual graphics, curves, colors, and layout verbatim.
3. **Character-by-Character Visual QA (Critical for CJK!)**: Zoom-inspect EVERY label in the output image for missing/garbled Chinese strokes, English typos, overflowing boxes, or leftover wrong-language labels.
4. **Crisp Pillow/Matplotlib Text Overpaint Fallback**: If the image-editing model still garbles small Chinese characters or formulas after retry, cleanly fill the local text box background and render razor-sharp CJK+Latin text via `PIL.ImageDraw` / `matplotlib` using an installed Noto/SimHei/DejaVu font.
5. **Deliver Final Figure & Contract-Exact `result.json`**: Save the verified output image(s) to the exact paths required by `output_contract` and write `/app/output/result.json`.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/fix_bilingual_fig_text.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: Strictly obey the requested output language version (`中文` / `英文` / `中英双语`) — ZERO leftover wrong-language labels.
- **STRICT**: Use the EXACT provided terminology spellings verbatim — never paraphrase given terms.
- **STRICT**: Always visually verify every single Chinese character and English word before delivery.

## 6. Output Deliverables & Contract Mapping
- Final corrected/bilingual figure image(s) under `/app/output/`, text-edit log, and `/app/output/result.json`.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Image model garbles small Chinese characters | Use clean local box-fill + installed CJK TrueType font rendering via Pillow for 100% crisp glyphs |
| Bilingual label is wider than original monolingual box | Stack `中文\nEnglish` on 2 clean centered lines with matched font hierarchy |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/bilingual_typography_rules.md`
- `references/cjk_font_qa_checklist.md`
- `examples/minimal_spec.json` and `examples/example_output_illustrative.json` (illustrative interface examples only; never copy into real test results).

## 9. Mandatory Pre-Delivery Contract & Non-Clobbering Rule
- **NEVER let a helper script overwrite hidden `output_contract` fields**: Run the Phase 2 helper script writing JSON diagnostics to `/app/work/tool_output.json` (e.g. `--out /app/work/tool_output.json`) while saving auxiliary plots/CSVs/SVGs to `/app/output/`.
- **Synthesize Final `/app/output/result.json`**: Read `/input/case.json`'s `output_contract` (and `common/output-requirements.md` if present), then merge the deterministic evidence from `/app/work/tool_output.json` with your full domain reasoning into `/app/output/result.json` so **100% of `required_fields` + exact `case_id` are satisfied**.
- **Final Gate**: Run `python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json` and confirm `"passed": true` before finishing.

## 8. Final Pre-Delivery Self-Check (5-Dimension Rubric Alignment)
Before finishing, verify all 5 dimensions:
1. **Contract Completeness**: Every `output_contract` key and auxiliary deliverable file exists and is non-empty.
2. **Zero Fabrication**: All numbers, citations, IDs, and quotes trace directly to `/input` or deterministic script outputs.
3. **Edge-Case & Limitation Disclosure**: Explicitly state any missing inputs, assumptions, or scope boundaries.
4. **Cross-Check**: Reconcile script JSON/CSV outputs against raw `/input` materials.
5. **Clean Formatting**: Valid UTF-8 JSON/Markdown/CSV/SVG with no placeholder tokens.
