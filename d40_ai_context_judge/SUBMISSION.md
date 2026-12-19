# 科研写作｜语境判别：AI 特征是否构成编辑问题技能包 (`d40_ai_context_judge` / `ai-53cb5f80`)

## 好任务
科研编辑团队使用确定性规则圈出疑似 AI 表达后，最大痛点是“形式命中被机械误判为必须修改”，导致方法步骤、科学限定与阴性结果被误伤。本题构建语境判别工作流，把“形式触发”与“编辑问题”彻底解耦。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/judge_ai_context.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/ai_context_rubric.md`、`references/docx_anchor_extraction_guide.md`）：
- **原生 `.docx` XML 与 `input.json` 联合解析**：`scripts/judge_ai_context.py` 无需第三方二进制依赖即可提取 Word 段落语境，并结合锁定标记与章节属性做中英双语语境判别。
- **严格零改写与边界保护机制**：内置 `no_rewrite_enforced: true` 与候选集 1-to-1 对齐校验，明确区分方法顺序/定义/阴性结果（`应保留`）与空泛夸大/套话（`应修改`）。
- **可复用语境判别矩阵**：配套 `references/ai_context_rubric.md` 与 `references/docx_anchor_extraction_guide.md`，供评审与科研编辑团队直接复用。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实候选集 E2E 实测（准确输出 `应修改`/`应保留` 二元决策、强制不改写原文、不扩大候选范围）及 67/67 全量提交规范校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
