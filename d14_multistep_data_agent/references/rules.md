# 科研多步骤数据分析智能体 (agent-6aefb2fd) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER fit scalers or imputers before train/test splitting.
- Always benchmark against a naive baseline.

## Edge-Case Matrix
- **Dataset has both numeric & categorical targets (Iris/Wine)**: Runs both regression and classification fold-internal CV
