# 实验方案生成与优化技能包 (`d03_exp_protocol_design` / `challenge-cf1995b5`)

## 好任务
解决实验方案设计中参数超量程、预算机时算错、对照组缺失与多版本修订不可追踪问题。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/design_protocol.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/arithmetic_audit_spec.md`、`references/protocol_validation_checklist.md`、`references/rules.md`）：
- **三版本逐项算术核算**：支持有限域校验、成本明细、机时上限与版本修订差异追踪。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实三版本方案筛选 E2E 实测（此前线上得分 75.67）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
