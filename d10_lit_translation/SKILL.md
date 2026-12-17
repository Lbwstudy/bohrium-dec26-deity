---
name: d10-lit-translation
description: Paragraph-aligned bilingual scientific translation with glossary enforcement and numeric/formula/citation fidelity auditing.
---

# 阅读03｜文献翻译 (`product-arena-01-5a9928c1`)

## Runtime Contract & Hard Guardrails
1. **Inspect First**: Always read `/input/case.json`, `/input/task.md`, and `environment/resources.yaml` before acting.
2. **Paths & Deliverables**: Scripts live under `/skills/weekly-skill/scripts/` and domain rules under `/skills/weekly-skill/references/rules.md`. Work in `/app/work/`; write final deliverables and `/app/output/result.json` (containing `case_id` and ALL `output_contract` fields).
3. **Budget Discipline**: 64 requests / 900s max — save an honest partial `/app/output/result.json` checkpoint before request 40.
4. **Concrete Grounding**: Translate faithfully paragraph-by-paragraph with exact preservation of numbers, units, LaTeX formulas, and citation markers.

## 3-Phase Execution Playbook
### Phase 1: Intake
```bash
python3 /skills/weekly-skill/scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
```

### Phase 2: Domain Execution & Contract Completion
```bash
python3 /skills/weekly-skill/scripts/translate_audit.py --input-dir /input --out /app/output/result.json
```
1. Align source and target paragraphs.
2. Lock glossary terms, numbers, units, formulas, and `[N]` citations.
3. Run `translate_audit.py` to catch any dropped numbers or citations.

### Phase 3: Verification & Packaging
```bash
python3 /skills/weekly-skill/scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
```

## Exception & Degradation Matrix
- Missing text layer or image-only tables: flag untranslatable regions honestly.
