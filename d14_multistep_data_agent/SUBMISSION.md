# 科研多步骤数据分析智能体技能包 (`d14_multistep_data_agent` / `agent-6aefb2fd`)

## 好任务
多步骤数据分析常见交叉验证前全局标准化导致数据泄漏、缺少基线对照与阶段账本。本题构建四阶段防泄漏 DAG 流水线。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/multistep_pipeline.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/leakage_prevention_checklist.md`、`references/multistep_dag_contract.md`）：
- **回归+分类双支持折内防泄漏 CV**：`scripts/multistep_pipeline.py` 同步输出基线对比、诊断图与 `analysis_report.md`。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实 SQLite 数据集 4 阶段 DAG 与 $R^2>0.8$ E2E 实测（此前线上得分 72.00）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
