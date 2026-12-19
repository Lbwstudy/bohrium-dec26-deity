# 科研写作｜讨论起草中的冗余防御性表达预防技能包 (`d38_discussion_hedge_prevent` / `challenge-b54a152b`)

## 好任务
科研论文 Discussion 起草阶段极易出现“步步设防、叠词免责”导致论点淹没，但机械删除又会误删合法科学局限。本题在起草阶段同步实现冗余设防预防、合理限定保留与严格字数区间控制。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/draft_clean_discussion.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/discussion_draft_rules.md`、`references/word_range_checklist.md`）：
- **双语设防扫描与字数硬约束**：`scripts/draft_clean_discussion.py` 兼容 `.docx` 与 JSON，同步校验中英文冗余设防模式、`word_count`/`char_count` 区间与必要局限保留。
- **四段式 Discussion 起草规范**：`SKILL.md` 与 `references/discussion_draft_rules.md` 给出可直接执行的写作与自查准则。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实字数区间与冗余设防检测 E2E 实测（`within_word_range=true`、`redundant_hedges_detected=0`）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
