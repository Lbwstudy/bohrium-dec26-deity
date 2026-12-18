# 多数据库联合检索技能包 (`d01_multi_db_search`)

## 好任务
解决多学术数据库字段不统一、同篇异构去重难、字段冲突无仲裁、部分库失败静默吞掉的问题。

## 好作品
三阶段架构（`intake.py` → `federated_merge.py` → `verify_and_package.py`），支持 Crossref/EuropePMC/PubMed/OpenAlex 嵌套字段映射、两级去重与同题异 DOI 仲裁标记、优先级合并与字段级来源回溯，并输出 `coverage_matrix.json`。

## 好效果
已在本地多库快照（含嵌套 Crossref、模糊标题去重、同题异 DOI 仲裁、撤稿标记与超时源降级）上端到端实测通过。
