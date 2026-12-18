---
name: formula-math-reasoning
description: Parse scientific equations, inventory symbols, audit dimensional homogeneity, and run safe AST numerical/singularity checks for challenge-7c37626c.
---

# 公式解析与数学推理 (`formula-math-reasoning`)

## When to Use
Use this skill for **parsing, explaining, and checking equations in papers** (`challenge-7c37626c`).

## 3-Phase CLI Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/parse_verify_math.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`

## Output Contract Mapping
- `equations`: Per-equation symbol list, dimensional audit, and AST numerical residual check.
- `symbol_table`: Deduplicated symbol inventory.
- `uncertainties`: Explicit list of undefined symbols, dimensional mismatches, and domain/singularity errors.

## Guardrails
- Never invent definitions for undefined symbols.
- Catch division-by-zero and domain errors (`log <= 0`, `sqrt < 0`) cleanly.
## Execution & Verification Rules
- Always run `scripts/intake.py` first to inspect `/input/case.json` and all tabular/JSON/SQLite inputs.
- Preserve `case_id` and every required `output_contract` field in `/app/output/result.json`.
- Never fabricate missing experimental values, citations, or statistical significance.
- Run `scripts/verify_and_package.py` after execution to confirm schema, non-empty artifacts, and zero secrets.

## Edge-Case Handling
- **Missing or empty inputs**: Report explicit `limitations` or `missing_specs` without crashing.
- **Out-of-range / unrecognized units**: Route to quarantine / `needs_human_review.csv` instead of silent coercion.
- **Non-normal / unequal variance**: Automatically fall back to non-parametric tests (Spearman, Mann-Whitney U, Kruskal-Wallis).
