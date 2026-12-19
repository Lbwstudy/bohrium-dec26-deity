# Non-Target Drift Audit Checklist
- [ ] Round k target edit accurately applied
- [ ] All Round 1..(k-1) edits intact
- [ ] Unrelated icons, colors, layout, and typography unchanged

## Version-Lock Keep-Zone vs Edit-Zone Gate
- Define explicit `keep_zones` (untouched panels, axes, legends) vs `edit_zones` bounding boxes for `v1 -> v2 -> v3`.
- After each edit, diff untouched regions against the prior version to guarantee zero unintended drift.
