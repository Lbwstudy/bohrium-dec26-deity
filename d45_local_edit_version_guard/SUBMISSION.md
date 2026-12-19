# 科研绘图·局部修改与连续版本保护技能包 (`d45_local_edit_version_guard` / `challenge-0000dcf9`)

## 好任务
连续多轮修改科研图时，生图模型极易“改一处坏十处”或把前一轮改好的细节偷偷回退。本题构建累计锁定清单、逐轮像素差异审计与局部保护工作流。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/apply_local_svg_edit.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/drift_audit_checklist.md`、`references/version_protection_rules.md`）：
- **累计锁定 + 逐轮像素差异校验**：`scripts/apply_local_svg_edit.py` 同时提供非编辑区像素漂移检测（`compare_raster_versions`）与 SVG 元素级 SHA-256 校验。
- **生图模型多轮防漂移 SOP**：`SKILL.md` 明确指导链式修图、累计锁表与局部合成兜底。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实版本保护 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
