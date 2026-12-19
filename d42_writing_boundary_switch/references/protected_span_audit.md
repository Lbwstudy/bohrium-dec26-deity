# Protected-Span Integrity Audit
- Every unauthorized span is hashed (`sha256[:16]`) before and after execution.
- `protected_spans_intact` MUST be `true` before delivery.
