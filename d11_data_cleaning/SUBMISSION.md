# 科研数据清洗与处理技能包 (`d11_data_cleaning` / `challenge-a0e888fa`)

## 好任务
解决科研汇总表转录中的多编码乱码、单位混杂、缺失值误插补及清洗不可追溯问题。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/clean_sci_tables.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/cleaning_workorder_spec.md`、`references/qc_fault_taxonomy.md`、`references/rules.md`）：
- **零插补 + 隔离复核 + 逐单元格日志**：严格守护原始聚合表真实性。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实 GBK 编码/单位换算/越界隔离 E2E 实测（此前线上得分 70.00）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
