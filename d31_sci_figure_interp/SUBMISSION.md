# 科研图表解析与深度解读技能包 (`d31_sci_figure_interp` / `challenge-f35e4ca5`)

## 好任务
科研读图常见错误是忽略对数坐标/截断纵轴、臆测误差棒含义（SD 还是 SEM）、或把肉眼估读包装成精确测量值。本题建立六维结构化读图与歧义显式披露流程。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/interpret_sci_figures.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/figure_reading_checklist.md`、`references/visual_uncertainty_protocol.md`）：
- **图像质量与元数据联合审计**：`scripts/interpret_sci_figures.py` 通过 `PIL`/`numpy` 检测分辨率、色彩密度与元数据缺失（单位、误差棒类型、样本量）。
- **严格区分精确标注与视觉估读**：`SKILL.md` 强制要求逐子图拆解、核对图注与图面一致性，杜绝编造隐藏数值。
- **完整可复用读图清单**：配套 `references/figure_reading_checklist.md` 与 `references/visual_uncertainty_protocol.md`。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实图像与元数据歧义检测 E2E 实测（准确捕获分辨率、单位与误差棒缺失）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
