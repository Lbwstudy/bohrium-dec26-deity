# 实验方案可行性评估技能包 (`d04_exp_feasibility_eval`)

## 好任务
对实验方案完成七类硬约束逐项审查、四态资源盘点、工时与预算独立复算及伦理合规路由，杜绝把“方案没写”误判为“方案满足”。

## 好作品
三阶段架构（`intake.py` → `review_feasibility.py` → `verify_and_package.py`），严格区分 `PASS` / `FAIL` / `MISSING_INFO` / `CONFLICT`，并输出 `feasibility_matrix.json`。

## 好效果
已在本地多版本方案（含四态资源盘点、预算自相矛盾 `CONFLICT`、人体伦理 `MISSING_INFO` 拦截）上端到端实测通过。
