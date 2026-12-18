# 文献抽取数据标准化技能包 (`d16_lit_data_standardize` / `challenge-f4bca185`)

## 好任务
解决文献抽取数据中“单位混杂、同义词不统一、重复记录、缺失值误填及无法回溯原文献行号”的六维痛点。

## 好作品
- `scripts/standardize_paper_data.py`：实现单位换算、同义词归一、复合键去重、未知单位人工复核分流及逐单元格溯源账本（`source_paper_id + input_row_id + rule_id`）。
- `references/unit_conversion_table.json`、`references/field_synonym_rules.json`：可复用规则库。

## 好效果
实测可精准完成 SI 单位换算、保留缺失空值并分流未知单位。
