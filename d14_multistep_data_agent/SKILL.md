---
name: multistep-data-agent
description: Execute a 4-stage leakage-free scientific data analysis DAG (ingest/SHA-256, EDA, 5-fold CV Ridge modeling, diagnostic plot) over CSV/SQLite for agent-6aefb2fd.
---

# 科研多步骤数据分析智能体 (`multistep-data-agent`)

## When to Use
Use this skill for **multistep scientific data analysis** (`agent-6aefb2fd`) requiring reproducible 4-stage DAG execution without data leakage.

## 3-Phase CLI Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/multistep_pipeline.py --input-dir /input --out-dir /app/output`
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
