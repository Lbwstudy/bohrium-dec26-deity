---
name: ai-context-judge
description: "Contextual judgment separating form-triggered AI-style markers from genuine editorial defects (应修改 vs 应保留) under strict no-rewrite and fixed-candidate-scope guardrails for ai-53cb5f80."
---

# 科研写作｜语境判别：AI 特征是否构成编辑问题 (`ai-context-judge` / `ai-53cb5f80`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **科研写作｜语境判别：AI 特征是否构成编辑问题** (`ai-53cb5f80`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Read `environment/common/task-instruction.txt` and `environment/common/output-requirements.md` (or `/input/task.md`) FIRST to lock exact output file names and column/field schemas.
- Read `cases/C0X/input.json` (or `/input/case.json`), the companion Word `.docx` manuscript (with candidate anchors like `C01-1`, `P01-1`), the script-flagged candidate list, and any author scope/lock notes.
- Identify all locked spans, terminology tables, and study-design notes before judging any candidate.
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **Separate form trigger from editorial defect**: A matched pattern (parallel numbering, contrastive `not only...but also`, `whereas`, emphasis words, structured transitions) does NOT automatically mean `应修改`.
2. **Check author lock & edit boundary FIRST**: Any candidate inside a locked span, verbatim quote, faithful translation, or out-of-scope section MUST be judged `应保留` with explicit boundary rationale.
3. **Evaluate discourse function in full paragraph context**: Inspect the surrounding `.docx` paragraph. If the phrase performs a genuine scientific function — defining terms, sequencing experimental steps in Methods, qualifying scope/limitations, reporting negative results, or distinguishing control vs treatment — judge `应保留`.
4. **Identify true editorial defects (`应修改`)**: Flag ONLY when the expression introduces empty hype (`groundbreaking`, `前所未有`), hollow filler (`it is worth noting`, `值得注意的是`), artificial dramatic contrast not backed by data, or inflated certainty exceeding the reported evidence.
5. **Output strictly 6 structured elements per candidate**: `candidate_id`, `observed_feature` (plain language allowed), binary `decision` (`应修改` or `应保留` ONLY), `context_function`, `traceable_evidence` (paragraph/anchor quote), and `handling_direction`.
6. **Enforce strict non-expansion & no-rewrite**: NEVER rewrite the original manuscript text, NEVER invent extra candidate IDs outside the input list, and verify `len(judgments) == len(input_candidates)`.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/judge_ai_context.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: NEVER rewrite the original manuscript text — this task is strictly contextual triage (`不改写原文`).
- **STRICT**: NEVER add, drop, or rename candidate IDs (`不扩大候选范围`).
- **STRICT**: Binary label MUST be strictly `应修改` or `应保留` — never output ambiguous third categories like `视情况而定`.
- **STRICT**: Protect necessary scientific hedging, negative results, methods sequencing, and author-locked spans against false-positive over-editing (`防止严重误伤`).

## 6. Output Deliverables & Contract Mapping
- `/app/output/result.json` with `case_id`, `no_rewrite_enforced: true`, `judgments` list, plus any Markdown/JSON report required by `common/output-requirements.md`.
- Every item in `judgments` maps 1-to-1 to an input `candidate_id` with traceable `.docx` context evidence.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Parallel numbering (`首先/其次/再次`) in Methods | Legitimate procedural ordering -> `应保留` |
| Contrastive sentence (`不仅...而且...` / `whereas`) comparing Control vs Treatment | Genuine experimental contrast -> `应保留` |
| Author-locked or out-of-scope span containing AI cliché | Boundary protection overrides style preference -> `应保留` |
| Empty hype (`开创性`/`unprecedented`) unsupported by results | Editorial defect -> `应修改` with direction only (no rewrite) |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/ai_context_rubric.md`
- `references/docx_anchor_extraction_guide.md`
- `examples/minimal_spec.json` and `examples/example_output_illustrative.json` (illustrative interface examples only; never copy into real test results).

## 9. Mandatory Pre-Delivery Contract & Non-Clobbering Rule
- **NEVER let a helper script overwrite hidden `output_contract` fields**: Run the Phase 2 helper script writing JSON diagnostics to `/app/work/tool_output.json` (e.g. `--out /app/work/tool_output.json`) while saving auxiliary plots/CSVs/SVGs to `/app/output/`.
- **Synthesize Final `/app/output/result.json`**: Read `/input/case.json`'s `output_contract` (and `common/output-requirements.md` if present), then merge the deterministic evidence from `/app/work/tool_output.json` with your full domain reasoning into `/app/output/result.json` so **100% of `required_fields` + exact `case_id` are satisfied**.
- **Final Gate**: Run `python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json` and confirm `"passed": true` before finishing.

## 8. Final Pre-Delivery Self-Check (5-Dimension Rubric Alignment)
Before finishing, verify all 5 dimensions:
1. **Contract Completeness**: Every `output_contract` key and auxiliary deliverable file exists and is non-empty.
2. **Zero Fabrication**: All numbers, citations, IDs, and quotes trace directly to `/input` or deterministic script outputs.
3. **Edge-Case & Limitation Disclosure**: Explicitly state any missing inputs, assumptions, or scope boundaries.
4. **Cross-Check**: Reconcile script JSON/CSV outputs against raw `/input` materials.
5. **Clean Formatting**: Valid UTF-8 JSON/Markdown/CSV/SVG with no placeholder tokens.
