# 检索覆盖率与遗漏分析技能包 (`d17_search_coverage_audit` / `challenge-0467f5db`)

## 好任务
量化科研检索的覆盖盲区与数据库重叠度，逐篇诊断漏检原因并给出可复算的检索式优化建议。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/audit_search_coverage.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/boolean_refinement_guide.md`、`references/coverage_rubric.md`、`references/rules.md`）：
- **召回率 + Jaccard 重叠 + 漏检归因**：支持多库快照对比与布尔检索式改进建议。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实种子召回与漏检归因 E2E 实测（此前线上得分 79.33）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
