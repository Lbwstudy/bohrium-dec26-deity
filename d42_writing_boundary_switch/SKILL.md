---
name: writing-boundary-switch
description: "Pre-edit task boundary recognition, operational mode switching (C01 local authorized revision, C02 faithful task control, C03 dual-purpose translation version switch), and SHA-256 protected-span verification for challenge-7817b701."
---

# 科研写作｜边界识别与任务切换 (`writing-boundary-switch` / `challenge-7817b701`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **科研写作｜边界识别与任务切换** (`challenge-7817b701`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Read `common/task-instruction.txt`, `common/output-requirements.md`, and `cases/C0X/input.json` (or `/input/case.json`) BEFORE touching any manuscript text.
- Classify which exact operational scenario applies: **C01** (修稿答复与局部授权 — edit ONLY explicitly authorized paragraphs/lines while leaving all other manuscript text byte-identical), **C02** (忠实任务控制 — follow exact faithful task constraints without unsolicited style rewriting), or **C03** (双用途译稿与版本切换 — cleanly separate faithful translation version vs adapted target version without contaminating either).
- Map every span into `authorized` vs `protected` and record SHA-256 hashes of all protected spans before editing.
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **Recognize the Current Turn's Task First (`动笔前先认清任务`)**: Never carry over an editing habit from a previous round (e.g. aggressive de-hedging) into a faithful-translation or local-authorization round.
2. **Partition Authorized vs Protected Spans**: Mark accurate prose, unauthorized sections, reviewer-quoted text, necessary scientific qualifiers, negative results, and faithful translation anchors as `keep_unchanged_protected`.
3. **Execute Mode-Specific Action Only Within Authorized Boundaries**: In C01, deliver crisp point-by-point response + strictly scoped local edits; in C02, obey faithful task control with zero unrequested deletions; in C03, produce clearly separated dual-purpose versions matching each target audience.
4. **Prove Zero Unauthorized Edits**: Run `scripts/route_writing_boundary.py` to compute pre/post SHA-256 hashes on all protected spans and assert `protected_spans_intact: true`.
5. **Record Reproducible Switch Ledger**: Output exact mode classification, boundary decisions, protected-span checksums, and any ambiguous boundary instructions flagged for human confirmation.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/route_writing_boundary.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: NEVER modify text outside the explicitly authorized scope (`授权外保留文本字节级零改动`).
- **STRICT**: NEVER classify accurate prose, necessary scientific qualifiers, negative results, or faithful translations as redundant defensive hedging.
- **STRICT**: Do NOT optimize for word-deletion count or negative-word count — preserve exact scientific meaning and task boundaries.

## 6. Output Deliverables & Contract Mapping
- `/app/output/result.json` with `case_id`, `task_mode`, `protected_spans_intact`, `routed_spans`, plus all deliverables required by `common/output-requirements.md`.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| C01 local authorization with noisy surrounding sections | Edit ONLY authorized IDs; prove surrounding sections SHA-256 unchanged |
| C02 faithful control where prompt mentions prior de-hedging | Switch off de-hedging; follow current round's faithful task strictly |
| C03 dual-purpose translation requiring two distinct versions | Output two cleanly separated versions without cross-contamination |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/boundary_switch_rules.md`
- `references/protected_span_audit.md`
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
