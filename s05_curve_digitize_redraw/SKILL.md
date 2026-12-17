---
name: curve-digitize-redraw-skill
description: Digitize 2D line or bar chart images (PNG/JPG) using axis/series metadata into data.csv (series,x,y) and redraw a clean, editable vector figure.svg with zero embedded raster images.
---

# Curve Digitization & Vector Redraw Skill (`curve-digitize-redraw-skill`)

Recover numerical `(x, y)` series from 2D line or bar chart images using `meta.json` calibration, export `data.csv` (`series,x,y`), and redraw a 100% editable vector `figure.svg` + `result.json`.

## Usage
```bash
python3 digitize.py <图片> <meta.json> <输出目录>
```
*(Also runnable as `python3 scripts/digitize.py <图片> <meta.json> <输出目录>`.)*

## Key Rules
1. **Axis Calibration**: Detect plot frame `(x_left, x_right, y_top, y_bottom)` and map pixels to `(x, y)` for linear, `log10`, or box-height fraction Y-axes.
2. **Color Segmentation**: Separate each series by RGB distance to `meta.json` series color and extract robust median `y` (line) or bar top `y` (bar).
3. **True Vector Output**: Redraw `figure.svg` with `svg.fonttype = 'none'` and real Matplotlib vector primitives; never embed the input PNG/JPG inside `figure.svg`.
