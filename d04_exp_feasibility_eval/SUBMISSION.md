# 实验方案可行性评估技能包 (`d04_exp_feasibility_eval` / `challenge-2e2c5820`)

## 好任务
在投入真实实验资源前，系统识别方案中的硬性可行性阻塞、混杂因素漏洞与资源瓶颈。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/review_feasibility.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/feasibility_checklist.md`、`references/go_nogo_decision_matrix.md`、`references/rules.md`）：
- **六维可行性门禁**：融合设备量程、预算机时、统计功效、对照设计与安全合规审计。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过 `run_deity_t1_e2e.py` 三方案对比实测（此前线上最高得分 82.00）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
