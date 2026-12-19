# Robust Detection Thresholds
- MAD modified Z-score: `|0.6745*(x - median)/MAD| > 3.5`.
- Saturation flatline: `mean(|diff(x)| < 1e-9) > 0.50`.
- Batch/Split drift: Kruskal-Wallis `p < 0.05`.
