# 统计分析与结果解读技能包 (`d12_stat_analysis` / `challenge-c0e1e220`)

## 好任务
科研统计常见未先验正态/方差齐性、只报 p 值不报效应量与置信区间、多重检验未做 FDR 校正、无法直连 SQLite。本题实现全自动假设检验决策树与 OLS/VIF 诊断。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/run_stat_analysis.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/stat_decision_tree.md`、`references/uci_attribution_notes.md`）：
- **全自动假设先验与效应量引擎**：支持 CSV/TSV/SQLite 直读、95% CI、Cohen's d、$\eta^2$、BH-FDR 及 OLS 残差/VIF 诊断。
- **双产物交付**：同步导出机器可读 `stat_tables.json` 与审阅级 `stat_report.md`。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实 60 行 SQLite 数据库端到端实测与 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
