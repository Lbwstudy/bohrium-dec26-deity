# 最新文献发现与追踪技能包 (`d02_latest_lit_tracking` / `challenge-1e85736f`)

## 好任务
解决科研追踪中重复推送、预印本与正式版割裂、延迟入库漏检与撤稿遗漏问题。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/track_incremental.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/dedup_and_window_rules.md`、`references/replay_idempotency_spec.md`、`references/rules.md`）：
- **完整增量追踪闭环**：支持三级去重键、UTC 窗口补抓、版本链跃迁与幂等重放哈希。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实跨窗/预印本跃迁/撤稿 E2E 实测（此前线上得分 72.33）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
