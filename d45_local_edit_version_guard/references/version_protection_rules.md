# Sequential Local-Edit & Version Protection Protocol (challenge-0000dcf9)
1. Never regenerate from scratch across rounds.
2. Maintain a cumulative lock list (`L_k = L_{k-1} U {edit_{k-1}}`).
3. Run visual + pixel-diff audit after every round.
