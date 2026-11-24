# E11b diagnostic: response share against stimulus specificity of the familiarity drop

Built by `scripts/e11b_backward_solve.py`, before any E11b run. Background seed 410, lists 0 to 3, closer lures C1 to C5; E11's anchored module with the threshold set so that a share s of cells respond to each picture with initial weights; familiarity cells' drop 44% at an immediate repeat. Loss: 1 − familiarity cells' summed rate after study / with initial weights. Extra loss of repeats over foils by study quartile, first-studied first. The grid is a diagnostic, not a run setting.

| s | η | grand mean drop | foil loss | repeat loss | closer-lure loss | repeats' extra loss by quartile | P3 repeat shift (foil sd) | P3 lure shift | P3 p(old \| lure) at 3% foils | P3 p(old \| repeat) |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.005 | 1.121 | 0.111 | 0.363 | 0.656 | 0.452 | +0.321, +0.292, +0.278, +0.280 | 1.16 | 0.31 | 0.052 | 0.242 |
| 0.01 | 1.184 | 0.111 | 0.442 | 0.698 | 0.526 | +0.286, +0.257, +0.241, +0.243 | 1.35 | 0.42 | 0.062 | 0.348 |
| 0.02 | 1.266 | 0.110 | 0.528 | 0.748 | 0.613 | +0.251, +0.221, +0.202, +0.207 | 1.38 | 0.53 | 0.083 | 0.371 |
| 0.05 | 1.408 | 0.110 | 0.653 | 0.819 | 0.730 | +0.195, +0.169, +0.147, +0.155 | 1.16 | 0.56 | 0.107 | 0.352 |
| 0.1 | 1.553 | 0.110 | 0.747 | 0.872 | 0.813 | +0.150, +0.127, +0.110, +0.113 | 0.96 | 0.54 | 0.127 | 0.359 |
| 0.2 | 1.749 | 0.110 | 0.833 | 0.919 | 0.885 | +0.107, +0.088, +0.076, +0.076 | 0.77 | 0.50 | 0.150 | 0.367 |
| 0.4 | 2.055 | 0.110 | 0.901 | 0.954 | 0.939 | +0.068, +0.054, +0.047, +0.045 | 0.59 | 0.45 | 0.140 | 0.297 |
