---
name: curve-digitize-redraw
description: Recover multi-series curve data from PNG/JPG (linear/log/fraction) and redraw editable vector SVG (`<text>`).
---

# 曲线图片的数据恢复与可编辑重绘 (`curve-digitize-redraw`)

## When to Use
Use this skill for **曲线图片的数据恢复与可编辑重绘** (`challenge-c429b75d`).

## Official Concrete Case Guardrails
- Operate strictly on provided local `/input` files and `case.json` records.
- Never fabricate citations, external database coverage, or unsupported conclusions.
- Preserve `case_id`, `status`, and all `output_contract` fields in `/app/output/result.json`.

## 3-Phase CLI Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/digitize.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`

## Output Contract
- `digitized_data.csv`, `figure.svg` (editable `<text>`), `figure_preview.png`

## Edge-Case Handling
- **Empty or missing inputs**: Report explicit `limitations` without crashing.
- **Conflicting or incomplete metadata**: Surface conflicts/gaps explicitly instead of silent guessing.
- **Output validation**: Always run `verify_and_package.py` before finishing.

## References
- See `references/` for domain rubrics and checklists.
- See `examples/minimal_spec.json` and `examples/example_output_illustrative.json`.
