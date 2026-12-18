# 公式解析与数学推理技能包 (`d06_formula_math_reasoning` / `challenge-7c37626c`)

## 好任务
解决论文公式核验中“符号未定义、量纲不一致、奇点/定义域越界、数值残差未验证”的问题。

## 好作品
- `scripts/parse_verify_math.py`：基于安全 AST 求值、符号提取、量纲一致性审计与奇点捕获。
- `references/math_audit_checklist.md`：公式核验标准清单。

## 好效果
实测可准确识别量纲冲突、奇点错误与数值残差，不编造未定义符号。
