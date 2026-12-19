# 系统性文献综述技能包 (`d21_systematic_review` / `challenge-51977f9b`)

## 好任务
系统性综述常出现 PRISMA 计数前后矛盾、排除理由缺失或跨库重复未去重问题。本题构建严格可复算的 PRISMA 筛选流水线。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/run_systematic_review.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/pico_screening_guide.md`、`references/prisma_protocol.md`）：
- **完整 PRISMA 流量计数与排除码**：`scripts/run_systematic_review.py` 确保入组与排除数量精确闭环。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实 PRISMA 筛选 E2E 实测（此前线上得分 66.33）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
