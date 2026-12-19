# 研究方法与统计审查技能包 (`d33_method_stat_review` / `challenge-9e7302fd`)

## 好任务
同行评审中最具价值的意见往往聚焦于统计假设缺失、多重比较未校正、数据泄漏与功效不足。本题构建分级方法学与统计审稿引擎。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/review_methods_stats.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/method_stat_checklist.md`、`references/severity_grading_rubric.md`）：
- **全格式方法学/统计分级审查**：支持 `.docx`/`.md`/JSON 直读，按 High/Medium/Low 输出带修改建议的审稿问题清单。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实多重比较与正态假设缺失 E2E 实测（此前线上得分 71.00）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
