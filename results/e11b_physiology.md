# E11b physiology checks: a perirhinal module with recorded response sparseness

Built by `scripts/make_e11b_table.py --physiology` from `results/e11b_physiology.json`. Background lists of seeds 400 to 409 (80 lists), no hippocampus. S1: cross-adaptation, loss of A's response after one viewing of an equally effective B over its loss after A, pooled over 25 pairs per list from initial weights; pass 0.17 to 0.47 (Sawamura, Orban and Vogels 2006). S2: repeats' extra loss over foils, last-studied quarter minus first-studied quarter; pass if positive on the mean and in at least 8 of 10 seeds (TE's direction, Meyer and Rust 2018). C1 and C2 as in E11.

| Setting | S1 ratio | S1 | S2 last minus first (seeds > 0) | S2 | C1 suppressed | C1 | C2 drop at test | C2 | new drawing's loss after the list (not recorded) |
|---|---|---|---|---|---|---|---|---|---|
| s20 | 0.348 | pass | -0.0209 (0/10) | fail | 15.5% | pass | 8.44% | pass | 0.841 |
| s24 | 0.342 | pass | -0.0199 (0/10) | fail | 17.5% | pass | 8.04% | pass | 0.861 |
| s20_d22 | 0.333 | pass | -0.0214 (0/10) | fail | 17.9% | pass | 8.49% | fail | 0.699 |

Repeats' extra loss over foils by study quarter, first-studied first:

- s20: +0.0934, +0.0824, +0.0786, +0.0725
- s24: +0.0836, +0.0732, +0.0694, +0.0637
- s20_d22: +0.0854, +0.0730, +0.0706, +0.0641

| Setting | η | δ_cell | grand mean drop at an immediate repeat | active per drawing | largest one-viewing synaptic depression |
|---|---|---|---|---|---|
| s20 | 1.881 | 44% | 10.98% | 17.4% | 54.0% |
| s24 | 1.95 | 44% | 10.98% | 20.7% | 54.0% |
| s20_d22 | 0.7977 | 22% | 5.49% | 18.3% | 54.0% |
