# E11c diagnostic: input overlap against the specificity of one-viewing depression

Built by `scripts/e11c_overlap_solve.py`. Background seed 410, lists 0 to 3, closer lures C1 to C5; E11b's module at s = 0.20, familiarity cells' drop 0.44 at an immediate repeat. Overlap lowered by E10's permutation control, keyed by character (share k of each code kept in place); a control, not a model of TE. Overlap score: E10's Arc similarity score over active units, pairs of study drawings. Loss: 1 − familiarity cells' summed rate after study / with initial weights. P3 at a 3% foil criterion; 1.63 foil standard deviations would give p(old | lure) 0.40.

| share kept k | overlap score | closer-lure cosine to source | foil loss after the list | repeat loss | closer-lure loss | P3 repeat shift | P3 lure shift | P3 p(old \| lure) | P3 p(old \| repeat) |
|---|---|---|---|---|---|---|---|---|---|
| 1.0 | 0.373 | 0.798 | 0.833 | 0.919 | 0.885 | 0.77 | 0.50 | 0.150 | 0.367 |
| 0.75 | 0.209 | 0.798 | 0.689 | 0.850 | 0.782 | 1.42 | 0.88 | 0.262 | 0.516 |
| 0.5 | 0.093 | 0.798 | 0.499 | 0.750 | 0.633 | 2.68 | 1.57 | 0.571 | 0.777 |
| 0.36 | 0.048 | 0.798 | 0.376 | 0.683 | 0.534 | 4.13 | 2.34 | 0.704 | 0.883 |
| 0.25 | 0.023 | 0.798 | 0.284 | 0.626 | 0.457 | 6.04 | 3.44 | 0.852 | 0.934 |
| 0.0 | 0.000 | 0.798 | 0.174 | 0.561 | 0.365 | 7.84 | 4.38 | 0.901 | 0.941 |
