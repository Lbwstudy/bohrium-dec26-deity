# 荧光显微组图与比例尺技能包 (`fluorescence-montage-scalebar-skill`)

## 好任务
面向细胞生物学与显微成像领域，输入 `figure.json` 与多通道 16 位灰度 TIFF 图像（含 OME-XML 或同名 JSON 元数据），输出通道顺序正确、全样品统一亮度显示范围、比例尺精确的 `figure.svg`、`figure.pdf`、300 DPI `figure.png`、`figure_info.json` 与 `result.json`。

## 好作品
采用单入口 `make_figure.py`（垫片调用 `scripts/make_figure.py`）+ `references/montage_rules.md`：
- 无损读取 16 位多页 TIFF 与 OME-XML 物理像素尺寸；
- 跨样品按通道统一 `(vmin, vmax)` 显示范围并生成伪彩叠加 `Merge` 面板；
- 严格锁定原始纵横比与完整视野，精准绘制矢量比例尺与可编辑 SVG 文字。

## 好效果
已在 2 样品 × 3 通道（16 位 OME-TIFF，`PhysicalSizeX = 0.25 µm`）合成测试集上实测通过：通道统一范围与 `80.0 px`（`20 µm`）比例尺计算精确，成功导出 `figure.svg`、`figure.pdf`、300 DPI `figure.png` 与 `figure_info.json`。
