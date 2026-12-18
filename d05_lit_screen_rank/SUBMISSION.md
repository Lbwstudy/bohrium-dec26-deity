# 文献筛选与智能排序技能包 (`d05_lit_screen_rank`)

## 好任务
解决文献筛选中漏筛、合成重复导出干扰、审稿人意见冲突无裁定以及同分排序不透明的问题。

## 好作品
三阶段架构（`intake.py` → `screen_rank.py` → `verify_and_package.py`），实现全记录三层分类（`included`/`borderline`/`excluded`）、冲突意见裁定日志、确定性平局裁决与 `screening_audit.json`。

## 好效果
已在本地含重复导出、审稿冲突、三层分类与同分平局裁决的 9 篇样例上端到端实测通过。
