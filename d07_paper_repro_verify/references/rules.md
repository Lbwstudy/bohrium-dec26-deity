# 论文数值方法运行与验算 (challenge-da62e8d4) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER fabricate numerical outputs or copy paper table values into computed results.
- Always report exact `dt`, `h`, solver order, random seed, and relative error against targets.

## Edge-Case Matrix
- **Explicit time-stepper violates CFL stability**: Report blow-up/stability factor and recommend smaller `dt` or implicit scheme
- **Missing initial or boundary condition in paper**: Log in `missing_specs` and state exact assumption used for sensitivity test
