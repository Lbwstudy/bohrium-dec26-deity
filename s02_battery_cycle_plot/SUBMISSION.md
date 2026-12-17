# 电池充放电与循环性能作图技能包 (`battery-cycle-plotting-skill`)

## 好任务
面向电化学与电池测试领域，处理列名、单位与容量口径各异的电池测试 CSV 记录与 JSON 作图配置，输出可编辑双面板矢量图 `figure.svg`、预览图 `figure.png` 与 `result.json`。明确不凭空插值补全缺失循环，也不支持私有二进制测试仪原格式。

## 好作品
采用单入口 `plot_cycles.py`（垫片调用 `scripts/plot_cycles.py`）+ `references/battery_plot_rules.md`：
- 自动识别中英文列名与充放电/搁置工步；
- 严格按 `active_mass` 与 `mass_unit` 换算比容量（`mAh g⁻¹`），严格按配置口径计算保持率与库仑效率；
- 遇到缺失循环保留断线留白并在 `result.json` 中诚实记录。

## 好效果
已使用含缺失循环（第 5 圈缺失）的多圈模拟充放电 CSV 与 `mg` 级质量配置完成实测：准确计算第 2 圈基准保持率与平均库仑效率，缺失圈不插值，`figure.svg` 文字可编辑且与 `figure.png` 视觉清晰无重叠。
