---
name: d07-paper-repro-verify
description: Execute candidate numerical methods in isolated subprocesses, record runtime env, and verify metrics against pre-specified tolerances.
---

# 论文数值方法的运行与验算 (`challenge-da62e8d4`)

## Runtime Contract & Hard Guardrails
1. **Inspect First**: Always read `/input/case.json`, `/input/task.md`, and `environment/resources.yaml` before acting.
2. **Paths & Deliverables**: Scripts live under `/skills/weekly-skill/scripts/` and domain rules under `/skills/weekly-skill/references/rules.md`. Work in `/app/work/`; write final deliverables and `/app/output/result.json` (containing `case_id` and ALL `output_contract` fields).
3. **Budget Discipline**: 64 requests / 900s max — save an honest partial `/app/output/result.json` checkpoint before request 40.
4. **Concrete Grounding**: Run the provided candidate numerical methods, verify against original sources and pre-specified tolerances; note missing original data/repos honestly.

## 3-Phase Execution Playbook
### Phase 1: Intake
```bash
python3 /skills/weekly-skill/scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
```

### Phase 2: Domain Execution & Contract Completion
```bash
python3 /skills/weekly-skill/scripts/repro_verify.py --input-dir /input --out /app/output/result.json
```
1. Locate candidate `.py` scripts and target metrics/tolerances.
2. Execute each script in an isolated subprocess with timeout.
3. Compare observed metrics vs target within tolerance and attribute discrepancies.

### Phase 3: Verification & Packaging
```bash
python3 /skills/weekly-skill/scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
```

## Exception & Degradation Matrix
- Missing script or non-zero exit code: record `status: missing_script` or `returncode != 0` without fabricating metrics.
