---
name: ai-faithful-rewrite
description: "Fidelity-preserving academic rewriting eliminating AI-style clichés, empty transitions, and overblown adjectives while programmatically guaranteeing 100% preservation of numbers, units, p-values, citations, and scope for ai-e194e609."
---

# 科研写作｜保真改写：AI 特征如何改得更好 (`ai-faithful-rewrite` / `ai-e194e609`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **科研写作｜保真改写：AI 特征如何改得更好** (`ai-e194e609`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Read `common/task-instruction.txt`, `common/output-requirements.md`, and `cases/C0X/input.json` (or `/input/case.json`) first.
- Extract the target paragraphs from the `.docx` manuscript or JSON input along with any locked terminology/scope notes.
- Inventory every invariant token (numbers, units, p-values, confidence intervals, sample sizes, citation keys, causal hedges, negative results) BEFORE rewriting a single word.
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **Lock Factual Invariants First**: Extract all numbers, units, statistical outputs, citations, named entities, and causal direction (`associated with` != `causes`) into a hard invariant checklist.
2. **Target Only Editorial AI Defects**: Strip hollow hype (`groundbreaking`, `开创性`), empty throat-clearing (`it is worth noting`, `值得注意的是`), repetitive synthetic triads, and inflated certainty.
3. **Preserve Scientific Precision & Register**: Keep domain terminology exact, preserve necessary scientific scope qualifiers and negative findings, and tighten sentence flow without dumbing down technical precision.
4. **Run Programmatic Fidelity Audit**: Execute `scripts/rewrite_faithful.py` (or compare `extract_invariants(before) == extract_invariants(after)`) to verify 0 dropped numbers, 0 dropped citations, and 0 scope shifts.
5. **Document Rationale & Diff**: For every edited span, report the exact before/after text, the AI defect removed, and confirmation that factual meaning and boundaries remain intact.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/rewrite_faithful.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: NEVER alter, round, or drop any number, unit, percentage, sample size, p-value, or citation key.
- **STRICT**: NEVER strengthen correlation (`associated with`/`相关`) into causation (`causes`/`导致`) during stylistic tightening.
- **STRICT**: NEVER delete legitimate limitations, negative results, or author-locked sentences.
- **STRICT**: NEVER fabricate new citations, mechanisms, or experimental explanations not present in the source paragraph.

## 6. Output Deliverables & Contract Mapping
- `/app/output/result.json` with `case_id`, `original_text`, `rewritten_text`, `fidelity_audit`, `rules_applied`, plus any case-required Markdown/JSON deliverables.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Paragraph already clean and concise | Keep unchanged rather than forcing artificial edits |
| Paragraph contains locked terminology or exact quote | Preserve exact term/quote verbatim while only cleaning surrounding filler |
| Rewriting accidentally alters a statistic or citation | Automatic rollback triggered; re-edit preserving all invariants |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/bilingual_style_patterns.md`
- `references/faithful_rewrite_checklist.md`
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
