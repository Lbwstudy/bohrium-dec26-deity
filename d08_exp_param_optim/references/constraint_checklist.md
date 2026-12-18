# Experimenter Sign-Off & Constraint Checklist
- [ ] Every parameter checked against `[min, max]`, `step`, and `allowed_values`.
- [ ] Coupled constraints (e.g., target temp vs material max temp) explicitly evaluated.
- [ ] `total_cost` recomputed from `cost_items` and compared to `budget_limit`.
- [ ] `minimum_relaxations` provided whenever `feasible_count == 0`.
- [ ] Prospective scenario disclaimer included in `confirmation_items`.
