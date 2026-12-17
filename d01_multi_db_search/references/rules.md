# 多数据库联合检索 (`challenge-5c918ff0`) — Domain Rules & Reference Tables

## Core Grounding
Operate strictly on the provided finite local snapshots (Crossref, EuropePMC, PubMed, OpenAlex, publisher responses). NEVER claim live remote coverage, global recall, or fabricated records.

## Reference Matrix
| Priority | Source |
|---|---|
| 5 | crossref |
| 4 | pubmed |
| 3 | europepmc |
| 2 | openalex |
| 1 | publisher |

## Pre-Submission Checklist
- [ ] `case_id` in `/app/output/result.json` matches `/input/case.json`.
- [ ] Every field in `output_contract` is present and non-placeholder.
- [ ] All referenced output artifacts exist and are non-empty.
- [ ] Uncertainty and missing/degraded sources are stated honestly.
