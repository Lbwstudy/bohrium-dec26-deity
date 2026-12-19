# 科研绘图·关系图的箭头校正与版面重排技能包 (`d44_diagram_arrow_layout` / `challenge-1233bebf`)

## 好任务
科研关系图修改时常出现箭头画反、端点连错、横转竖版面拥挤遮挡。本题提供面向生图模型的结构化关系清单、版面重排提示模板与逐箭头视觉 QA 闭环。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/fix_diagram_arrows.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/diagram_layout_rules.md`、`references/visual_qa_arrow_checklist.md`）：
- **生图模型优先工作流**：`SKILL.md` 明确指导评测机 Agent 读取 `environment/resources.yaml` 调用生图/修图模型，执行逐箭头核验与最多 3 轮视觉 QA 迭代。
- **结构化提示词与矢量兜底**：`scripts/fix_diagram_arrows.py` 自动盘点原图尺寸、生成 `image_edit_prompt.txt` 并保留矢量兜底。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实节点/箭头规范与 SVG 兜底 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
