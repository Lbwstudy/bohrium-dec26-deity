---
name: d01-multi-db-search
description: 多数据库联合检索 (challenge-5c918ff0) — Harbor Skill with 3-phase intake, deterministic domain execution, and output_contract verification.
---

# 多数据库联合检索 (`challenge-5c918ff0`)

## Runtime Contract & Hard Guardrails
1. **Inspect First**: Always read `/input/case.json`, `/input/task.md`, and `environment/resources.yaml` before acting; never assume file contents from labels.
2. **Paths & Deliverables**: Scripts live under `/skills/weekly-skill/scripts/` and domain rules under `/skills/weekly-skill/references/rules.md`. Work in `/app/work/`; write final deliverables and `/app/output/result.json` (containing `case_id` and ALL `output_contract` fields).
3. **Budget Discipline**: 64 model requests / 900s max — save an honest partial `/app/output/result.json` checkpoint before request 40 and refine iteratively.
4. **Concrete Case Grounding**: Operate strictly on the provided finite local snapshots (Crossref, EuropePMC, PubMed, OpenAlex, publisher responses). NEVER claim live remote coverage, global recall, or fabricated records.

## 3-Phase Execution Playbook
### Phase 1: Intake
```bash
python3 /skills/weekly-skill/scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
```
Inspect `/app/work/intake_manifest.json` to confirm `case_id`, all `output_contract` required fields, and every input file's encoding/schema.

### Phase 2: Domain Execution & Contract Completion
```bash
python3 /skills/weekly-skill/scripts/federated_merge.py --input-dir /input --out /app/output/result.json
```
1. Map source-specific schemas (`doi`, `pmid`, `pmcid`, `title`, `authors`, `journal`, `year`, `doc_type`) preserving `null` vs `unknown`.
2. Run two-stage deduplication: exact normalized ID (`doi`/`pmid`/`pmcid`) then fuzzy `(title, year, first_author)`.
3. Resolve field conflicts deterministically (`crossref > pubmed > europepmc > openalex > publisher`) and record `field_provenance` (`source -> query -> raw_id -> field_source`).
4. Flag single-source-only records, systematic missing fields, and unavailable/rate-limited sources in `degraded_sources`.
**Important**: After running `federated_merge.py`, inspect `/app/output/result.json` against `/input/case.json`'s `output_contract` and enrich any case-specific narrative/evidence fields directly from `/input/` without fabricating data.

### Phase 3: Verification & Packaging
```bash
python3 /skills/weekly-skill/scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
```

## Exception & Degradation Matrix
- Source timeout/rate-limit/unavailable: log in `degraded_sources`, continue merging available sources.
- Identifier conflict (same title, different DOI): set `needs_arbitration: true`.
- Retracted/withdrawn paper: preserve `retracted: true` flag.
