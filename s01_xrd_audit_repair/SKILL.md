---
name: xrd-figure-audit-repair-skill
description: Audit and repair two-panel XRD SVG figures against ground-truth data.json (sample labels, 2theta/(hkl) peak annotations, PDF standard card numbers, and legend swatch colors) while preserving all experimental curve geometry byte-for-byte.
---

# XRD Figure Audit & Repair Skill (`xrd-figure-audit-repair-skill`)

Automatically audit a two-panel XRD figure package (`figure.svg`, `figure.png`, `data.json`, `tools/svg2png.py`) against `data.json`, fix only verified annotation/color errors without touching experimental curve data, and re-export `figure.png` + `issues.json` + `result.json`.

## Usage (Harbor Runtime: `/input/` → `/app/output/`)
1. Inspect `/input/case.json` and `/input/task.md` to locate the XRD package directory (usually `/input/` or a subdirectory containing `figure.svg` and `data.json`).
2. Run the audit & repair script outputting directly to `/app/output`:
```bash
python3 /skills/weekly-skill/scripts/fix_figure.py /input /app/output
```
*(Or pass the exact subdirectory under `/input/` if `figure.svg` and `data.json` are nested.)*
3. Verify `/app/output/figure.svg`, `/app/output/figure.png`, `/app/output/issues.json`, and `/app/output/result.json` all exist, and ensure `/app/output/result.json` includes `case_id` and every field required by `/input/case.json` `output_contract`.

## Workflow & Rules
1. **Inspect Inputs**: Read `<图稿包目录>/data.json` and `<图稿包目录>/figure.svg`.
2. **Lock Experimental Curve Geometry**: Compute SHA-256 of all XRD experimental curve `<path>`/`<polyline>` geometry before and after repair; never alter curve coordinates or compliant elements.
3. **Audit & Repair 4 Error Classes**:
   - **Sample Labels**: Match `data.json` sample names by ID/role; fix swapped or misspelled sample names.
   - **Peak Annotations**: Verify `2θ` and `(hkl)` labels against `data.json` peaks; fix wrong labels.
   - **PDF Standard Cards**: Verify `PDF#` card numbers and phase names against `data.json`.
   - **Legend Swatch Colors**: Match legend swatch `stroke`/`fill` to each sample's ground-truth curve color.
4. **Re-export & Package**: Invoke `tools/svg2png.py` (falling back to `rsvg-convert`/`cairosvg`/`pymupdf`) to write `<输出目录>/figure.png`, `<输出目录>/issues.json`, and `<输出目录>/result.json`.

## Boundaries
- Scoped strictly to two-panel XRD figure templates; does not perform unknown phase identification or alter experimental curve data.
