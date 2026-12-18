---
name: sci-data-cleaning
description: Clean published aggregate scientific tables with multi-encoding detection, unit normalization, zero-imputation missingness preservation, quarantine routing, and cell-level change logs for challenge-a0e888fa.
---

# 科研数据清洗与处理 (`sci-data-cleaning`)

## When to Use
Use this skill for **scientific data cleaning** (`challenge-a0e888fa`) on published aggregate table transcriptions with storage/encoding faults, mixed units, and QC rules.

## Official Concrete Case Guardrails
- **Zero imputation**: NEVER impute or fabricate missing/invalid source values; preserve them as empty (`""`) and log `R_MISSING_PRESERVE`.
- **No population inference**: Operate strictly on the provided aggregate table transcriptions.
- **No `quality-gold.md` assumption**: Do not expect a runtime `quality-gold.md` file.

## 3-Phase CLI Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/clean_sci_tables.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`

## Output Contract Mapping
- `cleaned_table.csv`: Normalized headers, deterministic unit conversions, empty preserved missingness.
- `quarantine_rows.csv`: Rows with out-of-range or unrecognized units for human review.
- `change_log.json`: Cell-level provenance (`file`, `row_id`, `column`, `old_value`, `new_value`, `rule_id`, `action`).
## Execution & Verification Rules
- Always run `scripts/intake.py` first to inspect `/input/case.json` and all tabular/JSON/SQLite inputs.
- Preserve `case_id` and every required `output_contract` field in `/app/output/result.json`.
- Never fabricate missing experimental values, citations, or statistical significance.
- Run `scripts/verify_and_package.py` after execution to confirm schema, non-empty artifacts, and zero secrets.

## Edge-Case Handling
- **Missing or empty inputs**: Report explicit `limitations` or `missing_specs` without crashing.
- **Out-of-range / unrecognized units**: Route to quarantine / `needs_human_review.csv` instead of silent coercion.
- **Non-normal / unequal variance**: Automatically fall back to non-parametric tests (Spearman, Mann-Whitney U, Kruskal-Wallis).
