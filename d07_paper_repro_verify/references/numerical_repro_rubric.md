# Numerical Reproducibility Verification Rubric (challenge-da62e8d4)
1. **Discretization Fidelity**: Exact match to paper scheme (stencil, quadrature, time-integrator).
2. **Grid/Time-Step Convergence**: Verify empirical order `p = log(e1/e2)/log(h1/h2)` across >= 3 meshes.
3. **Norm & Conservation Checks**: Report `L1`, `L2`, `Linf` norms and physical invariant drift.
4. **Honest Delta Reporting**: Side-by-side `paper_reported` vs `reproduced` with relative error.
