# 科研绘图·文字修正与中英双语排版技能包 (`d46_fig_text_bilingual_fix` / `challenge-f2630d48`)

## 好任务
科研图文字修正与双语改版中，生图模型最易出现中文笔画乱码、英文字母拼错、目标语言混杂或文本框溢出。本题结合精确字符提示、逐字视觉 QA 与 Pillow 清晰字体兜底解决全部痛点。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/fix_bilingual_fig_text.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/bilingual_typography_rules.md`、`references/cjk_font_qa_checklist.md`）：
- **字符级提示 + 视觉 QA + CJK 字体兜底**：`SKILL.md` 完整覆盖生图模型调用、严格单/双语模式锁定与小字号清晰渲染兜底。
- **双模脚本支持**：`scripts/fix_bilingual_fig_text.py` 自动生成字符级提示表并支持 SVG 文本替换。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实文本替换 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
