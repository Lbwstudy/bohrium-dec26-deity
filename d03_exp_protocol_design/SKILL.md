---
name: d03-exp-protocol-design
description: 实验方案生成与优化 (challenge-cf1995b5) — Harbor Skill with 3-phase intake, deterministic domain execution, and output_contract verification.
---

# 实验方案生成与优化 (`challenge-cf1995b5`)

## Runtime Contract & Hard Guardrails
1. **Inspect First**: Always read `/input/case.json`, `/input/task.md`, and `environment/resources.yaml` before acting; never assume file contents from labels.
2. **Paths & Deliverables**: Scripts live under `/skills/weekly-skill/scripts/` and domain rules under `/skills/weekly-skill/references/rules.md`. Work in `/app/work/`; write final deliverables and `/app/output/result.json` (containing `case_id` and ALL `output_contract` fields).
3. **Budget Discipline**: 64 model requests / 900s max — save an honest partial `/app/output/result.json` checkpoint before request 40 and refine iteratively.
4. **Concrete Case Grounding**: Evaluate prospective resource/price/booking contracts over finite parameter domains with exact arithmetic across 3 versioned candidate plans. Do NOT claim actual lab availability, vendor quotes, safety approvals, or measured future responses.

## 3-Phase Execution Playbook
### Phase 1: Intake
```bash
python3 /skills/weekly-skill/scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
```
Inspect `/app/work/intake_manifest.json` to confirm `case_id`, all `output_contract` required fields, and every input file's encoding/schema.

### Phase 2: Domain Execution & Contract Completion
```bash
python3 /skills/weekly-skill/scripts/design_protocol.py --input-dir /input --out /app/output/result.json
```
1. Cover all 6 required elements: `hypotheses_variables`, `controls`, `equipment_reagents`, `time_cost`, `parameter_bounds`, `risks_contingencies`.
2. Verify exact arithmetic: `sum(cost_items) <= budget_limit` and `estimated_hours <= max_hours` for every candidate plan (`v1`/`v2`/`v3`).
3. Select the best feasible plan and list unconfirmed lab/vendor/safety items under `confirmation_items`.
**Important**: After running `design_protocol.py`, inspect `/app/output/result.json` against `/input/case.json`'s `output_contract` and enrich any case-specific narrative/evidence fields directly from `/input/` without fabricating data.

### Phase 3: Verification & Packaging
```bash
python3 /skills/weekly-skill/scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
```

## Exception & Degradation Matrix
- Missing budget or equipment specs: mark in `confirmation_items`, do not invent quotes.
- Schedule/budget conflict: mark `feasible: false` and propose alternative version.
