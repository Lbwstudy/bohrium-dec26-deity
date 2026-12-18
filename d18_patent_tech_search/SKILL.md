---
name: patent-tech-search
description: Prior-art patent and scientific paper comparison grounded in finite USPTO corpus.
---

# 专利与技术文献检索 (`patent-tech-search`)

## When to Use
Use this skill for **专利与技术文献检索** (`challenge-ad3e9357`).

## Official Concrete Case Guardrails
- Operate strictly on provided local `/input` files and `case.json` records.
- Never fabricate citations, external database coverage, or unsupported conclusions.
- Preserve `case_id`, `status`, and all `output_contract` fields in `/app/output/result.json`.

## 3-Phase CLI Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/search_patents.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`

## Output Contract
- `prior_art_patents`, `scientific_comparison_papers`, `element_coverage`

## Edge-Case Handling
- **Empty or missing inputs**: Report explicit `limitations` without crashing.
- **Conflicting or incomplete metadata**: Surface conflicts/gaps explicitly instead of silent guessing.
- **Output validation**: Always run `verify_and_package.py` before finishing.

## References
- See `references/` for domain rubrics and checklists.
- See `examples/minimal_spec.json` and `examples/example_output_illustrative.json`.
