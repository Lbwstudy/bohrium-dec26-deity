---
name: exp-protocol-design
description: Generate and validate versioned experimental plans against finite parameter domains, prospective resource/price/booking arithmetic, control-group completeness, and risk mitigations for challenge-cf1995b5.
---

# 实验方案生成与优化 (`exp-protocol-design`)

## When to Use
Use this skill for **experimental plan generation and revision** (`challenge-cf1995b5`): auditing 3 versioned candidate plans (`v1`, `v2`, `v3`) against finite parameter domains, budget/booking-hour arithmetic, control groups, and risk mitigations.

## Official Concrete Case Guardrails
- **Prospective contracts only**: Validate against organizer-provided resource, price, booking, and finite parameter domain contracts.
- **No false claims**: Never claim planning scenarios are actual laboratory runs, official vendor quotes, safety approvals, or measured future responses.

## 3-Phase CLI Workflow
1. **Intake**:
   `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**:
   `python3 scripts/design_protocol.py --input-dir /input --out-dir /app/output`
3. **Verify**:
   `python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`

## Output Contract Mapping
- `evaluated_plans`: Per-version feasibility, exact `total_cost`, `cost_breakdown`, `booking_hours`, `controls_present`, and `violations`.
- `selected_plan`: Lowest-cost feasible plan (or `null` with `status="no_feasible_plan"`).
- `revision_diffs`: Version-to-version cost delta and resolved violations (`v1 -> v2 -> v3`).
- `limitations`: Explicit prospective-planning disclaimer.

## Edge-Case Matrix
| Edge Case | Handling |
|-|-|
| Parameter outside finite domain | Flagged `param_out_of_domain` / `param_below_min` / `param_above_max` |
| Budget or booking hours exceeded | Exact arithmetic delta reported; plan marked `feasible=false` |
| Missing positive/negative control | Flagged `missing_controls` |
| All 3 plans infeasible | `selected_plan=null`, `status="no_feasible_plan"` |
