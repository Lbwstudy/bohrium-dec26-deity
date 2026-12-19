# Nanopublication 科研断言拆解与结构化构建 (product-arena-09-0e8befd4) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER stuff an entire paragraph or abstract into one assertion (`严禁整段塞进单一断言`).
- NEVER fabricate DOIs, authors, page numbers, or supporting quotes when absent from the input paper — mark as `unspecified`.
- Distinguish `direct` experimental/textual evidence from `indirect` inference, and report cross-table/cross-figure evidence conflicts explicitly.
- Every generated Nanopublication in `nanopub.trig` MUST contain all 4 mandatory named graphs (`_Head`, `_assertion`, `_provenance`, `_pubinfo`).

## Edge-Case Matrix
- **Scanned PDF without text layer or missing full text**: Report `status='partial'` / `unreadable_text_layer` honestly without inventing claims
- **Assertion supported only across figure + caption**: Cite exact `Figure X` + caption snippet and mark `evidence_type='indirect'` if numerical reading is approximate
- **Claim contradicts another section/table in same paper**: Emit both assertions and log conflict in `quality_warnings`
- **Predicate outside controlled vocabulary**: Emit safe URI AND flag `uncontrolled_predicate` for review
