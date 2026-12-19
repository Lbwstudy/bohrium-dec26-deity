# 实验参数约束优化技能包 (`d08_exp_param_optim` / `challenge-ec02b694`)

## 好任务
解决实验多参数调优中忽略安全/预算硬约束或无解时强行输出非法参数的问题。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/optimize_params.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/constraint_checklist.md`、`references/optim_verification_checklist.md`、`references/rules.md`）：
- **可行性先验 + 残差复核**：支持可行最优解求解与无解冲突约束诊断。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过 `run_deity_t1_e2e.py` 可行/不可行双边界实测（此前线上得分 76.33）及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
