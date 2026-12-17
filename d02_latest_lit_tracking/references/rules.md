# 最新文献发现与追踪 (`challenge-1e85736f`) — Domain Rules & Reference Tables

## Core Grounding
Use strictly the provided incremental snapshots and time-window metadata. NEVER claim live global novelty or fabricate unverified publications.

## Reference Matrix
| Event Type | Action |
|---|---|
| New DOI + New Title | Emit in `new_items` |
| New Journal DOI + Matching Preprint Title | Emit in `updated_versions` |
| Same DOI in Prior Snapshot | Suppress in `suppressed_duplicates` |

## Pre-Submission Checklist
- [ ] `case_id` in `/app/output/result.json` matches `/input/case.json`.
- [ ] Every field in `output_contract` is present and non-placeholder.
- [ ] All referenced output artifacts exist and are non-empty.
- [ ] Uncertainty and missing/degraded sources are stated honestly.
