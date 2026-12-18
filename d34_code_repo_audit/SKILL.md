---
name: code-repo-audit
description: Audit scientific codebases for reproducibility, dependency pinning, data leakage, and seed determinism.
---

# 科研代码库审计 (code-repo-audit)

## When to Use
Use this skill whenever the task requires **科研代码库审计**: Audit scientific codebases for reproducibility, dependency pinning, data leakage, and seed determinism.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/audit_code_repo.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
