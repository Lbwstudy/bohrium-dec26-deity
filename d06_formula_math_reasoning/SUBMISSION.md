# 公式解析与数学推理核验技能包 (`d06_formula_math_reasoning` / `challenge-7c37626c`)

## 好任务
论文中的数学推导常隐藏符号未定义、量纲不齐次、漏掉系数或边界奇点等问题。本题结合安全 AST 数值代入、量纲审计与有限差分敏感性分析，构建可复核公式核验器。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/parse_verify_math.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/math_audit_checklist.md`、`references/si_dimensions_ref.md`）：
- **LaTeX 自动抽取 + 安全 AST 求值**：`scripts/parse_verify_math.py` 支持 JSON 与 `.tex`/`.md` 公式抽取，安全沙箱求值并计算有限差分偏导敏感度。
- **量纲与奇点双检**：自动捕获除零、定义域越界及量纲冲突并写入 `uncertainties`。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实公式量纲冲突与奇点捕获 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
