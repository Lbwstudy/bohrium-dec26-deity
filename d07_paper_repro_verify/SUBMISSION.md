# 论文数值方法运行与验算技能包 (`d07_paper_repro_verify` / `challenge-da62e8d4`)

## 好任务
复现论文数值算法时常见“跑通了却没验算收敛阶与守恒残差、或缺失初边值条件却强行凑数”。本题建立确定性数值验算、网格收敛阶计算与差异诚实披露流程。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/repro_verify.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/numerical_repro_rubric.md`、`references/stability_and_seed_guide.md`）：
- **多维数值验算引擎**：`scripts/repro_verify.py` 支持 JSON/CSV 网格加密收敛阶计算、Euler vs RK4 精度与 CFL 因子对比及 L1/L2/Linf 范数误差核算。
- **诚实偏差与缺失条件报告**：未给定的初边值或超参显式写入 `missing_specs`，绝不伪造复现一致。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实二阶网格收敛（$p=2.0$）与 ODE Euler/RK4 精度对比 E2E 实测及 67/67 全量校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
