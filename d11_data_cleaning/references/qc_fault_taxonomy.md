# QC Fault Taxonomy
- `R_MISSING_PRESERVE`: Missing tokens (`N/A`, `--`, `null`, empty) kept empty without imputation.
- `R_UNIT_*`: Deterministic SI/canonical unit conversion.
- `R_OUT_OF_RANGE`: Value outside declared `[min, max]` routed to `quarantine_rows.csv`.
