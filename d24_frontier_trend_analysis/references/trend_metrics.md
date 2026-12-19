# Frontier & Trend Metrics Specification (challenge-073af7d3)
- **Smoothed Burst Ratio**: `(late_count + 0.5) / (early_count + 0.5)` avoids division-by-zero on brand-new terms.
- **Stage Thresholds**: `>= 1.5` Emerging | `0.67–1.5` Steady | `<= 0.67` Declining/Saturated.
- **Co-Occurrence**: Undirected keyword pair frequencies identifying emerging cross-method frontiers.
