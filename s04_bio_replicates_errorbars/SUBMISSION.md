# 生物实验样本计数与误差线技能包 (`bio-replicates-errorbar-skill`)

## 好任务
面向生物实验与统计作图场景，解决“技术重复误当独立样本、配对缺失处理不当、对数口径计算错误及图注矛盾”等问题。输入 `raw.csv` 与 `design.json`，输出 `figure.svg`、600 DPI `figure.png`、`caption.txt` 与 `result.json`。不额外增加未经指定的显著性检验（如 p 值）。

## 好作品
采用单入口 `make_plot.py`（垫片调用 `scripts/make_plot.py`）+ `references/stat_rules.md`：
- 先按 `(group, subject_id)` 聚合技术重复，确保有效样本量 `n` 严格对应独立生物学个体；
- 配对设计自动整例剔除残缺配对个体；对数口径先取 `log10` 聚合计算再换回原单位显示；
- 自动生成与图中 `n`、中心值及误差线完全一致的英文 `caption.txt`。

## 好效果
已分别在“线性配对（含 1 例残缺配对个体）”与“对数非配对（每例 3 次技术重复）”两套合成数据集上实测通过：样本数 `n`、算术/几何均值与误差线计算精确，`figure.png` 为 600 DPI 且所有散点与连线完整无截断。
