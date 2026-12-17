# 实验方案资源与风险可行性审查 Skill (`challenge-2e2c5820`) — Domain Rules & Reference Tables

## Core Grounding
Audit versioned candidate plans against explicit prospective resource/price/booking contracts. NEVER treat 'omitted in plan' as 'satisfied' — unstated constraints MUST be marked `MISSING_INFO`.

## Reference Matrix
| Verdict | Meaning |
|---|---|
| `PASS` | Explicitly present and within bounds |
| `FAIL` | Violates budget, time, or parameter bounds |
| `MISSING_INFO` | Omitted or unstated in plan |

## Pre-Submission Checklist
- [ ] `case_id` in `/app/output/result.json` matches `/input/case.json`.
- [ ] Every field in `output_contract` is present and non-placeholder.
- [ ] All referenced output artifacts exist and are non-empty.
- [ ] Uncertainty and missing/degraded sources are stated honestly.
