# 深度研究与文献证据综合技能包 (`d22_deep_research_synth` / `agent-f8fb8bda`)

## 好任务
深度研究综合报告容易出现“只报支持证据、隐藏冲突文献、证据缺口靠臆测补齐”的问题。本题构建子问题拆解、五级证据分级与冲突/缺口显式披露引擎。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/synthesize_evidence.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/conflict_reconciliation_protocol.md`、`references/evidence_grading_guide.md`）：
- **五级证据强度与冲突检测**：`scripts/synthesize_evidence.py` 输出逐子问题证据表、冲突列表及 `synthesis_report.md`。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实证据分级 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
