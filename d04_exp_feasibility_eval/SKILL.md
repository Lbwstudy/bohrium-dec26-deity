---
name: d04-exp-feasibility-eval
description: Audit versioned experiment protocols across 7 feasibility constraints with 4-state resource readiness, stepwise time/cost arithmetic, ethics/safety routing, and strict PASS/FAIL/MISSING_INFO/CONFLICT separation.
---

# 实验方案资源与风险可行性审查 (`challenge-2e2c5820`)

## Runtime Contract & Hard Guardrails
1. **Inspect First**: Always read `/input/case.json`, `/input/task.md`, and `environment/resources.yaml` before acting.
2. **Paths & Deliverables**: Scripts live under `/skills/weekly-skill/scripts/` and rules under `/skills/weekly-skill/references/`. Work in `/app/work/`; write `/app/output/feasibility_matrix.json` and `/app/output/result.json` (containing `case_id` and ALL `output_contract` fields).
3. **Budget Discipline**: 64 requests / 900s max — save an honest partial `/app/output/result.json` checkpoint before request 40.
4. **Never Treat Omitted as Satisfied**: Unstated parameters, equipment specs, or ethics/safety approvals MUST be marked `MISSING_INFO`, never `PASS`.

## 3-Phase Execution Playbook
### Phase 1: Intake
```bash
python3 /skills/weekly-skill/scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
```

### Phase 2: 7-Constraint Feasibility Audit
```bash
python3 /skills/weekly-skill/scripts/review_feasibility.py --input-dir /input --out-dir /app/output
```
Executes all 5 breakthrough capabilities:
1. **7-Constraint Audit**: `hypotheses_variables`, `controls`, `equipment_materials`, `time_cost_arithmetic`, `parameter_ranges`, `risks_exceptions`, `ethics_safety`.
2. **4-State Resource Readiness**: Classifies every required equipment/reagent against `available_resources` into `available` (已具备), `outsourceable` (可外协), `needs_procurement` (需采购), or `unavailable` (不具备).
3. **Independent Time & Cost Arithmetic**: Recomputes `sum(cost_items)` vs `budget_limit` and `equipment_hours + operator_hours + wait_hours + turnaround_hours` vs `max_hours`, flagging `CONFLICT` if `claimed_total != computed_total`.
4. **Ethics & Safety Routing**: Detects `human`, `animal`, `biohazard`, `hazardous_chemical`, `personal_data` triggers and routes to required approval tiers (`MISSING_INFO` if unapproved).
5. **Actionable Matrix**: Separates blocking `FAIL` items, `MISSING_INFO` clarifications, and fallback paths in `feasibility_matrix.json`.

### Phase 3: Verification & Packaging
```bash
python3 /skills/weekly-skill/scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
```

## Exception & Degradation Matrix
- **Missing pages / unstated equipment / unstated ethics**: Mark `MISSING_INFO` with exact clarification question.
- **Self-contradictory cost/time totals**: Mark `CONFLICT` and report both claimed and recomputed numbers.
