# Word (.docx) Candidate Anchor Inspection Guide
- Use `scripts/intake.py` or `scripts/judge_ai_context.py` to inspect `.docx` XML (`word/document.xml`) without binary corruption.
- Match each candidate ID (e.g., `C01-1`, `P01-1`) to its exact paragraph and read at least 1 sentence before and after before deciding.
- Record paragraph index and verbatim snippet in `traceable_evidence`.
