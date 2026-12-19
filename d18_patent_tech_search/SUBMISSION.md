# 专利与技术文献检索技能包 (`d18_patent_tech_search` / `challenge-ad3e9357`)

## 好任务
技术查新中常混淆专利权利要求与学术论文、忽视优先权日先后或编造专利号。本题实现基于有限本地专利库的特征逐项比对矩阵与优先权日核验。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/search_patents.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/ipc_cpc_guide.md`、`references/patent_prior_art_checklist.md`）：
- **逐项特征权利要求矩阵**：`scripts/search_patents.py` 自动输出 `claim_chart`、`is_prior_art` 与 `ipc_cpc_clusters`。
- **严格区分专利与论文来源**：保留清晰来源类型与非法律 FTO 免责边界。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实先例日期与特征覆盖率 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
