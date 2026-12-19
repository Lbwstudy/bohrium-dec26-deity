# C01-C03 Integrity Checklist
1. Zero double-counting between `sources.json` and `source-cards/`.
2. Every formal entry has valid `source_id` + verbatim evidence.
3. Zero silent deletions in C03.

## Round 4 C01/C02/C03 Decision Matrix
- **C01 (Library Reuse & Zero Fabrication)**: Match against `resources/existing-library.json` first; never invent unverified translations.
- **C02 (Cross-Source Conflict Resolution)**: Rank conflicting candidates by `resources/provenance.json` `authority_ranking` and record the winning source ID.
- **C03 (Missing Evidence Deferral)**: Any term without Tier 1-3 evidence MUST be routed to `pending-verification.json` with explicit reason.
