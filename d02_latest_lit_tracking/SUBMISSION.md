# 最新文献发现与追踪技能包 (`d02_latest_lit_tracking` / `challenge-1e85736f`)

## 好任务
针对科研文献追踪中“重复推送、预印本与正式版割裂、延迟入库漏检、撤稿未提醒”四大痛点，构建可回放、幂等的增量追踪流水线。

## 好作品
- `scripts/track_incremental.py`：实现 `DOI -> arXiv(去版本号) -> 归一化标题+年份` 三级去重键、UTC 时间窗边界与延迟入库补抓、版本链跃迁追踪及幂等重放哈希。
- `references/dedup_and_window_rules.md`：明确去重优先级与窗口边界规则。

## 好效果
严格遵守官方 source-bound 边界，不编造远程检索或全文结论，端到端实测精准识别新增、版本跃迁、撤稿与重复抑制。
