---
name: d09-pdf-doc-parse
description: Parse academic PDF/text documents into structured sections, tables, equations, and page-anchored provenance.
---

# 阅读01｜科研 PDF 文档解析 (`product-arena-08-3027d350`)

## Runtime Contract & Hard Guardrails
1. **Inspect First**: Always read `/input/case.json`, `/input/task.md`, and `environment/resources.yaml` before acting.
2. **Paths & Deliverables**: Scripts live under `/skills/weekly-skill/scripts/` and domain rules under `/skills/weekly-skill/references/rules.md`. Work in `/app/work/`; write final deliverables and `/app/output/result.json` (containing `case_id` and ALL `output_contract` fields).
3. **Budget Discipline**: 64 requests / 900s max — save an honest partial `/app/output/result.json` checkpoint before request 40.
4. **Concrete Grounding**: Parse actual provided documents/PDFs without fabricating text from labels; flag encrypted or scanned PDFs honestly.

## 3-Phase Execution Playbook
### Phase 1: Intake
```bash
python3 /skills/weekly-skill/scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
```

### Phase 2: Domain Execution & Contract Completion
```bash
python3 /skills/weekly-skill/scripts/parse_pdf_doc.py --input-dir /input --out /app/output/result.json
```
1. Extract text layer from PDFs (or fallback gracefully) and index pages.
2. Identify title, abstract, section hierarchy, tables, and references.
3. Anchor every extracted block to page/offset.

### Phase 3: Verification & Packaging
```bash
python3 /skills/weekly-skill/scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
```

## Exception & Degradation Matrix
- Encrypted or image-only PDF: record `pdf_status` honestly without inventing content.
