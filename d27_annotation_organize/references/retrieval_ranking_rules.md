# Retrieval Scoring Rules
- Exact normalized tag hit: +3; substring match: +2; unique token overlap: +1 per token.
- Tie-break deterministically by `ann_id`.
