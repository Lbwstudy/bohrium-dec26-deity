# XRD Audit Rules (`references/xrd_audit_rules.md`)
- `data.json` aliases: `samples`/`curves`/`patterns`, `peaks`/`reflections`/`annotations`, `pdf_cards`/`reference_cards`/`standards`/`cards`.
- Never modify experimental curve `<path d="...">` or `<polyline points="...">`.
- Always verify `curve_geometry_preserved == True` in `issues.json` and `result.json`.
