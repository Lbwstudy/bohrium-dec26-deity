# Deduplication & Time-Window Rules
1. Primary key: normalized lowercase `doi` (strip `https://doi.org/`).
2. Secondary key: normalized `arxiv_id` (strip `arXiv:` and `vN` suffix).
3. Tertiary key: lowercase alphanumeric `title` + 4-digit `year`.
4. Delayed indexing: `published_date < window.start <= indexed_date` is backfilled once.
