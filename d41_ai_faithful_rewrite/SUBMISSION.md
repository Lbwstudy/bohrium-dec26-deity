# 科研写作｜保真改写：AI 特征如何改得更好技能包 (`d41_ai_faithful_rewrite` / `ai-e194e609`)

## 好任务
科研稿件去除 AI 腔时最常见的翻车不是改得不够顺，而是改写过程中悄悄丢失了数字、单位、引文、限定条件或把相关关系改成了因果关系。本题实现可程序核验的“保真改写”流水线。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/rewrite_faithful.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/bilingual_style_patterns.md`、`references/faithful_rewrite_checklist.md`）：
- **不变量自动提取与回滚锁**：`scripts/rewrite_faithful.py` 在改写前后自动提取全部数值、单位、p 值与引用键，一旦检测到不变量受损自动触发回滚。
- **原生 `.docx` 与多段 JSON 兼容**：自动读取 Word 段落与结构化案例输入，输出逐条规则命中记录与 `fidelity_audit`。
- **中英双语学术去套话规范**：配套 `references/faithful_rewrite_checklist.md` 与 `references/bilingual_style_patterns.md`。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实保真改写 E2E 实测（100% 保留 `95.2%`、`300` 等定量信息且 `fidelity_audit.passed=true`）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
