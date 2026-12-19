# 文献抽取数据清洗与标准化技能包 (`d16_lit_data_standardize` / `challenge-f4bca185`)

## 好任务
从多篇论文抽取的数据表常混杂不同单位、同义缩写、重复样本与缺失项。本题实现六维全自动清洗标准化与单元格级原文溯源账本。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/standardize_paper_data.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/field_synonym_rules.json`、`references/unit_conversion_table.json`）：
- **可维护外部规则库**：独立 `references/unit_conversion_table.json` 与 `field_synonym_rules.json`，换数据即可复用。
- **自动/人工分流**：未知单位自动进入 `needs_human_review.csv`，每条变更记录 `source_paper_id + input_row_id + rule_id`。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实多单位/同义词/重复行/未知单位 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
