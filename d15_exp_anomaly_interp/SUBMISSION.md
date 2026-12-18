# 实验结果解读与异常排查技能包 (`d15_exp_anomaly_interp` / `challenge-8354c69a`)

## 好任务
解决多批次/多通道实验数据中“饱和平线、离群漂移难定位、归因缺乏可检验排序”的问题。

## 好作品
- `scripts/interpret_anomalies.py`：实现 MAD 稳健 Z-score、平线饱和检测与跨轨迹漂移定位，输出标准五段式结构化报告。
- `references/five_section_anomaly_rubric.md`：五段式异常解读规范。

## 好效果
实测可精准定位饱和通道与离群轨迹，并严格保留来源单位与阈值歧义。
