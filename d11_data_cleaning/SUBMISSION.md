# 科研数据清洗与处理技能包 (`d11_data_cleaning` / `challenge-a0e888fa`)

## 好任务
解决科研汇总表转录中的多编码乱码、单位混杂、缺失值误插补及清洗过程不可追溯问题。

## 好作品
- `scripts/clean_sci_tables.py`：支持 `utf-8-sig/utf-8/gb18030/gbk/latin-1` 自动解码、单位归一、零插补缺失保留、异常行隔离及逐单元格变更日志。
- `references/qc_fault_taxonomy.md`：编码与质量缺陷分类规范。

## 好效果
实测可无损解码 GBK/BOM 表格、精准换算单位并隔离越界行，绝不编造缺失值。
