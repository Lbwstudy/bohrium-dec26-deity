# 论文数值方法运行与验算技能包 (`d07_paper_repro_verify` / `challenge-da62e8d4`)

## 好任务
解决论文数值实验复现中“网格收敛阶未验算、ODE/PDE 离散误差未量化、缺失超参未披露”的问题。

## 好作品
- `scripts/repro_verify.py`：实现网格收敛阶自动计算、Euler vs RK4 数值对比及缺失条件披露。
- `references/numerical_repro_rubric.md`：数值验算规范。

## 好效果
实测可准确计算出二阶收敛阶（$p \approx 2.0$）并如实报告缺失条件。
