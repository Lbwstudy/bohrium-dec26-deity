# 科研绘图·曲线图片的数据恢复与可编辑重绘 (challenge-c429b75d) — Operational Rules & Audit Gate

## Mandatory Guardrails
- Output CSV MUST be named **`/app/output/data.csv`** with fixed header **`series,x,y`**.
- Output SVG MUST be named **`/app/output/figure.svg`** with real editable `<text>` elements and real vector `<path>`/`<rect>` primitives — NEVER embed the source PNG/JPG inside the SVG!
- Support linear X-axis and `linear` / `log` / `fraction` (height ratio) Y-axis accurately.

## Edge-Case Matrix
- **Logarithmic Y-axis (`y_scale='log'`)**: Uses exact `10^(log10(y_min) + frac*(log10(y_max)-log10(y_min)))` mapping
- **Vertical bar chart (`chart_type='bar'`)**: Detects contiguous bar columns and extracts top-edge Y heights + `<rect>` SVG bars
- **Black/dark curve series**: Segments low-luminance pixels separately from colored series
- **Unusual plot margins or inner legend**: Refine exact `plot_box` pixel coordinates visually and re-run `digitize.py`
