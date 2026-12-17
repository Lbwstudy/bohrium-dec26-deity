---
name: d05-lit-screen-rank
description: 文献筛选与智能排序 (challenge-2dd1f64c) — Harbor Skill with 3-phase intake, deterministic domain execution, and output_contract verification.
---

# 文献筛选与智能排序 (`challenge-2dd1f64c`)

## Runtime Contract & Hard Guardrails
1. **Inspect First**: Always read `/input/case.json`, `/input/task.md`, and `environment/resources.yaml` before acting; never assume file contents from labels.
2. **Paths & Deliverables**: Scripts live under `/skills/weekly-skill/scripts/` and domain rules under `/skills/weekly-skill/references/rules.md`. Work in `/app/work/`; write final deliverables and `/app/output/result.json` (containing `case_id` and ALL `output_contract` fields).
3. **Budget Discipline**: 64 model requests / 900s max — save an honest partial `/app/output/result.json` checkpoint before request 40 and refine iteratively.
4. **Concrete Case Grounding**: Screen ALL records in the finite 9-paper/candidate snapshot; deduplicate synthetic duplicate exports; log conflicting reviewer opinions; NEVER claim live database recall or fabricated human review.

## 3-Phase Execution Playbook
### Phase 1: Intake
```bash
python3 /skills/weekly-skill/scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
```
Inspect `/app/work/intake_manifest.json` to confirm `case_id`, all `output_contract` required fields, and every input file's encoding/schema.

### Phase 2: Domain Execution & Contract Completion
```bash
python3 /skills/weekly-skill/scripts/screen_rank.py --input-dir /input --out /app/output/result.json
```
1. Deduplicate synthetic duplicate exports by normalized DOI/title.
2. Screen every remaining record into `included` or `excluded` with explicit inclusion/exclusion reasons.
3. Rank `included` deterministically: `total_score desc -> rigor_score desc -> year desc -> id asc`.
**Important**: After running `screen_rank.py`, inspect `/app/output/result.json` against `/input/case.json`'s `output_contract` and enrich any case-specific narrative/evidence fields directly from `/input/` without fabricating data.

### Phase 3: Verification & Packaging
```bash
python3 /skills/weekly-skill/scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
```

## Exception & Degradation Matrix
- Empty candidate list: return `included: []`, `status: completed`.
- Missing abstract/year: score conservatively and note in `uncertainty`.
