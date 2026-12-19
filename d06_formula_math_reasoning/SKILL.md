---
name: formula-math-reasoning
description: "Parse LaTeX/text scientific equations, inventory symbols & units, audit dimensional homogeneity, run safe AST numerical/finite-difference sensitivity & singularity checks for challenge-7c37626c."
---

# 公式解析与数学推理核验 (`formula-math-reasoning` / `challenge-7c37626c`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **公式解析与数学推理核验** (`challenge-7c37626c`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Inspect `/input/case.json`, `.tex`, `.md`, and `.json` files to extract every equation and its symbol definitions/units.
- Run `scripts/parse_verify_math.py` to execute safe AST numerical substitution, dimensional checks, and sensitivity derivatives.
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **Build Complete Symbol & Domain Table**: List every variable, physical unit/dimension, domain constraint (`x > 0`, `T > 0 K`), and flag any symbol whose definition is missing from the paper.
2. **Audit Dimensional Homogeneity**: Verify both sides of every equation share identical base dimensions (`M, L, T, I, Θ, N, J`) and that arguments to `exp`, `log`, `sin`, `cos` are dimensionless.
3. **Verify Algebraic Steps & Limiting Cases**: Check each derivation step via symbolic transformation AND numerical test-point substitution (checking boundary limits `x -> 0`, `x -> inf`, conservation invariants, and finite-difference partial derivatives).
4. **Catch Singularities & Domain Violations**: Explicitly report division-by-zero, negative square roots, non-positive logarithms, or divergent series.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/parse_verify_math.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: NEVER invent definitions or units for symbols that are undefined in the paper.
- **STRICT**: NEVER claim a derivation step is valid without checking sign errors, missing factors (e.g. `2`, `pi`), and dimensional consistency.

## 6. Output Deliverables & Contract Mapping
- `/app/output/result.json` with `equations`, `symbol_table`, `uncertainties`, and all `output_contract` fields.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Division by zero or `log(<=0)` at test point | Caught cleanly as `division_by_zero` / `domain_error` without crashing |
| Dimensionally mismatched LHS vs RHS | Flagged `dimensional_audit.passed=false` with exact mismatch string |
| Symbol defined nowhere in paper | Listed in `undefined_symbols` and `uncertainties` |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/math_audit_checklist.md`
- `references/si_dimensions_ref.md`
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
