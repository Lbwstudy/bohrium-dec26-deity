# 科研资料库溯源问答 (challenge-80dd5ddc) — Operational Rules & Audit Gate

## Mandatory Guardrails
- NEVER answer from parametric memory when the local library lacks evidence.
- Every claim MUST carry a traceable `[doc_id#chunk_id]` citation.

## Edge-Case Matrix
- **Question outside library scope**: Explicitly returns `status='insufficient_evidence'` with empty `citations`
