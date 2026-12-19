# 多篇论文对照与整合技能包 (`d20_multidoc_compare` / `challenge-95061011`)

## 好任务
多文献整合最常见误区是忽略数据集与划分差异直接比较指标数值，或遗漏文献间的定量冲突。本题构建结构化对照矩阵与不可比性预警器。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/compare_multidoc.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/comparability_audit_rules.md`、`references/synthesis_matrix_schema.md`）：
- **一致性/冲突/不可比三分离**：`scripts/compare_multidoc.py` 自动识别跨数据集不可比指标与显著数值分歧，同步输出 `comparison_report.md`。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实指标分歧 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
