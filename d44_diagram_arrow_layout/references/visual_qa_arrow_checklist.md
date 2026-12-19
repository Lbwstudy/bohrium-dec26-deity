# Visual QA Checklist Before Delivery
- [ ] Every required node present with exact spelling
- [ ] Every required arrow connects exact source -> target with correct arrowhead direction
- [ ] Zero forbidden/old wrong arrows left over
- [ ] Target orientation (horizontal/vertical) satisfied with zero text clipping or box overlap

## Directed Edge & Layout Audit Table
- Build an explicit `(source_node -> target_node, arrow_style, label)` table before editing.
- Verify every arrowhead tip touches its target border cleanly (no floating/reversed/crossed arrows).
- Enforce >= 12px whitespace margin around text labels and node borders; inspect output image after edit.
