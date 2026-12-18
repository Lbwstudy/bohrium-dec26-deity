---
name: sci-data-viz
description: Generate 300-DPI PNG and SVG scientific figures with Okabe-Ito colorblind-safe palettes and automated PIL pixel-variance QA for challenge-9562cc8d.
---

# 科研数据可视化 (`sci-data-viz`)

## When to Use
Use this skill for **research data visualization** (`challenge-9562cc8d`) over CSV/TSV and SQLite `.db` datasets.

## 3-Phase CLI Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/build_sci_viz.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
## Execution & Verification Rules
- Always run `scripts/intake.py` first to inspect `/input/case.json` and all tabular/JSON/SQLite inputs.
- Preserve `case_id` and every required `output_contract` field in `/app/output/result.json`.
- Never fabricate missing experimental values, citations, or statistical significance.
- Run `scripts/verify_and_package.py` after execution to confirm schema, non-empty artifacts, and zero secrets.

## Edge-Case Handling
- **Missing or empty inputs**: Report explicit `limitations` or `missing_specs` without crashing.
- **Out-of-range / unrecognized units**: Route to quarantine / `needs_human_review.csv` instead of silent coercion.
- **Non-normal / unequal variance**: Automatically fall back to non-parametric tests (Spearman, Mann-Whitney U, Kruskal-Wallis).

## References & Examples
- See `references/` for domain rules and checklists.
- See `examples/minimal_spec.json` and `examples/example_output_illustrative.json`.
- Ensure all outputs are UTF-8 encoded and traceable.
- Do not skip intake or verification phases.
- Report any partial results or missing inputs honestly.
