# 实验结果解读与异常排查技能包 (`d15_exp_anomaly_interp` / `challenge-8354c69a`)

## 好任务
面对多批次曲线（如 197 条弯曲轨迹）、多工作表 Excel 及跨折计算实验，基础 Agent 极易遗漏平线饱和、混淆批次漂移或编造湿实验原因。本题构建五段式多模态异常定位流水线。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/interpret_anomalies.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/five_section_anomaly_rubric.md`、`references/robust_detection_thresholds.md`）：
- **多模态直读**：`scripts/interpret_anomalies.py` 兼容批量 CSV 轨迹、原生 XML 解析多 Sheet `.xlsx` 与 `.m` 脚本盘点。
- **稳健异常与漂移双检**：MAD Z-score + 平线饱和检测 + Kruskal-Wallis 批次/折间漂移检验，输出完整五段式报告。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实多轨迹饱和与离群点定位 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
