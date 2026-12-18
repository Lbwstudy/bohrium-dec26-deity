---
name: dataset-curation
description: Clean, deduplicate, schema-validate, and document scientific datasets with datasheet metadata.
---

# 科研数据集清洗与构建 (dataset-curation)

## When to Use
Use this skill whenever the task requires **科研数据集清洗与构建**: Clean, deduplicate, schema-validate, and document scientific datasets with datasheet metadata.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/curate_dataset.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
