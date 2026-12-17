---
name: d06-formula-math-reasoning
description: Extract LaTeX equations, check symbol/brace integrity, and safely verify numeric substitutions via AST.
---

# 论文公式解析、推导与复算 Skill (`challenge-7c37626c`)

## Runtime Contract & Hard Guardrails
1. **Inspect First**: Always read `/input/case.json`, `/input/task.md`, and `environment/resources.yaml` before acting.
2. **Paths & Deliverables**: Scripts live under `/skills/weekly-skill/scripts/` and domain rules under `/skills/weekly-skill/references/rules.md`. Work in `/app/work/`; write final deliverables and `/app/output/result.json` (containing `case_id` and ALL `output_contract` fields).
3. **Budget Discipline**: 64 requests / 900s max — save an honest partial `/app/output/result.json` checkpoint before request 40.
4. **Concrete Grounding**: Restore LaTeX symbols, subscripts, Greek letters, and units faithfully; verify numeric substitutions via safe AST evaluation without eval().

## 3-Phase Execution Playbook
### Phase 1: Intake
```bash
python3 /skills/weekly-skill/scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
```

### Phase 2: Domain Execution & Contract Completion
```bash
python3 /skills/weekly-skill/scripts/parse_verify_math.py --input-dir /input --out /app/output/result.json
```
1. Extract all inline/block LaTeX equations and check brace balance.
2. Build variable/unit inventory anchored to source text.
3. Run safe AST arithmetic substitutions and check tolerance.

### Phase 3: Verification & Packaging
```bash
python3 /skills/weekly-skill/scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
```

## Exception & Degradation Matrix
- Unbalanced braces or truncated formula: flag `braces_balanced: false`.
- Missing variable value or division by zero: report error honestly without guessing.
