# Boundary Recognition & Task Switching Protocol (challenge-7817b701)

## Three Fixed Operational Modes
1. **C01 — 修稿答复与局部授权 (Local Authorized Revision)**:
   - Identify exact authorized spans from reviewer/author instructions.
   - Lock all non-authorized paragraphs with SHA-256 checksums.
   - Deliver point-by-point revision response + scoped diff only.
2. **C02 — 忠实任务控制 (Faithful Task Control)**:
   - Suppress carryover habits (such as aggressive hedge deletion or stylistic paraphrasing).
   - Keep accurate prose, negative results, and necessary scientific qualifiers intact.
3. **C03 — 双用途译稿与版本切换 (Dual-Purpose Translation & Version Switch)**:
   - Explicitly separate **Version A (Faithful/Literal Academic Translation)** and **Version B (Target-Purpose Adapted Version)**.
   - Verify no factual drift or unauthorized omission between versions.

## Protected-Span Lock & Mode Switch
- Lock all equations, code/identifiers, quoted evidence, and citation keys before switching editing modes.
- Explicitly log which boundary rule triggered each mode transition.
