---
name: discussion-hedge-prevent
description: Draft clean Discussion paragraphs with word-range and hedge audits.
---

# 讨论起草中的防御性表达预防 (`discussion-hedge-prevent`)

## When to Use
Use this skill for **讨论起草中的防御性表达预防** (`challenge-b54a152b`).

## Official Concrete Case Guardrails
- Operate strictly on provided local `/input` files and `case.json` records.
- Never fabricate citations, external database coverage, or unsupported conclusions.
- Preserve `case_id`, `status`, and all `output_contract` fields in `/app/output/result.json`.

## 3-Phase CLI Workflow
1. **Intake**: `python3 scripts/intake.py --input-dir /input --out /app/work/intake_manifest.json`
2. **Execute**: `python3 scripts/draft_clean_discussion.py --input-dir /input --out-dir /app/output`
3. **Verify**: `python3 scripts/verify_and_package.py --case-json /input/case.json --result-json /app/output/result.json --out-report /app/work/verify_report.json`

## Output Contract
- `discussion_draft`, `word_count`, `within_word_range`

## Edge-Case Handling
- **Empty or missing inputs**: Report explicit `limitations` without crashing.
- **Conflicting or incomplete metadata**: Surface conflicts/gaps explicitly instead of silent guessing.
- **Output validation**: Always run `verify_and_package.py` before finishing.

## References
- See `references/` for domain rubrics and checklists.
- See `examples/minimal_spec.json` and `examples/example_output_illustrative.json`.
