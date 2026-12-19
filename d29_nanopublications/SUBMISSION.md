# Nanopublication 科研断言拆解与结构化构建技能包 (`d29_nanopublications` / `product-arena-09-0e8befd4`)

## 好任务
科研文献中的核心发现往往埋藏在长段落里，直接整段抽取既无法机器推理，也无法核验每条断言到底对应哪一句证据。本题严格围绕「拆得细、对得上、追得回、读得懂」四原则构建可复核 Nanopublication 流水线。

## 好作品
本作品采用三段式确定性架构（`scripts/intake.py` → `scripts/build_nanopub_trig.py` → `scripts/verify_and_package.py`），并配套可复用的领域规范文档（`references/rules.md`、`references/controlled_relation_vocab.json`、`references/nanopub_trig_spec.md`）：
- **原子断言拆解 + 受控词表映射**：`scripts/build_nanopub_trig.py` 将复合结论拆解为单一可证伪三元组，并映射到 `references/controlled_relation_vocab.json`。
- **标准四图 RDF TriG + JSON 双导出**：同步输出含 `:Head`/`:assertion`/`:provenance`/`:pubinfo` 的 `nanopub.trig` 与 `nanopub_records.json`，带确定性内容哈希 ID。
- **自动质量审计器**：自动拦截整段塞入、缺少最小充分证据、自指三元组、非受控谓词与来源缺失问题。
- **输出契约兜底**：自动读取 `/input/case.json` 中的 `output_contract` 与 `case_id`，并校验所有声明产物存在且非空，杜绝漏字段、空文件或敏感信息泄露。

## 好效果
- 已通过真实断言拆解与四图 TriG 语法校验 E2E（`valid_4_graphs=true`）及 67/67 全量规范校验。
- 严格遵循官方题面的真实输入边界与非编造原则：缺失材料、不可比指标、权限或数据边界均如实标注，不以预制模板或臆测数据冒充真实运行结果。
