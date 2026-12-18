# 科研数据可视化技能包 (`d13_data_viz` / `challenge-9562cc8d`)

## 好任务
解决科研配图“配色不友好、缺少样本量标注、无矢量 SVG、未做非空图像质检”的问题。

## 好作品
- `scripts/build_sci_viz.py`：支持 CSV/SQLite 直读，采用 Okabe-Ito 色盲友好调色板输出 300-DPI PNG + SVG，并用 `PIL.Image` 自动校验像素方差。
- `references/viz_style_and_qa_guide.md`：科研绘图与视觉质检规范。

## 好效果
实测在真实 SQLite 数据集上稳定渲染高分辨率 PNG/SVG 并通过非空白图像校验。
