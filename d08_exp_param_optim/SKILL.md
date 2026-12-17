---
name: d08-exp-param-optim
description: Bounded experimental parameter optimization over finite domains with constraint-conflict detection and cost-response tradeoffs.
---

# 实验参数的约束优化 (`challenge-ec02b694`)

## Runtime Contract & Hard Guardrails
1. **Inspect First**: Always read `/input/case.json`, `/input/task.md`, and `environment/resources.yaml` before acting.
2. **Paths & Deliverables**: Scripts live under `/skills/weekly-skill/scripts/` and domain rules under `/skills/weekly-skill/references/rules.md`. Work in `/app/work/`; write final deliverables and `/app/output/result.json` (containing `case_id` and ALL `output_contract` fields).
3. **Budget Discipline**: 64 requests / 900s max — save an honest partial `/app/output/result.json` checkpoint before request 40.
4. **Concrete Grounding**: Evaluate prospective resource/price/booking contracts over finite parameter domains with real arithmetic; do not claim measured future lab responses.

## 3-Phase Execution Playbook
### Phase 1: Intake
```bash
python3 /skills/weekly-skill/scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
```

### Phase 2: Domain Execution & Contract Completion
```bash
python3 /skills/weekly-skill/scripts/optimize_params.py --input-dir /input --out /app/output/result.json
```
1. Check every candidate plan's parameters against equipment/material min-max bounds and budget.
2. Flag exact constraint violations.
3. Rank feasible candidates by cost-response tradeoff.

### Phase 3: Verification & Packaging
```bash
python3 /skills/weekly-skill/scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
```

## Exception & Degradation Matrix
- All candidates violate bounds: return `status: no_feasible_solution` and list every violation.
