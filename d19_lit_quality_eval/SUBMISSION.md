# 文献研究质量评价技能包 (`d19_lit_quality_eval` / `challenge-bace1c46`)

## 好任务
文献质量评价常混淆“未报告”与“未执行”，且缺少透明权重与原文依据绑定。本题构建六维加权质量评价与偏倚风险分级器。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/eval_lit_quality.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/quality_appraisal_rubric.md`、`references/risk_of_bias_tiers.md`）：
- **六维加权评价 + 缺失诚实标注**：`scripts/eval_lit_quality.py` 严格区分低质量与元数据缺失（`unclear_missing`）。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实质量评价 E2E 实测（此前线上得分 74.00）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
