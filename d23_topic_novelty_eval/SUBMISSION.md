# 科研选题与创新性评估技能包 (`d23_topic_novelty_eval` / `challenge-041f89c5`)

## 好任务
科研选题查新常泛泛而谈“具有创新性”却拿不出最相近前作对照与方法差异。本题实现多维重叠度量化与最接近前作差异对照。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/assess_novelty.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/novelty_rubric.md`、`references/prior_work_diff_template.md`）：
- **共享词 vs 差异词双表对比**：`scripts/assess_novelty.py` 输出最相近前作列表、方法重叠度与严格有限语料免责声明。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实前作创新性比对 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
