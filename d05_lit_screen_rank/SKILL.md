---
name: d05-lit-screen-rank
description: All-record scientific literature screening (included/borderline/excluded), synthetic duplicate & conflicting-opinion adjudication, multi-factor ranking, and deterministic tie-breaking.
---

# 文献筛选与智能排序 (`challenge-2dd1f64c`)

## Runtime Contract & Hard Guardrails
1. **Inspect First**: Always read `/input/case.json`, `/input/task.md`, and `environment/resources.yaml` before acting.
2. **Paths & Deliverables**: Scripts live under `/skills/weekly-skill/scripts/` and rules under `/skills/weekly-skill/references/`. Work in `/app/work/`; write `/app/output/screening_audit.json` and `/app/output/result.json` (containing `case_id` and ALL `output_contract` fields).
3. **Budget Discipline**: 64 requests / 900s max — save an honest partial `/app/output/result.json` checkpoint before request 40.
4. **Concrete Revision Guardrail**: Screen ALL records in the finite 9-paper snapshot; deduplicate synthetic duplicate exports; adjudicate conflicting reviewer opinions (`search09` fixtures) explicitly; NEVER claim live database recall or fabricated human review.

## 3-Phase Execution Playbook
### Phase 1: Intake
```bash
python3 /skills/weekly-skill/scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
```

### Phase 2: All-Record Screening, Conflict Adjudication & Ranking
```bash
python3 /skills/weekly-skill/scripts/screen_rank.py --input-dir /input --out-dir /app/output
```
Executes all 5 breakthrough capabilities:
1. **Duplicate & Preprint Cleanup**: Deduplicates synthetic duplicate exports and preprint-vs-published variants while logging `duplicates_removed`.
2. **3-Tier All-Record Classification**: Classifies EVERY unique record into `included` (核心证据), `borderline` (待定复核), or `excluded` (排除) with matched/failed criteria and confidence.
3. **Conflicting-Opinion Adjudication**: Detects reviewer disagreements (`opinions` / `reviewer_labels`) and logs exact adjudication in `conflict_adjudication_log`.
4. **Deterministic Ranking & Tie-Break**: Computes `0.5*relevance + 0.3*rigor + 0.2*directness` and breaks ties strictly by `(total_score desc, relevance desc, rigor desc, year desc, id asc)` with explicit `tie_break_notes`.

### Phase 3: Verification & Packaging
```bash
python3 /skills/weekly-skill/scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
```

## Exception & Degradation Matrix
- **Empty candidate set**: Return `included: []`, `status: "completed"`.
- **Missing abstract or conflicting opinions**: Route to `borderline` with `human_review_required: true`.
