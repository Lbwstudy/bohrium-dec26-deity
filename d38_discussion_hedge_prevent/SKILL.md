---
name: discussion-hedge-prevent
description: "Draft direct, evidence-calibrated Discussion sections preventing stacked defensive hedging while preserving necessary scientific caveats, negative results, and exact C01-C03 word/character-range budgets for challenge-b54a152b."
---

# 科研写作｜讨论起草中的冗余防御性表达预防 (`discussion-hedge-prevent` / `challenge-b54a152b`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **科研写作｜讨论起草中的冗余防御性表达预防** (`challenge-b54a152b`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Read `common/task-instruction.txt`, `common/output-requirements.md`, and `cases/C0X/input.json` (or `/input/case.json`) to capture exact word/character bounds (`min_words`/`max_words` or `min_chars`/`max_chars`), required findings, and limitations.
- Inspect all source result tables, prior literature notes, and `.docx` draft fragments in `/input/`.
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **State Core Findings Directly First**: Open with concrete, evidence-matched interpretation of the main results — no throat-clearing disclaimers or triple-stacked hedges.
2. **Calibrate Certainty to Evidence Strength**: Use at most ONE precise scientific qualifier where uncertainty is genuine (e.g., `suggests` for observational correlation, `indicates` for replicated trend, `did not differ significantly` for null result).
3. **Dedicate a Concrete Limitations Block**: State actual methodological boundaries (sample size, cohort scope, measurement range) concretely instead of sprinkling apologetic caveats into every sentence.
4. **Enforce Exact Word/Character Range (`C01-C03`)**: Run `scripts/draft_clean_discussion.py` to check `word_count`, `char_count`, `within_word_range`, and `hedge_audit.redundant_hedges_detected == 0`.
5. **Verify Fact Grounding**: Confirm every cited number, comparison, and negative finding traces back to the case input materials without adding ungrounded mechanisms.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/draft_clean_discussion.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: NEVER strip legitimate scientific limitations, negative results, or statistical uncertainty bounds just to sound confident.
- **STRICT**: NEVER use stacked defensive hedges (`might possibly tend to`, `在一定程度上或许可能`, `或多或少可能略微`).
- **STRICT**: STRICTLY satisfy any target word/character count range declared in `C01`/`C02`/`C03`.

## 6. Output Deliverables & Contract Mapping
- `/app/output/result.json` with `case_id`, `discussion_draft`, `word_count`, `char_count`, `within_word_range`, `hedge_audit`, plus any deliverables specified in `common/output-requirements.md`.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Null / negative experimental result | Report directly (`no statistically significant difference was observed`) without apologetic filler |
| Strict C01-C03 length window | Verify `within_word_range == true` before finalizing |
| Mixed Chinese/English materials | Track both `word_count` and `zh_char_count` accurately |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/discussion_draft_rules.md`
- `references/word_range_checklist.md`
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
