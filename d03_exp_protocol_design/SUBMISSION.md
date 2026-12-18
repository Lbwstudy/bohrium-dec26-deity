# 实验方案生成与优化技能包 (`d03_exp_protocol_design` / `challenge-cf1995b5`)

## 好任务
解决实验方案设计中“参数超量程、预算与机时算不准、对照组缺失、多版本修订无追踪”的问题。

## 好作品
- `scripts/design_protocol.py`：对 `v1/v2/v3` 候选方案执行有限域校验、真实单价与机时累加核算、对照完整性检查及版本差异追踪。
- `references/protocol_validation_checklist.md`：明确六维方案核验清单。

## 好效果
严格区分前瞻规划与真实实验结论，实测精准拦截超预算/超域方案并选出最优可行方案。
