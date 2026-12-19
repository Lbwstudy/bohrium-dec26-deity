---
name: curve-digitize-redraw
description: "Digitize 2D line/bar scientific plot images (PNG/JPG) using meta.json axis/series calibration (linear, log, or plot-box fraction Y-axis) into exact data.csv (series,x,y) and truly editable vector figure.svg (<text> + vector primitives, zero embedded raster) via digitize.py <image> <meta.json> <out_dir> for challenge-c429b75d."
---

# 科研绘图·曲线图片的数据恢复与可编辑重绘 (`curve-digitize-redraw` / `challenge-c429b75d`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **科研绘图·曲线图片的数据恢复与可编辑重绘** (`challenge-c429b75d`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Locate the input raster chart (`.png` or `.jpg`), companion `meta.json` (axis ticks, scale `linear`/`log`/`fraction`, axis labels, series names/colors/chart type), and `/input/case.json` (`output_contract`).
- Inspect the exact visual plot area and tick positions in the image before finalizing calibration.
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **Run Official Positional CLI First**: Execute `python3 digitize.py <image_path> <meta_json_path> /app/output` (also available at `scripts/digitize.py`).
2. **Verify Axis Box Calibration**: Check `plot_box_px` against the actual axis borders of the input image. If the plot has unusual margins or inner legends, measure the exact pixel `(x0, y0, x1, y1)` of the X/Y spines and pass them via `plot_box` in a working copy of `meta.json` and re-run `digitize.py`.
3. **Inspect Recovered `data.csv` (`series,x,y`)**: Confirm every declared series in `meta.json` is cleanly separated (no swapped colors, no gridline/legend noise, accurate bar tops for `bar` charts, exact log/fraction transform).
4. **Inspect Editable `figure.svg` & `figure_preview.png`**: Verify `<text` elements exist in `figure.svg` (`svg.fonttype='none'`), ZERO `data:image/` raster bitmaps are embedded, and visually compare `figure_preview.png` against the input image.
5. **Assemble Contract-Exact `/app/output/result.json`**: Preserve `case_id` and every `output_contract` field pointing to `/app/output/data.csv` and `/app/output/figure.svg`.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/digitize.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: Output CSV MUST be named **`/app/output/data.csv`** with fixed header **`series,x,y`**.
- **STRICT**: Output SVG MUST be named **`/app/output/figure.svg`** with real editable `<text>` elements and real vector `<path>`/`<rect>` primitives — NEVER embed the source PNG/JPG inside the SVG!
- **STRICT**: Support linear X-axis and `linear` / `log` / `fraction` (height ratio) Y-axis accurately.

## 6. Output Deliverables & Contract Mapping
- `/app/output/data.csv` (`series,x,y`), `/app/output/figure.svg` (truly editable vector SVG), `/app/output/figure_preview.png`, and `/app/output/result.json`.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Logarithmic Y-axis (`y_scale='log'`) | Uses exact `10^(log10(y_min) + frac*(log10(y_max)-log10(y_min)))` mapping |
| Vertical bar chart (`chart_type='bar'`) | Detects contiguous bar columns and extracts top-edge Y heights + `<rect>` SVG bars |
| Black/dark curve series | Segments low-luminance pixels separately from colored series |
| Unusual plot margins or inner legend | Refine exact `plot_box` pixel coordinates visually and re-run `digitize.py` |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/digitize_calibration_guide.md`
- `references/svg_editability_check.md`
- `examples/minimal_spec.json` and `examples/example_output_illustrative.json` (illustrative interface examples only; never copy into real test results).

## 9. Mandatory Pre-Delivery Contract & Non-Clobbering Rule
- **NEVER let a helper script overwrite hidden `output_contract` fields**: Run the Phase 2 helper script writing JSON diagnostics to `/app/work/tool_output.json` (e.g. `--out /app/work/tool_output.json`) while saving auxiliary plots/CSVs/SVGs to `/app/output/`.
- **Synthesize Final `/app/output/result.json`**: Read `/input/case.json`'s `output_contract` (and `common/output-requirements.md` if present), then merge the deterministic evidence from `/app/work/tool_output.json` with your full domain reasoning into `/app/output/result.json` so **100% of `required_fields` + exact `case_id` are satisfied**.
- **Final Gate**: Run `python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json` and confirm `"passed": true` before finishing.

## 7. Visual QA & Calibration Override Loop
1. Run `python3 digitize.py <image> <meta.json> <out_dir>` first.
2. Inspect `debug_overlay.png` (green `plot_box` + magenta sampled points) and `figure_preview.png` against the input image.
3. If an inner legend or unusual margin shifts the auto-detected box, re-run with `--plot-box x0,y0,x1,y1` and `--exclude-box x0,y0,x1,y1`.
4. Confirm `/app/output/data.csv` (`series,x,y`), `/app/output/figure.svg` (`<text>` + vector primitives, zero embedded raster), and `/app/output/result.json`.
