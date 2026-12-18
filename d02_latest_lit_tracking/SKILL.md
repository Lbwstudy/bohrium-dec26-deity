---
name: latest-lit-tracking
description: Incremental literature discovery, snapshot diffing, DOI/arXiv/title deduplication, preprint-to-published version-chain tracking, and retraction/erratum alerting for challenge-1e85736f.
---

# 最新文献发现与追踪 (`latest-lit-tracking`)

## When to Use
Use this skill for **incremental literature tracking** (`challenge-1e85736f`): comparing a current snapshot against a previous watermark snapshot within an explicit UTC time window, suppressing duplicates, tracking preprint-to-published transitions, backfilling delayed-indexed papers, and flagging retractions/errata.

## Official Concrete Case Guardrails
- **Source-bound**: Operate strictly on organizer-local incremental import states and provided Crossref/EuropePMC/publisher snapshots.
- **No live remote crawling**: Do not claim live web/API coverage or global novelty/latest-publication completeness.
- **No fabrication**: Never invent DOIs, authors, full-text claims, or citation counts not present in the input snapshots.

## 3-Phase CLI Workflow
1. **Intake**:
   `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**:
   `python3 scripts/track_incremental.py --input-dir /input --out-dir /app/output`
3. **Verify**:
   `python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`

## Output Contract Mapping
`result.json` always preserves `case_id`, `status`, and all `output_contract` fields, plus:
- `new_items`: Newly discovered records absent from `previous_snapshot` with `dedup_key` and `delayed_backfill` flag.
- `updated_items`: Existing records with `version_stage` or `version` transitions (e.g. `preprint` -> `published`).
- `suppressed_duplicates`: Intra-snapshot and cross-snapshot duplicates suppressed deterministically.
- `retractions_or_corrections`: Records marked `retracted`, `erratum`, or `corrigendum`.
- `window_audit`: Deterministic `idempotent_replay_hash` and snapshot counts.
- `limitations`: Explicit source-bound scope statement.

## Edge-Case Matrix
| Edge Case | Handling |
|-|-|
| Preprint + Published in same/adjacent window | Canonical `doi` / `arxiv_id` / normalized `title+year` key links or promotes stage |
| Delayed indexing (`published_date < window.start <= indexed_date`) | Captured in `new_items` and `delayed_backfill` without duplicate alerts |
| Empty window / identical snapshots | `new_items=[]`, `idempotent_replay_hash` unchanged |
| Retraction / Erratum | Surfaced in `retractions_or_corrections` even if previously seen |
