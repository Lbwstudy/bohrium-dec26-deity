# 学术规范与合规检查技能包 (`d35_academic_compliance` / `challenge-de9f0708`)

## 好任务
投稿前常遗漏伦理审批、利益冲突、数据可用性或作者贡献声明导致拒稿。本题构建 5 项合规核查与本地 5-gram 重复度筛查器。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/audit_compliance.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/compliance_checklist.md`、`references/remediation_templates.md`）：
- **合规评分 + 5-gram 查重**：`scripts/audit_compliance.py` 支持 `.docx`/`.md`/JSON 直读并输出可执行整改清单。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实合规项缺失 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
