# Stability & Determinism Guide
- Pin `np.random.default_rng(42)` for any stochastic numerical method (Monte Carlo / SDE).
- Always run float64 and check step-halving convergence.
