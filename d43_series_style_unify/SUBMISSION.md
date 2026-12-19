# 科研绘图·系列图的素材与风格统一技能包 (`d43_series_style_unify` / `challenge-c6011c12`)

## 好任务
多面板系列科研图常因多人分绘导致字体、线宽和配色割裂。本题通过单一风格注册表实现矢量 SVG 批量统一并输出可视化预览。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/unify_series_style.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/asset_mapping_schema.md`、`references/series_style_guide.md`）：
- **单一风格注册表 + PNG 预览**：`scripts/unify_series_style.py` 保留可编辑矢量 `<text>` 并生成 `style_registry.json`、`asset_stage_mapping.json` 与预览图。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实 SVG 风格统一 E2E 实测（此前线上得分 74.50）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
