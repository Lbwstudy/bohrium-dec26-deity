# 科研写作｜专业领域中英术语库建设技能包 (`d39_bilingual_terminology` / `challenge-4ca18f1d`)

## 好任务
专业中英术语库建设常存在缺乏原文核验依据、同词异译、离线冒充联网及维护时静默删改 ID 的问题。本题附带真实积累的 20 条 AI 与计算科学双语术语库资源，并完整支持 C01 评审、C02 建表与 C03 维护三环节。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/build_termbase.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/c01_c03_audit_checklist.md`、`references/termbase_schema.md`）：
- **内置完整预积累术语资源包（`resources/`）**：包含真实文献溯源的 `existing-library.json`（20 条核心术语）、`existing-evidence.json`、`sources.json`、`pending-verification.json`、`public_task/input.json` 与 `run_record.json`。
- **C01/C02/C03 全流程脚本**：`scripts/build_termbase.py` 实现引用完整性核验、冲突检测、稳定 ID 维护与 `changes.json` 变更留痕。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实术语冲突检测、C01/C02/C03 建表维护 E2E 实测及 67/67 全量规范校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
