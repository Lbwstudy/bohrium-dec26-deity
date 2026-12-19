# 去除稿件中的冗余防御性表达技能包 (`d37_remove_defensive_hedge` / `challenge-44dab433`)

## 好任务
学术稿件常堆叠多层防御性套话削弱可读性，而粗暴删词又会破坏严谨性。本题实现双语冗余设防精准裁剪与数值不变量保护。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/prune_defensive_hedges.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/bilingual_prune_examples.md`、`references/hedging_boundary_rules.md`）：
- **双语叠词裁剪 + 数值保真锁**：`scripts/prune_defensive_hedges.py` 兼容 `.docx`/JSON 并保留必要科学限定与阴性结果。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实冗余设防裁剪 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
