# 基于研究材料撰写科研论文技能包 (`d36_paper_writing_from_mat` / `challenge-308a6fdc`)

## 好任务
基于零散实验材料起草论文时，基础模型极易为了行文流畅而凭空编造实验数字、对比基线或参考文献。本题构建材料到 IMRaD 章节的逐条溯源写作与缺口显式标注机制。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/draft_paper_from_materials.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/imrad_grounding_guide.md`、`references/material_traceability_schema.md`）：
- **多源材料自动归类与数字锚定**：`scripts/draft_paper_from_materials.py` 自动汇总 JSON/MD/TXT/CSV 材料并提取数字锚点生成 `evidence_map.json`。
- **缺口显式占位不编造**：缺失章节自动写入 `[MISSING_MATERIAL]` 并记录至 `missing_sections`。
- **完整 IMRaD 写作与溯源规范**：配套 `references/imrad_grounding_guide.md` 与 `references/material_traceability_schema.md`。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实缺口检测与材料映射 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
