---
name: diagram-arrow-layout
description: "Guide AI to inspect raster relationship diagrams, verify exact node/arrow direction specifications, call the environment's image-generation/editing model to correct arrows and re-layout (e.g. horizontal to vertical) without overlap, and run visual QA verification for challenge-1233bebf."
---

# 科研绘图·关系图的箭头校正与版面重排 (`diagram-arrow-layout` / `challenge-1233bebf`)

## 1. Mission & When to Trigger
Activate this skill whenever the user or evaluation harness invokes **科研绘图·关系图的箭头校正与版面重排** (`challenge-1233bebf`).
This skill is engineered to outperform a base Agent on **actual task accuracy, verifiability, gain over baseline, error resilience, and reusable domain resources** by combining a strict domain methodology with deterministic Python pre-inspection, domain computation/auditing, and post-run contract verification.

## 2. Phase 0 — Mandatory Input & Output-Contract Discovery
Before producing any answer or running downstream logic, inspect the actual mounted workspace:
- Check `environment/resources.yaml` FIRST to identify the exact preconfigured **image-generation / image-editing model or CLI tool** available inside the container.
- Inspect the input raster diagram image (`.png`/`.jpg`), `/input/case.json` (`output_contract`, required output image filename), and the exact required node list, directed edge/arrow specification, and target orientation.
- Run `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json` to automatically inventory `/input/case.json`, `task.md`, nested `cases/C0X/input.json`, `common/output-requirements.md`, and all `.docx`, `.xlsx`, `.sqlite`, `.csv`, `.json`, `.svg`, `.png`, `.md`, `.tex`, `.m` files.
- Read `required_fields` from `/app/work/intake_manifest.json` AND inspect `/input/task.md` or any `common/output-requirements.md` so **not a single required output field or auxiliary deliverable file is ever omitted**.

## 3. Domain Decision Framework & Execution Playbook
Follow this exact step-by-step protocol rather than improvising ad-hoc summaries:
1. **Audit Current Image vs Target Relation List**: Inspect the input diagram image carefully. List EVERY wrong arrow direction, wrong source/target endpoint, missing node, and layout collision.
2. **Construct Structured Relation & Layout Specification**: Run `scripts/fix_diagram_arrows.py --input-dir /input --out /app/work/tool_output.json` to generate a clean node+edge+layout checklist and `image_edit_prompt.txt`.
3. **Invoke the Image-Editing / Image-Generation Model**: Call the container's image-generation/editing tool (per `environment/resources.yaml`) passing the original reference image + explicit structured prompt specifying orientation, verbatim node labels, and every directed arrow (`A -> B`).
4. **Visual QA & Iterative Correction Loop**: Visually inspect the generated output image! Check EVERY SINGLE arrow endpoint and arrowhead direction against the input relation list. If ANY arrow points backward or any label is garbled, refine the prompt and regenerate (up to 3 iterations).
5. **Deliver Final Image, Modification Notes & Contract-Exact `result.json`**: Save the final modified image to the exact path specified by `output_contract` and write `/app/output/result.json`.

## 4. Deterministic 3-Phase CLI Workflow
1. **Phase 1 — Intake & Schema Discovery**:
   ```bash
   python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json
   ```
2. **Phase 2 — Domain Execution / Audit Engine**:
   ```bash
   python3 scripts/fix_diagram_arrows.py --input-dir /input --out-dir /app/output
   ```
   *(If `/input` uses nested `cases/C0X/input.json` or multi-file materials, pass `--case-json <path>` or inspect the script's structured JSON/Markdown outputs and synthesize all nuanced domain judgments with the script's deterministic evidence.)*
3. **Phase 3 — Output Contract & Artifact Verification**:
   ```bash
   python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json
   ```
   Re-check every field of `/app/output/result.json` against `/input/case.json`'s `output_contract` and fix any discrepancy before completing the turn.

## 5. Non-Negotiable Anti-Fabrication & Scope Guardrails
- **STRICT**: This is a **raster image-input task (`调用生图模型完成修改`)** — ALWAYS produce the actual modified diagram image (`.png`/`.jpg`) via the environment's image-editing/generation model.
- **STRICT**: NEVER alter, drop, or invent scientific nodes or relationships beyond the input specification.
- **STRICT**: ALWAYS visually verify EVERY arrowhead direction and endpoint on the generated image before finishing.

## 6. Output Deliverables & Contract Mapping
- Actual publication-ready modified diagram image under `/app/output/` (exact filename per `output_contract`), concise modification log, and `/app/output/result.json`.
- Always preserve exact `case_id`, honest `status` (`completed` / `partial` / `insufficient_evidence`), `limitations`, and exact provenance anchors (`file`, `section`, `row_id`, `page`, `span_id`, or `rule_id`).
- Save partial deliverables early if an input is large or multi-part, then refine incrementally within budget.

## 7. Edge-Case & Failure-Mode Matrix
| Edge Case / Failure Mode | Required Handling |
|-|-|
| Landscape-to-portrait reflow causes cramped labels | Switch to clean top-to-bottom tiered layers with generous vertical spacing and wrapped multi-line box labels |
| Generated image reverses 1 arrow or misspells 1 label | Detect in Visual QA and regenerate with explicit negative constraint ('do NOT point arrow from B to A; arrow MUST point from A to B') |

## 8. Reusable Reference Resources
- `references/rules.md`
- `references/diagram_layout_rules.md`
- `references/visual_qa_arrow_checklist.md`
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
