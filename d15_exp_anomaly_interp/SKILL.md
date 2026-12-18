---
name: exp-anomaly-interp
description: Interpret experimental results and localize anomalies (MAD Z-score, saturation flatline, cross-trace drift) into the 5-section structured rubric for challenge-8354c69a.
---

# 实验结果解读与异常排查 (`exp-anomaly-interp`)

## When to Use
Use this skill for **interpreting experimental results and investigating anomalies** (`challenge-8354c69a`).

## Official Guardrails
- Never fabricate wet-lab measurements, unverified causes, or extra replicates.
- Retain source units, method, and threshold ambiguities explicitly.

## 3-Phase CLI Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/interpret_anomalies.py --input-dir /input --out-dir /app/output`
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
