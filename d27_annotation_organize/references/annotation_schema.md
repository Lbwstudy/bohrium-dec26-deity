# Literature Annotation Schema (challenge-c050aaed)
- Required anchors: `id`, `doc_id`, `page`/`section`, `tags` (normalized lowercase), `quote` (verbatim), `comment`.
- Index exports: inverted `tag_index` (`tag -> [ann_id]`) and `doc_index` (`doc_id -> [ann_id]`).
