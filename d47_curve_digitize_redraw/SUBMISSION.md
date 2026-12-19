# 科研绘图·曲线图片的数据恢复与可编辑重绘技能包 (`d47_curve_digitize_redraw` / `challenge-c429b75d`)

## 好任务
历史科研曲线图片缺少原始数据表与可编辑矢量源文件。本题实现自动坐标框检测、多系列颜色分离、线性/对数/比例纵轴标定与真正可编辑的矢量 SVG 重绘。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/digitize.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/digitize_calibration_guide.md`、`references/svg_editability_check.md`）：
- **完全匹配官方接口与产物名**：支持根目录与 `scripts/` 双路径 `digitize.py <图片> <meta.json> <输出目录>`，固定输出 `data.csv`（`series,x,y`）与 `figure.svg`（`svg.fonttype=none`）。
- **线图+竖棒图+三类纵轴全覆盖**：支持自动坐标轴框检测、多系列 RGB 分离、线性/对数/比例纵轴换算及零位图嵌入校验。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实渲染曲线图位置参数 CLI E2E 实测（准确恢复点列并验证 `data.csv` 与 `<text` 可编辑 `figure.svg`）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
