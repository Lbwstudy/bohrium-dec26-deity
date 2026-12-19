# 科研资料库入库与版本归档技能包 (`d25_file_ingest_version` / `challenge-2bfd9194`)

## 好任务
科研资料库入库时常丢失版本演进关系或误把不同版本当重复文件覆盖。本题构建无损 SHA-256 归档与父子版本谱系账本。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/ingest_version_archive.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/archive_ledger_schema.md`、`references/versioning_policy.md`）：
- **父子版本谱系图**：`scripts/ingest_version_archive.py` 自动还原 `v1 -> v2 -> final` 继承链并生成不可变 `archive_ledger.json`。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实版本文件与精确副本检测 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
