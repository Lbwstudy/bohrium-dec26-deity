---
name: d08-exp-param-optim
description: Bounded experimental parameter optimization over finite domains with coupled-constraint checks, cost-time-response Pareto frontier ranking, stopping criteria, and minimum-relaxation conflict repair.
---

# 实验参数的约束优化 (`challenge-ec02b694`)

## Runtime Contract & Hard Guardrails
1. **Inspect First**: Always read `/input/case.json`, `/input/task.md`, and `environment/resources.yaml` before acting; never assume specs from labels.
2. **Paths & Deliverables**: Scripts live under `/skills/weekly-skill/scripts/` and rules under `/skills/weekly-skill/references/`. Work in `/app/work/`; write final deliverables, `/app/output/pareto_tradeoff.json`, and `/app/output/result.json` (containing `case_id` and ALL `output_contract` fields).
3. **Budget Discipline**: 64 model requests / 900s max — save an honest partial `/app/output/result.json` checkpoint before request 40 and refine iteratively.
4. **Concrete Revision Guardrail**: Evaluate prospective resource/price/booking contracts over finite parameter domains across 3 versioned candidate plans with **exact arithmetic**. NEVER claim actual lab availability, vendor quotes, safety approvals, or measured future responses.

## 3-Phase Execution Playbook
### Phase 1: Intake
```bash
python3 /skills/weekly-skill/scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
```
Extract `case_id`, all `output_contract` required fields, `parameter_bounds`, `coupled_constraints`, `budget_limit`, `max_hours`, and all `candidate_plans`.

### Phase 2: Bounded Constraint Solving & Pareto Tradeoff
```bash
python3 /skills/weekly-skill/scripts/optimize_params.py --input-dir /input --out-dir /app/output
```
The solver executes all 5 breakthrough capabilities:
1. **Feasible-Domain & Coupled-Constraint Check**: Validates every parameter against `min`, `max`, `step`, `allowed_values`, and `coupled_constraints` (e.g. `temp_c <= material_max_temp_c`).
2. **Independent Cost & Time Arithmetic**: Recomputes `sum(cost_items)` and `estimated_hours` against `budget_limit` and `max_hours`, flagging any discrepancy.
3. **Pareto Frontier & Cost-per-Response**: Ranks feasible candidates by non-dominated `(cost min, estimated_hours min, expected_response max)` and computes `cost_per_response`.
4. **Search Strategy & Stopping Criteria**: Selects `grid`, `sequential`, `bayesian`, or `two_stage_screening` based on domain cardinality and budget, with explicit stopping rules.
5. **Minimum-Relaxation Conflict Repair**: When NO candidate is feasible (`status: "no_feasible_solution"`), computes exact minimal delta relaxations needed to restore feasibility.

**Important**: After running `optimize_params.py`, inspect `/app/output/result.json` against `/input/case.json`'s `output_contract` and enrich any case-specific proxy-model uncertainty, hypothesis/control, or confirmation fields directly from `/input/`.

### Phase 3: Verification & Packaging
```bash
python3 /skills/weekly-skill/scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
```

## Exception & Degradation Matrix
- **No feasible solution / conflicting constraints**: Return `status: "no_feasible_solution"`, list every violated bound/coupled constraint, and output `minimum_relaxations`.
- **Missing equipment bounds or proxy uncertainty**: Disclose in `confirmation_items` and `uncertainty`; never invent vendor quotes or measured responses.
