# 实验参数约束优化 — Domain Rules (`challenge-ec02b694`)

## 1. Search Strategy Selection Matrix
| Domain Size | Budget Tightness | Recommended Strategy | Stopping Criterion |
|---|---|---|---|
| <= 12 points | Any | Full Grid / Exhaustive | All feasible points evaluated |
| 13–60 points | Moderate | Two-Stage Screening | Top-k stabilizes within 2 rounds |
| > 60 points | Tight | Sequential / Bayesian | Improvement < 1% or budget exhausted |

## 2. Pareto Dominance
Candidate A dominates B iff `A.cost <= B.cost`, `A.hours <= B.hours`, `A.response >= B.response`, with at least one strict inequality.
