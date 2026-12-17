# 文献筛选与智能排序 (`challenge-2dd1f64c`) — Domain Rules & Reference Tables

## Core Grounding
Screen ALL records in the finite 9-paper/candidate snapshot; deduplicate synthetic duplicate exports; log conflicting reviewer opinions; NEVER claim live database recall or fabricated human review.

## Reference Matrix
| Tie-Break Priority | Field | Direction |
|---|---|---|
| 1 | `total_score` | descending |
| 2 | `rigor_score` | descending |
| 3 | `year` | descending |
| 4 | `id` | ascending |

## Pre-Submission Checklist
- [ ] `case_id` in `/app/output/result.json` matches `/input/case.json`.
- [ ] Every field in `output_contract` is present and non-placeholder.
- [ ] All referenced output artifacts exist and are non-empty.
- [ ] Uncertainty and missing/degraded sources are stated honestly.
