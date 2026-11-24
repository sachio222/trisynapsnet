# E11 diagnostic: the familiarity drop and combination people's false "old" answers would need

Built by `scripts/e11_backward_solve.py` before any scored run. Part (a): the anchored module (33,945 cells, 25% familiarity cells, 710 inputs) on background lists of seeds 400 and 401 (16 lists, closer lures C1 to C5), at a grid of familiarity-cell drops; the grid is a diagnostic and none of its values is a run setting. Criterion: familiarity alone calls 3% of the same lists' foils old. Part (b): E10's hippocampus (`cand_p0.30`, R1, E10's thresholds) on its background lists, seeds 0 to 9, closer lures.

Under equal-variance signal detection, p(old | lure) 0.40 at p(old | foil) 0.03 needs the lure mean 1.63 foil standard deviations above the foil mean.

## (a) p(old | lure) from familiarity alone at p(old | foil) 0.03

| delta_cell | grand mean drop | eta | largest one-viewing synaptic depression | P1 | P2 | P3 | P2 lure shift (foil sd) | P2 repeat shift (foil sd) |
|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.027 | 0.5361 | 0.540 | 0.087 | 0.141 | 0.055 | 0.62 | 0.25 |
| 0.22 | 0.055 | 1.115 | 0.540 | 0.087 | 0.111 | 0.063 | 0.57 | 0.42 |
| 0.33 | 0.082 | 1.771 | 0.540 | 0.086 | 0.106 | 0.074 | 0.54 | 0.53 |
| 0.44 | 0.110 | 2.521 | 0.540 | 0.086 | 0.109 | 0.080 | 0.52 | 0.59 |
| 0.54 | 0.135 | 3.301 | 0.540 | 0.085 | 0.116 | 0.088 | 0.51 | 0.62 |
| 0.66 | 0.164 | 4.395 | 0.540 | 0.084 | 0.134 | 0.104 | 0.50 | 0.64 |
| 0.80 | 0.199 | 6.071 | 0.540 | 0.083 | 0.154 | 0.121 | 0.49 | 0.65 |

By level C1 to C5 at delta_cell 0.44 (P1, P2, P3):

- P1: 0.048, 0.062, 0.085, 0.115, 0.117
- P2: 0.115, 0.104, 0.122, 0.116, 0.086
- P3: 0.104, 0.091, 0.082, 0.075, 0.048

Needed delta_cell for p(old | lure) 0.40:

- P1: not reached on the grid (largest 0.087)
- P2: not reached on the grid (largest 0.154)
- P3: not reached on the grid (largest 0.121)

## (b) What each combination rule needs

Hippocampus alone on background closer lures: old 0.018, similar 0.521, new 0.461; foils old 0.000, similar 0.180, new 0.820; LDI 0.341.

- Rule A (familiarity or recall): familiarity must pass 0.389 of lures and 0.030 of foils (d′ 1.60); if its passes are independent of the hippocampal answer, p(similar | lure) becomes 0.318 and LDI 0.144.
- Rule B (recall first): familiarity must pass 0.828 of the lures the hippocampus calls new (feasible), and 0.037 of the foils it calls new; p(similar | lure) stays 0.521 and LDI 0.341.
