# Nanopublication 4-Graph RDF/TriG Specification (product-arena-09-0e8befd4)

## Mandatory 4 Named Graphs
1. **`:Head`**: Declares `a np:Nanopublication` and links `np:hasAssertion`, `np:hasProvenance`, `np:hasPublicationInfo`.
2. **`:assertion`**: Single atomic, falsifiable scientific triple (`subject predicate object`) plus scope conditions.
3. **`:provenance`**: `prov:wasDerivedFrom` (DOI/document URI), minimal sufficient verbatim evidence snippet, exact location (page/section/table), and `direct` vs `indirect` evidence grade.
4. **`:pubinfo`**: `dc:created` ISO-8601 UTC timestamp and `pav:createdBy` agent/skill identifier.

## Quality Audit Criteria ("拆得细 · 对得上 · 追得回 · 读得懂")
- **Granularity**: One falsifiable claim per nanopub; split `A increases B and inhibits C` into 2 nanopubs.
- **Evidence Sufficiency**: Verbatim snippet must directly support the predicate direction (do not reverse `A inhibits B` into `B inhibits A`).
- **Provenance Completeness**: Never fabricate missing DOI/year; record `unspecified`.
