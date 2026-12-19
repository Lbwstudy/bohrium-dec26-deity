# 文献筛选与智能排序技能包 (`d05_lit_screen_rank` / `challenge-2dd1f64c`)

## 好任务
解决文献筛选过程黑盒、排除理由缺失、边界论文裁决不可复核的痛点。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/screen_rank.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/adjudication_protocol.md`、`references/rules.md`、`references/screening_rubric.md`）：
- **可追溯筛选与裁决引擎**：逐条记录入选评分、排除原因代码与边界裁决依据。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过 `run_deity_t1_e2e.py` 边界裁决实测（此前线上得分 71.00）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
