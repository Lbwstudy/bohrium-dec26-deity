---
name: d04-exp-feasibility-eval
description: 实验方案资源与风险可行性审查 Skill (challenge-2e2c5820) — Harbor Skill with 3-phase intake, deterministic domain execution, and output_contract verification.
---

# 实验方案资源与风险可行性审查 Skill (`challenge-2e2c5820`)

## Runtime Contract & Hard Guardrails
1. **Inspect First**: Always read `/input/case.json`, `/input/task.md`, and `environment/resources.yaml` before acting; never assume file contents from labels.
2. **Paths & Deliverables**: Scripts live under `/skills/weekly-skill/scripts/` and domain rules under `/skills/weekly-skill/references/rules.md`. Work in `/app/work/`; write final deliverables and `/app/output/result.json` (containing `case_id` and ALL `output_contract` fields).
3. **Budget Discipline**: 64 model requests / 900s max — save an honest partial `/app/output/result.json` checkpoint before request 40 and refine iteratively.
4. **Concrete Case Grounding**: Audit versioned candidate plans against explicit prospective resource/price/booking contracts. NEVER treat 'omitted in plan' as 'satisfied' — unstated constraints MUST be marked `MISSING_INFO`.

## 3-Phase Execution Playbook
### Phase 1: Intake
```bash
python3 /skills/weekly-skill/scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
```
Inspect `/app/work/intake_manifest.json` to confirm `case_id`, all `output_contract` required fields, and every input file's encoding/schema.

### Phase 2: Domain Execution & Contract Completion
```bash
python3 /skills/weekly-skill/scripts/review_feasibility.py --input-dir /input --out /app/output/result.json
```
1. Audit all 7 constraints per plan: `hypotheses_variables`, `controls`, `equipment_materials`, `time_cost_arithmetic`, `parameter_ranges`, `risks_exceptions`, `ethics_safety`.
2. Independently recompute cost, time, sample size, and booking arithmetic.
3. Classify each constraint strictly as `PASS`, `FAIL`, `MISSING_INFO`, or `CONFLICT`.
**Important**: After running `review_feasibility.py`, inspect `/app/output/result.json` against `/input/case.json`'s `output_contract` and enrich any case-specific narrative/evidence fields directly from `/input/` without fabricating data.

### Phase 3: Verification & Packaging
```bash
python3 /skills/weekly-skill/scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
```

## Exception & Degradation Matrix
- Plan omits ethics/safety or equipment specs: mark `MISSING_INFO`.
- Cost or hours exceed limit: mark `FAIL` with exact arithmetic delta.
