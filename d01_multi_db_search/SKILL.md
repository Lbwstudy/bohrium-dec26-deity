---
name: d01-multi-db-search
description: Federated multi-database scientific literature search, Crossref/EuropePMC/PubMed/OpenAlex schema normalization, 2-stage explainable dedup with arbitration queue, priority merge, and field provenance.
---

# 多数据库联合检索 (`challenge-5c918ff0`)

## Runtime Contract & Hard Guardrails
1. **Inspect First**: Always read `/input/case.json`, `/input/task.md`, and `environment/resources.yaml` before acting.
2. **Paths & Deliverables**: Scripts live under `/skills/weekly-skill/scripts/` and rules under `/skills/weekly-skill/references/`. Work in `/app/work/`; write `/app/output/coverage_matrix.json` and `/app/output/result.json` (containing `case_id` and ALL `output_contract` fields).
3. **Budget Discipline**: 64 requests / 900s max — save an honest partial `/app/output/result.json` checkpoint before request 40.
4. **Source-Bound Honesty**: Operate strictly on the provided finite local snapshots (9 actual scientific documents with Crossref/EuropePMC/publisher responses). NEVER claim live remote coverage, global recall, or fabricated records.

## 3-Phase Execution Playbook
### Phase 1: Intake
```bash
python3 /skills/weekly-skill/scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
```

### Phase 2: Cross-Source Normalization, Dedup & Provenance Merge
```bash
python3 /skills/weekly-skill/scripts/federated_merge.py --input-dir /input --out-dir /app/output
```
Covers all 6 breakthrough directions:
1. **Nested Schema Normalization**: Maps Crossref (`DOI`, `container-title`, `issued.date-parts`), EuropePMC (`doi`, `pmid`, `pmcid`, `journalTitle`, `pubYear`), PubMed, OpenAlex, and CSV/JSON into a unified schema (`null` vs `unknown`).
2. **Two-Stage Explainable Dedup**: Exact normalized `doi`/`pmid`/`pmcid` match, then fuzzy `(title, year, first_author)` match (`SequenceMatcher >= 0.90`). Flags `needs_arbitration: true` when titles match but DOIs conflict!
3. **Deterministic Priority Merge**: `crossref > pubmed > europepmc > openalex > publisher`, recording `field_provenance` and `alternate_values` for conflicts.
4. **Coverage & Gap Matrix**: Computes single-source-only records, per-source field fill rates (`systematic_missing_fields`), and `degraded_sources` in `coverage_matrix.json`.

### Phase 3: Verification & Packaging
```bash
python3 /skills/weekly-skill/scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
```

## Exception & Degradation Matrix
- **Timeout / rate-limited / unavailable source**: Record in `degraded_sources` and continue merging available sources.
- **Retracted record**: Preserve `retracted: true` flag.
