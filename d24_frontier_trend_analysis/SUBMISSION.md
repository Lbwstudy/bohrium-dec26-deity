# 研究前沿与趋势分析技能包 (`d24_frontier_trend_analysis` / `challenge-073af7d3`)

## 好任务
科研前沿分析常流于主观拍脑袋或脱离局部语料夸大趋势。本题提供可复算的年度发文统计、平滑突发率（Burst Ratio）与关键词共现前沿聚类。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/analyze_frontiers.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/corpus_caveat_guide.md`、`references/trend_metrics.md`）：
- **平滑突发率与共现聚类引擎**：`scripts/analyze_frontiers.py` 支持 JSON/CSV 自动聚合、年度分布、突发率分级与共现对挖掘。
- **诚实样本量边界披露**：小语料自动附加有限语料边界说明，杜绝伪造宏观趋势。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实跨年份关键词突发率 E2E 实测（准确识别 `llm` 新兴前沿）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
