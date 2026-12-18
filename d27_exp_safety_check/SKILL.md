---
name: exp-safety-check
description: Audit experimental protocols against chemical/biosafety/radiation regulations and PPE/waste rules.
---

# 实验安全合规检查 (exp-safety-check)

## When to Use
Use this skill whenever the task requires **实验安全合规检查**: Audit experimental protocols against chemical/biosafety/radiation regulations and PPE/waste rules.

## Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/check_exp_safety.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`
