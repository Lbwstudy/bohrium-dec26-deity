---
name: latex-write-compile
description: Generate, lint, and compile LaTeX manuscripts with BibTeX/equation/figure cross-reference checks.
---

# LaTeX 写作与编译 (latex-write-compile)

## When to Use
Use this skill whenever the task requires **LaTeX 写作与编译**: Generate, lint, and compile LaTeX manuscripts with BibTeX/equation/figure cross-reference checks.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/compile_latex.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
