# 曲线图片的数据恢复与可编辑重绘技能包 (`curve-digitize-redraw-skill`)

## 好任务
面向历史科研资料抢救与图表重绘场景，输入 PNG/JPG 二维折线图或竖棒图及配套 `meta.json`，输出标准化数据表 `data.csv`（固定表头 `series,x,y`）、纯矢量可编辑 `figure.svg` 与 `result.json`。明确不将原位图整体嵌入 SVG 冒充矢量图。

## 好作品
采用单入口 `digitize.py`（垫片调用 `scripts/digitize.py`）+ `references/digitize_rules.md`：
- 自动定位坐标框并完成线性、对数及框高比例坐标标定；
- 按系列颜色距离分离曲线/竖棒并提取数值，导出 `data.csv`；
- 使用 Matplotlib 纯矢量重绘可编辑文字与数据图元，并自检确保零 `<image>` 标签。

## 好效果
已在双系列合成折线图与对数竖棒图上实测通过：两条曲线恢复 RMSE 均低于量程 2.5%，`data.csv` 表头与数值准确，`figure.svg` 无任何嵌入位图且文字可编辑。
