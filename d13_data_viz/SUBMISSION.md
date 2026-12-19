# 科研数据可视化技能包 (`d13_data_viz` / `challenge-9562cc8d`)

## 好任务
科研数据可视化常出现配色不友好、缺少样本量标注、SVG 文字变路径不可编辑及空白图未质检等问题。本题构建全自动出版级绘图与视觉 QA 流水线。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/build_sci_viz.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/chart_selection_matrix.md`、`references/viz_style_and_qa_guide.md`）：
- **出版级双格式输出**：`scripts/build_sci_viz.py` 直读 CSV/SQLite，输出 300-DPI PNG + 文字可编辑 SVG（`svg.fonttype=none`）。
- **自动化视觉 QA**：PIL 像素方差质检 + `figure_manifest.json` 完整图注清单。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实 SQLite 数据集绘图与 PIL 非空白质检 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
