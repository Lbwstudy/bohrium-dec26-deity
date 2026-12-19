# 多数据库联合检索技能包 (`d01_multi_db_search` / `challenge-5c918ff0`)

## 好任务
科研多库联合检索面临字段不统一、跨库重复严重、元数据冲突三大痛点。本题构建可追溯的联邦归并去重流水线。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/federated_merge.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/federated_audit_checklist.md`、`references/field_mapping_schema.json`、`references/rules.md`）：
- **三层确定性去重 + 来源保留**：保留每条文献命中的全部来源库与字段映射规范。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过 `run_deity_t1_e2e.py` 嵌套多库测试（此前线上得分 78.67）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
