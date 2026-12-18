# Statistical Decision Tree
1. Normality: Shapiro-Wilk (`p >= 0.05` -> parametric, else non-parametric).
2. Variance: Levene test (`p < 0.05` -> Welch t-test).
3. Multiple testing: Benjamini-Hochberg FDR (`fdr_q_value`).
