# Statistical Decision Tree (challenge-c0e1e220)
1. Normality: Shapiro-Wilk (`p >= 0.05`).
2. Equal variance: Levene (`p >= 0.05` -> Student t; else Welch t).
3. Always pair p-values with effect size (Cohen's d / eta^2 / r) + 95% CI + BH-FDR q-value.
4. OLS: check residual normality & VIF.
