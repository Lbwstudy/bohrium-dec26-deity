---
name: d02-latest-lit-tracking
description: 最新文献发现与追踪 (challenge-1e85736f) — Harbor Skill with 3-phase intake, deterministic domain execution, and output_contract verification.
---

# 最新文献发现与追踪 (`challenge-1e85736f`)

## Runtime Contract & Hard Guardrails
1. **Inspect First**: Always read `/input/case.json`, `/input/task.md`, and `environment/resources.yaml` before acting; never assume file contents from labels.
2. **Paths & Deliverables**: Scripts live under `/skills/weekly-skill/scripts/` and domain rules under `/skills/weekly-skill/references/rules.md`. Work in `/app/work/`; write final deliverables and `/app/output/result.json` (containing `case_id` and ALL `output_contract` fields).
3. **Budget Discipline**: 64 model requests / 900s max — save an honest partial `/app/output/result.json` checkpoint before request 40 and refine iteratively.
4. **Concrete Case Grounding**: Use strictly the provided incremental snapshots and time-window metadata. NEVER claim live global novelty or fabricate unverified publications.

## 3-Phase Execution Playbook
### Phase 1: Intake
```bash
python3 /skills/weekly-skill/scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
```
Inspect `/app/work/intake_manifest.json` to confirm `case_id`, all `output_contract` required fields, and every input file's encoding/schema.

### Phase 2: Domain Execution & Contract Completion
```bash
python3 /skills/weekly-skill/scripts/track_incremental.py --input-dir /input --out /app/output/result.json
```
1. Compare `prior_snapshot` vs `current_records` over `[window_start, window_end]` plus delayed-ingestion lookback.
2. Link arXiv/bioRxiv/medRxiv preprints to published journal DOIs (`updated_versions`) instead of emitting duplicate alerts.
3. Maintain idempotent dedup keys across repeated runs and separate `retracted_or_corrected` items.
**Important**: After running `track_incremental.py`, inspect `/app/output/result.json` against `/input/case.json`'s `output_contract` and enrich any case-specific narrative/evidence fields directly from `/input/` without fabricating data.

### Phase 3: Verification & Packaging
```bash
python3 /skills/weekly-skill/scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
```

## Exception & Degradation Matrix
- Empty window: return `status: completed_empty_window` with `new_items: []`.
- Missing publication date or timezone skew: flag in `uncertainty`.
- Duplicate in current window: log in `suppressed_duplicates`.
