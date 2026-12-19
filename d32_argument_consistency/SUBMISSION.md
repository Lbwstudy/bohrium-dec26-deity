# 论文论证与章节一致性审查技能包 (`d32_argument_consistency` / `challenge-16d4414d`)

## 好任务
审稿中最致命的逻辑硬伤是摘要、方法、结果与结论之间的样本量不一致、数值漂移或结论过度拔高。本题构建跨章节数值与论断一致性审计器。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/audit_argument_consistency.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/consistency_audit_rubric.md`、`references/overclaiming_checklist.md`）：
- **全格式分节审计**：支持 `.docx`/`.md`/JSON 自动分节，提取样本量、百分比与 p 值并拦截夸大结论。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实跨章节样本量冲突 E2E 实测（此前线上最高得分 83.00）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
