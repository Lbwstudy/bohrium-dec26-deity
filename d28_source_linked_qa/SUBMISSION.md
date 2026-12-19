# 科研资料库溯源问答技能包 (`d28_source_linked_qa` / `challenge-80dd5ddc`)

## 好任务
科研资料库问答最怕“靠模型先验编造答案、找不到原段落出处”。本题实现段落级 TF-IDF 检索、行内 `[doc_id#chunk_id]` 溯源与无证据拒答机制。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/answer_source_linked.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/chunking_and_scoring.md`、`references/citation_grounding_rules.md`）：
- **段落级 TF-IDF 检索引擎**：支持 JSON 与多 `.md`/`.txt` 自动切块检索与严格无证据拒答。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实有证据作答与无证据拒答 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
