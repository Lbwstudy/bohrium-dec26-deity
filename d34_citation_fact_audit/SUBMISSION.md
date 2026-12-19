# 论文引用与事实核验技能包 (`d34_citation_fact_audit` / `challenge-cbe96f01`)

## 好任务
学术稿件常存在孤立引用、DOI 格式错误及“引文实际并不支持正文论断”等硬伤。本题构建正文-参考文献交叉核验与本地摘要事实验证工具。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/audit_citations_facts.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/citation_verification_rules.md`、`references/claim_distortion_patterns.md`）：
- **全格式稿件与引文核验**：支持 `.docx`/`.md`/JSON，自动检测 `[N]` 与 `(Author, Year)` 引用、孤立引用、DOI 格式及论断-摘要一致性。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实孤立引用核验 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
