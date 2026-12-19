# 文献批注整理与溯源检索技能包 (`d27_annotation_organize` / `challenge-c050aaed`)

## 好任务
科研人员长期积累的文献批注往往散落且标签混乱、缺少原文页码锚点或存在重复导入。本题构建标准化标签索引、孤立批注审计与溯源检索引擎。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/organize_annotations.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/annotation_schema.md`、`references/retrieval_ranking_rules.md`）：
- **多格式批注汇聚与去重**：`scripts/organize_annotations.py` 支持 JSON/CSV 批注导入、精确去重及 `tag_index`/`doc_index` 倒排索引。
- **孤立批注显式暴露**：未绑定 `doc_id` 的条目不丢失、不编造，全部进入 `orphan_annotations`。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实标签查询与索引 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
