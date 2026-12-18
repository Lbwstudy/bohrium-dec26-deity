# 统计分析与结果解读技能包 (`d12_stat_analysis` / `challenge-c0e1e220`)

## 好任务
解决科研统计分析中“未先验正态/方差齐性假设、多重检验未做 FDR 校正、缺少效应量、无法直连 SQLite 数据库”的问题。

## 好作品
- `scripts/run_stat_analysis.py`：自动发现 CSV/TSV 与 SQLite 数据表，先验 Shapiro-Wilk 与 Levene 检验，自动选择参数/非参数检验并计算 Cohen's d 与 BH-FDR。
- `references/stat_decision_tree.md`：统计检验决策树。

## 好效果
实测可在真实 SQLite 数据库上自动完成假设检验、相关性 FDR 校正与组间效应量计算。
