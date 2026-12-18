---
name: bioseq-annot
description: Annotate DNA/RNA/protein sequences, motifs, ORFs, and functional domain summaries.
---

# 生物序列注释与分析 (bioseq-annot)

## When to Use
Use this skill whenever the task requires **生物序列注释与分析**: Annotate DNA/RNA/protein sequences, motifs, ORFs, and functional domain summaries.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/annotate_bioseq.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
