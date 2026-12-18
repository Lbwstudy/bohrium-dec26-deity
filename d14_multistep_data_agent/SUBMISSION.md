# 科研多步骤数据分析智能体技能包 (`d14_multistep_data_agent` / `agent-6aefb2fd`)

## 好任务
解决多步骤科研数据分析中“交叉验证前全局标准化导致数据泄漏、阶段产物不可追溯”的问题。

## 好作品
- `scripts/multistep_pipeline.py`：四阶段可审计 DAG（入库哈希 -> EDA -> 折内防泄漏 5-fold CV Ridge -> 诊断图渲染）。
- `references/multistep_dag_contract.md`：四阶段 DAG 契约规范。

## 好效果
实测可在真实 SQLite 数据集上无泄漏完成 5 折交叉验证并输出真实诊断图。
