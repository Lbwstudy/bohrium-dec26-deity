# Biological Replicate Rules (`references/stat_rules.md`)
- Aggregate technical replicates per `(group, subject_id)` first.
- For `log10`, transform `log10(v)` before averaging technical replicates and computing `SD`/`SEM`/`CI95`.
