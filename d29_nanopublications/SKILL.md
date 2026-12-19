---
name: nanopublications
description: Decompose scientific papers into atomic falsifiable assertions bound to minimal-sufficient verbatim evidence snippets, exact page/section locations, complete bibliographic provenance, controlled predicates, and machine-readable RDF TriG + JSON-LD for product-arena-09-0e8befd4.
---

# Nanopublication 科研断言拆解与结构化构建 (`nanopublications` / `product-arena-09-0e8befd4`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **Nanopublication 科研断言拆解与结构化构建** (`product-arena-09-0e8befd4`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Inspect `/input/case.json` (`output_contract`, `case_id`), `/input/task.md`, and all paper texts (`.pdf`, `.md`, `.txt`, `.json`, `.xml`) in `/input/`.
- Never dump an entire abstract or paragraph into a single assertion field — identify every atomic falsifiable claim in the paper.
- Note bibliographic metadata (title, authors, year, version, DOI/arXiv/PMID) verbatim from the source.
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **拆得细 (Atomic Claim Decomposition)**: Split compound/causal/parallel sentences into single, independently falsifiable assertions `(subject, predicate, object, conditions/scope)`. Preserve quantitative conditions (dose, temperature, dataset, cohort) explicitly in `conditions`.
2. **对得上 (Minimal-Sufficient Evidence Binding)**: Bind EVERY assertion to the minimal verbatim text snippet from the paper that genuinely supports it, plus exact `section`/`page`/`paragraph`/`figure_or_table` locator and `evidence_type` (`direct` vs `indirect`).
3. **追得回 (Complete Provenance Chain)**: Attach `source_doi` (or exact local document ID), `authors`, `year`, `version`, and extraction method to `:provenance`, and creation timestamp + tool URI to `:pubinfo`.
4. **读得懂 (Controlled Vocabulary & 4-Graph TriG Export)**: Map predicates onto `references/controlled_relation_vocab.json`, deduplicate identical triples, and run `scripts/build_nanopub_trig.py` to emit valid 4-graph RDF TriG (`:Head`, `:assertion`, `:provenance`, `:pubinfo`) + structured `nanopub_records.json`.
5. **质量自检 (Automated Quality Audit)**: Flag overly broad assertions (`>500` chars), unsupported claims (no snippet), subject-object swaps, conflicting evidence, or missing DOI/page metadata honestly in `quality_warnings`.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/build_nanopub_trig.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: NEVER stuff an entire paragraph or abstract into one assertion (`严禁整段塞进单一断言`).
- **STRICT**: NEVER fabricate DOIs, authors, page numbers, or supporting quotes when absent from the input paper — mark as `unspecified`.
- **STRICT**: Distinguish `direct` experimental/textual evidence from `indirect` inference, and report cross-table/cross-figure evidence conflicts explicitly.
- **STRICT**: Every generated Nanopublication in `nanopub.trig` MUST contain all 4 mandatory named graphs (`_Head`, `_assertion`, `_provenance`, `_pubinfo`).

## 6. Output Deliverables & Contract Mapping
- `/app/output/nanopub.trig` (valid RDF TriG with 4 named graphs per assertion) and `/app/output/nanopub_records.json` (structured assertions + evidence + provenance + quality flags).
- `/app/output/result.json` preserving `case_id`, all `output_contract` fields, `valid_4_graphs`, `nanopublications`, `quality_warnings`, and `limitations`.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Scanned PDF without text layer or missing full text | Report `status='partial'` / `unreadable_text_layer` honestly without inventing claims |
| Assertion supported only across figure + caption | Cite exact `Figure X` + caption snippet and mark `evidence_type='indirect'` if numerical reading is approximate |
| Claim contradicts another section/table in same paper | Emit both assertions and log conflict in `quality_warnings` |
| Predicate outside controlled vocabulary | Emit safe URI AND flag `uncontrolled_predicate` for review |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/controlled_relation_vocab.json`
- `references/nanopub_trig_spec.md`
- `examples/minimal_spec.json` and `examples/example_output_illustrative.json` (illustrative interface examples only; never copy into real test results).
