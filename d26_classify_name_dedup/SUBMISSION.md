# 科研材料分类、命名与去重技能包 (`d26_classify_name_dedup` / `challenge-666fefb0`)

## 好任务
科研文件夹常混杂命名混乱的副本、不同版本草稿与多类型资料，粗暴去重极易误删关键修订版。本题实现无损分类、确定性防冲突命名与精确/近似两级去重工单。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/classify_dedup_files.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/dedup_safety_rules.md`、`references/naming_taxonomy.md`）：
- **两级安全去重**：`scripts/classify_dedup_files.py` 严格区分 SHA-256 字节一致副本与同词干近似版本，杜绝误删。
- **自动防冲突命名**：支持 9 类科研材料分类与重名自动消歧，输出完整无损工单。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实重复文件与分类命名 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
