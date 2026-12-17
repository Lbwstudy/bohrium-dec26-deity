# XRD 图稿自查与修复技能包 (`xrd-figure-audit-repair-skill`)

## 好任务
面向材料表征领域常见的双面板 XRD 图稿拼图与标注核查场景。输入包含 `figure.svg`、`figure.png`、`data.json` 与 `tools/svg2png.py` 的图稿包，自动产出修复后的 `figure.svg`、重新导出的 `figure.png`、逐项核查报告 `issues.json` 及 `result.json`。明确不处理未知物相自动识别或实验曲线原始数据篡改。

## 好作品
采用单入口 `fix_figure.py`（根目录垫片调用 `scripts/fix_figure.py`）+ `references/xrd_audit_rules.md` 精简结构：
- **曲线几何锁**：修改前后计算所有实验 XRD 曲线 `<path>`/`<polyline>` 的 SHA-256，确保实验数据零改动；
- **四类精准核查**：对照 `data.json` 逐一核对样品名、峰位 `(hkl)/2θ` 标注、PDF 标准卡片编号与图例色块颜色，仅修复真实错误、零误改；
- **一致导出**：优先调用图稿包自带 `tools/svg2png.py` 导出 `figure.png`，保证矢量图与位图完全一致。

## 好效果
已在双面板合成 XRD 压力测试集（含 4 处人为注入错误：错位样品名、错误 `(hkl)` 峰位、错误 PDF 卡号、图例颜色错配，以及 2 处正确对照元素）上实测通过：4 处错误全部检出并精准修复，正确元素零误改，`curve_geometry_preserved: true`，`figure.png` 渲染清晰无空白。
