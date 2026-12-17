---
name: bio-replicates-errorbar-skill
description: Aggregate technical replicates to independent biological subjects, handle paired complete-case filtering and linear/log10 scales accurately, and generate editable SVG, 600 DPI PNG, and consistent English caption.txt.
---

# Biological Replicates & Error Bar Skill (`bio-replicates-errorbar-skill`)

Properly separate technical replicates from independent biological subjects (`n`), compute exact linear or log10-scale summary statistics and error bars, and generate `figure.svg`, 600 DPI `figure.png`, `caption.txt`, and `result.json`.

## Usage
```bash
python3 make_plot.py <raw.csv> <design.json> <输出目录>
```
*(Also runnable as `python3 scripts/make_plot.py <raw.csv> <design.json> <输出目录>`.)*

## Statistical Rules
1. **Technical Replicate Aggregation**: Always average technical replicates per `(group, subject_id)` first; `n` equals independent biological subjects, never technical replicate rows.
2. **Paired Design**: When `paired: true`, exclude any subject missing one or more conditions.
3. **Linear vs Log10**: Linear uses arithmetic mean; `log10` transforms raw values (`> 0`) to `log10` before technical-replicate aggregation and error-bar computation, then transforms back (`10**x`) for display.
4. **Consistency**: `caption.txt` must match plotted `n`, center metric, and error bar type (`SD`/`SEM`/`CI95`/`IQR`) without adding unsolicited p-values.
