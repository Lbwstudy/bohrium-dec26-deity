# 科研写作｜边界识别与任务切换技能包 (`d42_writing_boundary_switch` / `challenge-7817b701`)

## 好任务
科研写作多轮协作中，模型最容易“惯性越界”——把上一轮去防御性表达的习惯带入本轮的忠实翻译或局部授权修稿，误改未授权段落。本题构建动笔前边界识别、任务模式切换与 SHA-256 零误改证明机制。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/route_writing_boundary.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/boundary_switch_rules.md`、`references/protected_span_audit.md`）：
- **三模式路由引擎**：`scripts/route_writing_boundary.py` 显式区分 `local_authorized_revision`、`faithful_translation_control`、`dual_purpose_version_switch` 与 `keep_unchanged_protected`。
- **密码学级保护区校验**：对全部未授权/保护区间计算修改前后 SHA-256 哈希，数学证明 `protected_spans_intact: true`。
- **完整边界切换规范**：配套 `references/boundary_switch_rules.md` 与 `references/protected_span_audit.md`。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实保护区间零改动 E2E 实测（`protected_spans_intact=true`）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
