# E10 scored run: two evaluation candidates and the no-CA3-learning control (twenty-fifth amendment)

## Tables

Built by `scripts/make_e10_table.py` from `results/e10_*_n128_d1_{e9_ec,e9_dg1.9,cand_p0.09,cand_p0.30,cand_ctl}.json`, with the thresholds in `results/e10_candidates_calibration.json`. Evaluation lists from every evaluation drawing, seeds 300 to 309. Means over seeds ± one standard deviation; rates in percent.

None of the three arms is the protocol's main condition; `full` is, and it failed. The table script scores predictions with one arm in its main-condition slot (here `cand_p0.09`): the rows H1 to H5 and 6 to 14 labelled (cand_p0.09) below are that arm's. Predictions 8, 9, 11 and 12 are computed on that slot only, so the last section scores every prediction with each arm in it in turn.

Reproduction check on background lists: signals against E9's, largest absolute difference {"e9_ec": {"r1": 0.0, "r2": 0.0, "r3": 0.0, "r3s": 0.0}, "e9_dg1.9": {"r1": 0.0, "r2": 0.0, "r3": 0.0, "r3s": 0.0}}; thresholds {"e9_ec": 0.0, "e9_dg1.9": 0.0}; passed: True.

Gains (set on background study drawings): DG 3.19805e-05 (mean 600.0 of 600 target cells); CA3 full 0.603516 (mean 67.9 of 68, reached: True); CA3 n2 0.570312 (mean 67.9 of 68, reached: True); CA3 ko_celltypes 0.644531 (mean 68.5 of 68, reached: True); CA3 ko_ach 1.26172 (mean 69.1 of 68, reached: False); CA3 n14 0.681641 (mean 67.7 of 68, reached: True); CA3 ko_graded 0.820312 (mean 68.6 of 68, reached: True); CA3 n27 0.748047 (mean 68.0 of 68, reached: True); CA3 pp0 0.552734 (mean 67.9 of 68, reached: True); CA3 pp_f1 0.669922 (mean 67.5 of 68, reached: True).

### Predictions, scored as the protocol fixes

| Prediction | Outcome | Numbers |
|---|---|---|
| H1 (cand_p0.09) | falsified | C1 lures overlapping their studied pattern by half 0.051, foils overlapping any stored pattern by half 0.000 (difference 0.051; 10 of 10 seeds higher, p = 0.00195); by level 0.051, 0.000, 0.000, 0.000, 0.000 (falls) |
| H2 (cand_p0.09) | falsified | sustained share of the target, repeats 0.001, foils 0.001 (foils lower by 0.000; 8 of 10 seeds, p = 0.109); closer lures by level 0.001, 0.001, 0.001, 0.001, 0.001 (falls) |
| H3 (cand_p0.09) | supported | p(similar \| lure) 0.585 (people 0.476), REC 0.754 (0.786), p(old \| foil) 0.000, LDI 0.337 |
| H4 (cand_p0.09) | supported | p(old \| lure) 0.015 (people 0.403; limit 0.253) |
| H5 (cand_p0.09) | falsified | with 57% of CA1 removed, change in p(new \| repeat) +0.000, p(new \| lure) +0.031, p(old \| lure) -0.006, p(old \| foil) +0.000 |
| H1 (cand_p0.30, reported) | falsified | C1 lures overlapping their studied pattern by half 0.081, foils overlapping any stored pattern by half 0.000 (difference 0.081; 10 of 10 seeds higher, p = 0.00195); by level 0.081, 0.001, 0.000, 0.000, 0.000 (falls) |
| H2 (cand_p0.30, reported) | falsified | sustained share of the target, repeats 0.002, foils 0.001 (foils lower by 0.001; 10 of 10 seeds, p = 0.00195); closer lures by level 0.001, 0.001, 0.001, 0.001, 0.001 (falls) |
| H3 (cand_p0.30, reported) | supported | p(similar \| lure) 0.584 (people 0.476), REC 0.753 (0.786), p(old \| foil) 0.000, LDI 0.336 |
| H4 (cand_p0.30, reported) | supported | p(old \| lure) 0.014 (people 0.403; limit 0.253) |
| H5 (cand_p0.30, reported) | falsified | with 57% of CA1 removed, change in p(new \| repeat) +0.000, p(new \| lure) +0.033, p(old \| lure) -0.004, p(old \| foil) +0.000 |
| H1 (cand_ctl, reported) | falsified | C1 lures overlapping their studied pattern by half 0.025, foils overlapping any stored pattern by half 0.000 (difference 0.025; 10 of 10 seeds higher, p = 0.00195); by level 0.025, 0.000, 0.000, 0.000, 0.000 (falls) |
| H2 (cand_ctl, reported) | falsified | sustained share of the target, repeats 0.001, foils 0.001 (foils lower by -0.000; 3 of 10 seeds, p = 0.508); closer lures by level 0.001, 0.001, 0.000, 0.001, 0.000 (falls) |
| H3 (cand_ctl, reported) | supported | p(similar \| lure) 0.590 (people 0.476), REC 0.753 (0.786), p(old \| foil) 0.000, LDI 0.339 |
| H4 (cand_ctl, reported) | supported | p(old \| lure) 0.018 (people 0.403; limit 0.253) |
| H5 (cand_ctl, reported) | falsified | with 57% of CA1 removed, change in p(new \| repeat) +0.000, p(new \| lure) +0.030, p(old \| lure) -0.007, p(old \| foil) +0.000 |
| H3 (cand_p0.09, R2, reported) | falsified | p(similar \| lure) 0.196 (people 0.476), REC 0.816 (0.786), p(old \| foil) 0.013, LDI 0.032 |
| H4 (cand_p0.09, R2, reported) | supported | p(old \| lure) 0.056 (people 0.403; limit 0.253) |
| H5 (cand_p0.09, R2, reported) | falsified | with 57% of CA1 removed, change in p(new \| repeat) +0.000, p(new \| lure) +0.000, p(old \| lure) +0.000, p(old \| foil) +0.000 |
| H3 (cand_p0.09, R3, reported) | falsified | p(similar \| lure) 0.000 (people 0.476), REC 0.014 (0.786), p(old \| foil) 0.785, LDI 0.000 |
| H4 (cand_p0.09, R3, reported) | falsified | p(old \| lure) 0.918 (people 0.403; limit 0.253) |
| H5 (cand_p0.09, R3, reported) | falsified | with 57% of CA1 removed, change in p(new \| repeat) +0.000, p(new \| lure) +0.000, p(old \| lure) +0.000, p(old \| foil) +0.000 |
| H3 (cand_p0.09, R3S, reported) | falsified | p(similar \| lure) 0.000 (people 0.476), REC 0.014 (0.786), p(old \| foil) 0.798, LDI 0.000 |
| H4 (cand_p0.09, R3S, reported) | falsified | p(old \| lure) 0.982 (people 0.403; limit 0.253) |
| H5 (cand_p0.09, R3S, reported) | falsified | with 57% of CA1 removed, change in p(new \| repeat) +0.000, p(new \| lure) +0.000, p(old \| lure) +0.000, p(old \| foil) +0.000 |
| H3 (cand_p0.30, R2, reported) | falsified | p(similar \| lure) 0.237 (people 0.476), REC 0.807 (0.786), p(old \| foil) 0.005, LDI 0.061 |
| H4 (cand_p0.30, R2, reported) | supported | p(old \| lure) 0.039 (people 0.403; limit 0.253) |
| H5 (cand_p0.30, R2, reported) | falsified | with 57% of CA1 removed, change in p(new \| repeat) +0.000, p(new \| lure) +0.000, p(old \| lure) +0.000, p(old \| foil) +0.000 |
| H3 (cand_p0.30, R3, reported) | falsified | p(similar \| lure) 0.000 (people 0.476), REC 0.021 (0.786), p(old \| foil) 0.783, LDI 0.000 |
| H4 (cand_p0.30, R3, reported) | falsified | p(old \| lure) 0.961 (people 0.403; limit 0.253) |
| H5 (cand_p0.30, R3, reported) | falsified | with 57% of CA1 removed, change in p(new \| repeat) +0.000, p(new \| lure) +0.000, p(old \| lure) +0.000, p(old \| foil) +0.000 |
| H3 (cand_p0.30, R3S, reported) | falsified | p(similar \| lure) 0.000 (people 0.476), REC 0.030 (0.786), p(old \| foil) 0.795, LDI 0.000 |
| H4 (cand_p0.30, R3S, reported) | falsified | p(old \| lure) 0.991 (people 0.403; limit 0.253) |
| H5 (cand_p0.30, R3S, reported) | falsified | with 57% of CA1 removed, change in p(new \| repeat) +0.000, p(new \| lure) +0.000, p(old \| lure) +0.000, p(old \| foil) +0.000 |
| H3 (cand_ctl, R2, reported) | falsified | p(similar \| lure) 0.034 (people 0.476), REC 0.000 (0.786), p(old \| foil) 0.812, LDI 0.000 |
| H4 (cand_ctl, R2, reported) | falsified | p(old \| lure) 0.812 (people 0.403; limit 0.253) |
| H5 (cand_ctl, R2, reported) | falsified | with 57% of CA1 removed, change in p(new \| repeat) +0.000, p(new \| lure) +0.000, p(old \| lure) +0.000, p(old \| foil) +0.000 |
| H3 (cand_ctl, R3, reported) | falsified | p(similar \| lure) 0.034 (people 0.476), REC 0.000 (0.786), p(old \| foil) 0.812, LDI 0.000 |
| H4 (cand_ctl, R3, reported) | falsified | p(old \| lure) 0.812 (people 0.403; limit 0.253) |
| H5 (cand_ctl, R3, reported) | falsified | with 57% of CA1 removed, change in p(new \| repeat) +0.000, p(new \| lure) +0.000, p(old \| lure) +0.000, p(old \| foil) +0.000 |
| H3 (cand_ctl, R3S, reported) | falsified | p(similar \| lure) 0.034 (people 0.476), REC 0.000 (0.786), p(old \| foil) 0.812, LDI 0.000 |
| H4 (cand_ctl, R3S, reported) | falsified | p(old \| lure) 0.812 (people 0.403; limit 0.253) |
| H5 (cand_ctl, R3S, reported) | falsified | with 57% of CA1 removed, change in p(new \| repeat) +0.000, p(new \| lure) +0.000, p(old \| lure) +0.000, p(old \| foil) +0.000 |
| 6 (cand_p0.09) | held | smallest repeat DG overlap with its study pattern: cand_p0.09 1.000, cand_p0.30 1.000, cand_ctl 1.000 |
| 7 (cand_p0.09) | held | R1 ldi: 0.264 against E9's 0.260; R1 rec: 0.740 against E9's 0.743; R1 rates lure similar: 0.482 against E9's 0.483; R1 rates lure old: 0.044 against E9's 0.046; R2 rates foil old: 0.377 against E9's 0.379 |
| 8 (cand_p0.09) | failed | R1 LDI intact 0.337, without DG 0.097; without DG p(old \| lure) 0.000, p(similar \| lure) 0.266 |
| 9 (cand_p0.09) | failed | R1 LDI intact, 75%, 50%, 25% kept: 0.337, 0.338, 0.337, 0.339 |
| 10 (cand_p0.09) | failed | without recurrent synapses: R2, R3 and R3s are 0 for every item, and no activity is sustained, in cand_p0.09, cand_p0.30, cand_ctl |
| 11 (cand_p0.09) | held | without CA1, R1 calls every item new |
| 13 (cand_p0.09) | not run | no ko_ec_ca1 condition in this run |
| 14 (cand_p0.09) | failed | athorny cells in stored patterns and in the intact model's final states: cand_p0.09: 0.0% of stored cells athorny (24.0% of cells), athorny cells active in 0.0% of repeats' final states; cand_p0.30: 0.0% of stored cells athorny (24.0% of cells), athorny cells active in 0.0% of repeats' final states; cand_ctl: 0.0% of stored cells athorny (24.0% of cells), athorny cells active in 0.0% of repeats' final states |
| 12 (cand_p0.09) | held | R1, old = yes: d'(repeat-foil) 3.783, d'(lure-foil) 0.935, c(repeat-foil) 1.206; young adults 2.828, 1.698, 0.529 |

### Calibration on background alphabets, 128 drawings

| Condition | Readout | Arm | Criteria | θ_old | θ_new | Room for similar |
|---|---|---|---|---|---|---|
| e9_ec | R1 (CA1 comparator) | Intact | young adults | 0.9449 (tie share 0.440) | 0.5807 (tie share 0.400) | yes |
| e9_ec | R1 (CA1 comparator) | No CA3 recurrent connections | young adults | 0.7847 (tie share 0.440) | 0.6321 (tie share 0.700) | yes |
| e9_ec | R1 (CA1 comparator) | No CA3 (EC to CA1 only) | young adults | 0.9450 (tie share 0.440) | 0.7198 (tie share 0.400) | yes |
| e9_ec | R1 (CA1 comparator) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| e9_ec | R1 (CA1 comparator) | No DG | young adults | 0.6208 (tie share 0.440) | 0.6252 (tie share 0.400) | no |
| e9_ec | R1 (CA1 comparator) | Perforant path, 75% kept | young adults | 0.9449 (tie share 0.440) | 0.5738 (tie share 0.400) | yes |
| e9_ec | R1 (CA1 comparator) | Perforant path, 50% kept | young adults | 0.9448 (tie share 0.440) | 0.5652 (tie share 0.400) | yes |
| e9_ec | R1 (CA1 comparator) | Perforant path, 25% kept | young adults | 0.9408 (tie share 0.440) | 0.5451 (tie share 0.400) | yes |
| e9_ec | R1 (CA1 comparator) | Intact | adults 60 to 74 | 0.9438 (tie share 0.640) | 0.5467 (tie share 0.080) | yes |
| e9_ec | R1 (CA1 comparator) | Perforant path, 75% kept | adults 60 to 74 | 0.9437 (tie share 0.640) | 0.5434 (tie share 0.540) | yes |
| e9_ec | R1 (CA1 comparator) | Perforant path, 50% kept | adults 60 to 74 | 0.9437 (tie share 0.640) | 0.5334 (tie share 0.080) | yes |
| e9_ec | R1 (CA1 comparator) | Perforant path, 25% kept | adults 60 to 74 | 0.9389 (tie share 0.640) | 0.5124 (tie share 0.080) | yes |
| e9_ec | R2 (final-state support) | Intact | young adults | 0.2662 (tie share 0.220) | 0.2769 (tie share 0.486) | no |
| e9_ec | R2 (final-state support) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| e9_ec | R2 (final-state support) | No DG | young adults | 0.0815 (tie share 0.440) | 0.0822 (tie share 0.400) | no |
| e9_ec | R2 (final-state support) | Perforant path, 75% kept | young adults | 0.2662 (tie share 0.110) | 0.2765 (tie share 0.850) | no |
| e9_ec | R2 (final-state support) | Perforant path, 50% kept | young adults | 0.2659 (tie share 0.610) | 0.2752 (tie share 0.567) | no |
| e9_ec | R2 (final-state support) | Perforant path, 25% kept | young adults | 0.2637 (tie share 0.440) | 0.2737 (tie share 0.467) | no |
| e9_ec | R2 (final-state support) | Intact | adults 60 to 74 | 0.2657 (tie share 0.640) | 0.2727 (tie share 0.360) | no |
| e9_ec | R2 (final-state support) | Perforant path, 75% kept | adults 60 to 74 | 0.2655 (tie share 0.320) | 0.2726 (tie share 0.513) | no |
| e9_ec | R2 (final-state support) | Perforant path, 50% kept | adults 60 to 74 | 0.2652 (tie share 0.640) | 0.2710 (tie share 0.520) | no |
| e9_ec | R2 (final-state support) | Perforant path, 25% kept | adults 60 to 74 | 0.2631 (tie share 0.880) | 0.2694 (tie share 0.564) | no |
| e9_ec | R3 (starting-state familiarity) | Intact | young adults | 0.8003 (tie share 0.220) | 0.2946 (tie share 0.836) | yes |
| e9_ec | R3 (starting-state familiarity) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| e9_ec | R3 (starting-state familiarity) | No DG | young adults | 0.7300 (tie share 0.440) | 0.9008 (tie share 0.318) | no |
| e9_ec | R3 (starting-state familiarity) | Perforant path, 75% kept | young adults | 0.6023 (tie share 0.220) | 0.2766 (tie share 0.736) | yes |
| e9_ec | R3 (starting-state familiarity) | Perforant path, 50% kept | young adults | 0.3262 (tie share 0.440) | 0.2480 (tie share 0.756) | yes |
| e9_ec | R3 (starting-state familiarity) | Perforant path, 25% kept | young adults | 0.1449 (tie share 0.870) | 0.1892 (tie share 0.470) | no |
| e9_ec | R3 (starting-state familiarity) | Intact | adults 60 to 74 | 0.7858 (tie share 0.728) | 0.2871 (tie share 0.973) | yes |
| e9_ec | R3 (starting-state familiarity) | Perforant path, 75% kept | adults 60 to 74 | 0.5860 (tie share 0.213) | 0.2691 (tie share 0.474) | yes |
| e9_ec | R3 (starting-state familiarity) | Perforant path, 50% kept | adults 60 to 74 | 0.3143 (tie share 0.213) | 0.2406 (tie share 0.692) | yes |
| e9_ec | R3 (starting-state familiarity) | Perforant path, 25% kept | adults 60 to 74 | 0.1427 (tie share 0.264) | 0.1804 (tie share 0.623) | no |
| e9_ec | R3s (self-support of the starting state) | Intact | young adults | 0.2048 (tie share 0.220) | 0.0520 (tie share 0.400) | yes |
| e9_ec | R3s (self-support of the starting state) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| e9_ec | R3s (self-support of the starting state) | No DG | young adults | 0.0877 (tie share 0.720) | 0.0817 (tie share 0.400) | yes |
| e9_ec | R3s (self-support of the starting state) | Perforant path, 75% kept | young adults | 0.1466 (tie share 0.440) | 0.0501 (tie share 0.700) | yes |
| e9_ec | R3s (self-support of the starting state) | Perforant path, 50% kept | young adults | 0.0769 (tie share 0.440) | 0.0469 (tie share 0.400) | yes |
| e9_ec | R3s (self-support of the starting state) | Perforant path, 25% kept | young adults | 0.0364 (tie share 0.440) | 0.0402 (tie share 0.400) | no |
| e9_ec | R3s (self-support of the starting state) | Intact | adults 60 to 74 | 0.2017 (tie share 0.640) | 0.0510 (tie share 0.540) | yes |
| e9_ec | R3s (self-support of the starting state) | Perforant path, 75% kept | adults 60 to 74 | 0.1417 (tie share 0.640) | 0.0491 (tie share 0.040) | yes |
| e9_ec | R3s (self-support of the starting state) | Perforant path, 50% kept | adults 60 to 74 | 0.0734 (tie share 0.640) | 0.0459 (tie share 0.040) | yes |
| e9_ec | R3s (self-support of the starting state) | Perforant path, 25% kept | adults 60 to 74 | 0.0360 (tie share 0.640) | 0.0391 (tie share 0.080) | no |
| e9_dg1.9 | R1 (CA1 comparator) | Intact | young adults | 0.9449 (tie share 0.440) | 0.5997 (tie share 0.400) | yes |
| e9_dg1.9 | R1 (CA1 comparator) | No CA3 recurrent connections | young adults | 0.8153 (tie share 0.440) | 0.6381 (tie share 0.400) | yes |
| e9_dg1.9 | R1 (CA1 comparator) | No CA3 (EC to CA1 only) | young adults | 0.9450 (tie share 0.440) | 0.7198 (tie share 0.400) | yes |
| e9_dg1.9 | R1 (CA1 comparator) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| e9_dg1.9 | R1 (CA1 comparator) | No DG | young adults | 0.6208 (tie share 0.440) | 0.6252 (tie share 0.400) | no |
| e9_dg1.9 | R1 (CA1 comparator) | Perforant path, 75% kept | young adults | 0.9449 (tie share 0.440) | 0.5966 (tie share 0.400) | yes |
| e9_dg1.9 | R1 (CA1 comparator) | Perforant path, 50% kept | young adults | 0.9449 (tie share 0.440) | 0.5884 (tie share 0.400) | yes |
| e9_dg1.9 | R1 (CA1 comparator) | Perforant path, 25% kept | young adults | 0.9440 (tie share 0.440) | 0.5769 (tie share 0.400) | yes |
| e9_dg1.9 | R1 (CA1 comparator) | Intact | adults 60 to 74 | 0.9438 (tie share 0.640) | 0.5668 (tie share 0.080) | yes |
| e9_dg1.9 | R1 (CA1 comparator) | Perforant path, 75% kept | adults 60 to 74 | 0.9438 (tie share 0.640) | 0.5638 (tie share 0.080) | yes |
| e9_dg1.9 | R1 (CA1 comparator) | Perforant path, 50% kept | adults 60 to 74 | 0.9438 (tie share 0.640) | 0.5563 (tie share 0.080) | yes |
| e9_dg1.9 | R1 (CA1 comparator) | Perforant path, 25% kept | adults 60 to 74 | 0.9427 (tie share 0.640) | 0.5408 (tie share 0.080) | yes |
| e9_dg1.9 | R2 (final-state support) | Intact | young adults | 0.2663 (tie share 0.220) | 0.2779 (tie share 0.050) | no |
| e9_dg1.9 | R2 (final-state support) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| e9_dg1.9 | R2 (final-state support) | No DG | young adults | 0.0815 (tie share 0.440) | 0.0822 (tie share 0.400) | no |
| e9_dg1.9 | R2 (final-state support) | Perforant path, 75% kept | young adults | 0.2663 (tie share 0.720) | 0.2777 (tie share 0.080) | no |
| e9_dg1.9 | R2 (final-state support) | Perforant path, 50% kept | young adults | 0.2662 (tie share 0.220) | 0.2769 (tie share 0.233) | no |
| e9_dg1.9 | R2 (final-state support) | Perforant path, 25% kept | young adults | 0.2660 (tie share 0.720) | 0.2767 (tie share 0.080) | no |
| e9_dg1.9 | R2 (final-state support) | Intact | adults 60 to 74 | 0.2657 (tie share 0.880) | 0.2737 (tie share 0.040) | no |
| e9_dg1.9 | R2 (final-state support) | Perforant path, 75% kept | adults 60 to 74 | 0.2657 (tie share 0.880) | 0.2734 (tie share 0.583) | no |
| e9_dg1.9 | R2 (final-state support) | Perforant path, 50% kept | adults 60 to 74 | 0.2657 (tie share 0.640) | 0.2727 (tie share 0.635) | no |
| e9_dg1.9 | R2 (final-state support) | Perforant path, 25% kept | adults 60 to 74 | 0.2653 (tie share 0.640) | 0.2726 (tie share 0.297) | no |
| e9_dg1.9 | R3 (starting-state familiarity) | Intact | young adults | 0.8003 (tie share 0.220) | 0.2946 (tie share 0.836) | yes |
| e9_dg1.9 | R3 (starting-state familiarity) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| e9_dg1.9 | R3 (starting-state familiarity) | No DG | young adults | 0.7300 (tie share 0.440) | 0.9008 (tie share 0.318) | no |
| e9_dg1.9 | R3 (starting-state familiarity) | Perforant path, 75% kept | young adults | 0.6023 (tie share 0.220) | 0.2766 (tie share 0.736) | yes |
| e9_dg1.9 | R3 (starting-state familiarity) | Perforant path, 50% kept | young adults | 0.3262 (tie share 0.440) | 0.2480 (tie share 0.756) | yes |
| e9_dg1.9 | R3 (starting-state familiarity) | Perforant path, 25% kept | young adults | 0.1449 (tie share 0.870) | 0.1892 (tie share 0.470) | no |
| e9_dg1.9 | R3 (starting-state familiarity) | Intact | adults 60 to 74 | 0.7858 (tie share 0.728) | 0.2871 (tie share 0.973) | yes |
| e9_dg1.9 | R3 (starting-state familiarity) | Perforant path, 75% kept | adults 60 to 74 | 0.5860 (tie share 0.213) | 0.2691 (tie share 0.474) | yes |
| e9_dg1.9 | R3 (starting-state familiarity) | Perforant path, 50% kept | adults 60 to 74 | 0.3143 (tie share 0.213) | 0.2406 (tie share 0.692) | yes |
| e9_dg1.9 | R3 (starting-state familiarity) | Perforant path, 25% kept | adults 60 to 74 | 0.1427 (tie share 0.264) | 0.1804 (tie share 0.623) | no |
| e9_dg1.9 | R3s (self-support of the starting state) | Intact | young adults | 0.2048 (tie share 0.220) | 0.0520 (tie share 0.400) | yes |
| e9_dg1.9 | R3s (self-support of the starting state) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| e9_dg1.9 | R3s (self-support of the starting state) | No DG | young adults | 0.0877 (tie share 0.720) | 0.0817 (tie share 0.400) | yes |
| e9_dg1.9 | R3s (self-support of the starting state) | Perforant path, 75% kept | young adults | 0.1466 (tie share 0.440) | 0.0501 (tie share 0.700) | yes |
| e9_dg1.9 | R3s (self-support of the starting state) | Perforant path, 50% kept | young adults | 0.0769 (tie share 0.440) | 0.0469 (tie share 0.400) | yes |
| e9_dg1.9 | R3s (self-support of the starting state) | Perforant path, 25% kept | young adults | 0.0364 (tie share 0.440) | 0.0402 (tie share 0.400) | no |
| e9_dg1.9 | R3s (self-support of the starting state) | Intact | adults 60 to 74 | 0.2017 (tie share 0.640) | 0.0510 (tie share 0.540) | yes |
| e9_dg1.9 | R3s (self-support of the starting state) | Perforant path, 75% kept | adults 60 to 74 | 0.1417 (tie share 0.640) | 0.0491 (tie share 0.040) | yes |
| e9_dg1.9 | R3s (self-support of the starting state) | Perforant path, 50% kept | adults 60 to 74 | 0.0734 (tie share 0.640) | 0.0459 (tie share 0.040) | yes |
| e9_dg1.9 | R3s (self-support of the starting state) | Perforant path, 25% kept | adults 60 to 74 | 0.0360 (tie share 0.640) | 0.0391 (tie share 0.080) | no |
| cand_p0.09 | R1 (CA1 comparator) | Intact | young adults | 0.9103 (tie share 0.440) | 0.6392 (tie share 0.200) | yes |
| cand_p0.09 | R1 (CA1 comparator) | No CA3 recurrent connections | young adults | 0.9089 (tie share 0.440) | 0.6391 (tie share 0.400) | yes |
| cand_p0.09 | R1 (CA1 comparator) | No CA3 (EC to CA1 only) | young adults | 0.9445 (tie share 0.440) | 0.7197 (tie share 0.400) | yes |
| cand_p0.09 | R1 (CA1 comparator) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| cand_p0.09 | R1 (CA1 comparator) | No DG | young adults | 0.5024 (tie share 0.440) | 0.6160 (tie share 0.400) | no |
| cand_p0.09 | R1 (CA1 comparator) | Perforant path, 75% kept | young adults | 0.9104 (tie share 0.440) | 0.6390 (tie share 0.400) | yes |
| cand_p0.09 | R1 (CA1 comparator) | Perforant path, 50% kept | young adults | 0.9114 (tie share 0.440) | 0.6389 (tie share 0.400) | yes |
| cand_p0.09 | R1 (CA1 comparator) | Perforant path, 25% kept | young adults | 0.9128 (tie share 0.440) | 0.6383 (tie share 0.400) | yes |
| cand_p0.09 | R1 (CA1 comparator) | CA1, 57% of cells removed | young adults | 0.8777 (tie share 0.440) | 0.6354 (tie share 0.400) | yes |
| cand_p0.09 | R1 (CA1 comparator) | Intact | adults 60 to 74 | 0.9088 (tie share 0.640) | 0.6164 (tie share 0.080) | yes |
| cand_p0.09 | R1 (CA1 comparator) | Perforant path, 75% kept | adults 60 to 74 | 0.9085 (tie share 0.640) | 0.6159 (tie share 0.080) | yes |
| cand_p0.09 | R1 (CA1 comparator) | Perforant path, 50% kept | adults 60 to 74 | 0.9098 (tie share 0.640) | 0.6159 (tie share 0.080) | yes |
| cand_p0.09 | R1 (CA1 comparator) | Perforant path, 25% kept | adults 60 to 74 | 0.9109 (tie share 0.640) | 0.6159 (tie share 0.080) | yes |
| cand_p0.09 | R2 (final-state support) | Intact | young adults | 0.0721 (tie share 0.440) | 0.0565 (tie share 0.400) | yes |
| cand_p0.09 | R2 (final-state support) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| cand_p0.09 | R2 (final-state support) | No DG | young adults | 0.0000 (tie share 0.490) | 0.0097 (tie share 0.400) | no |
| cand_p0.09 | R2 (final-state support) | Perforant path, 75% kept | young adults | 0.0715 (tie share 0.440) | 0.0556 (tie share 0.200) | yes |
| cand_p0.09 | R2 (final-state support) | Perforant path, 50% kept | young adults | 0.0708 (tie share 0.440) | 0.0545 (tie share 0.400) | yes |
| cand_p0.09 | R2 (final-state support) | Perforant path, 25% kept | young adults | 0.0701 (tie share 0.440) | 0.0534 (tie share 0.400) | yes |
| cand_p0.09 | R2 (final-state support) | CA1, 57% of cells removed | young adults | 0.0721 (tie share 0.440) | 0.0565 (tie share 0.400) | yes |
| cand_p0.09 | R2 (final-state support) | Intact | adults 60 to 74 | 0.0715 (tie share 0.640) | 0.0533 (tie share 0.080) | yes |
| cand_p0.09 | R2 (final-state support) | Perforant path, 75% kept | adults 60 to 74 | 0.0709 (tie share 0.640) | 0.0522 (tie share 0.040) | yes |
| cand_p0.09 | R2 (final-state support) | Perforant path, 50% kept | adults 60 to 74 | 0.0701 (tie share 0.640) | 0.0514 (tie share 0.080) | yes |
| cand_p0.09 | R2 (final-state support) | Perforant path, 25% kept | adults 60 to 74 | 0.0693 (tie share 0.640) | 0.0503 (tie share 0.080) | yes |
| cand_p0.09 | R3 (starting-state familiarity) | Intact | young adults | 0.1029 (tie share 0.783) | 0.1923 (tie share 0.856) | no |
| cand_p0.09 | R3 (starting-state familiarity) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| cand_p0.09 | R3 (starting-state familiarity) | No DG | young adults | 0.3987 (tie share 0.044) | 0.5842 (tie share 0.080) | no |
| cand_p0.09 | R3 (starting-state familiarity) | Perforant path, 75% kept | young adults | 0.0897 (tie share 0.414) | 0.1905 (tie share 0.524) | no |
| cand_p0.09 | R3 (starting-state familiarity) | Perforant path, 50% kept | young adults | 0.0714 (tie share 0.659) | 0.1868 (tie share 0.240) | no |
| cand_p0.09 | R3 (starting-state familiarity) | Perforant path, 25% kept | young adults | 0.0278 (tie share 0.613) | 0.1786 (tie share 0.511) | no |
| cand_p0.09 | R3 (starting-state familiarity) | CA1, 57% of cells removed | young adults | 0.1029 (tie share 0.783) | 0.1923 (tie share 0.856) | no |
| cand_p0.09 | R3 (starting-state familiarity) | Intact | adults 60 to 74 | 0.1000 (tie share 0.085) | 0.1758 (tie share 0.263) | no |
| cand_p0.09 | R3 (starting-state familiarity) | Perforant path, 75% kept | adults 60 to 74 | 0.0889 (tie share 0.550) | 0.1714 (tie share 0.083) | no |
| cand_p0.09 | R3 (starting-state familiarity) | Perforant path, 50% kept | adults 60 to 74 | 0.0667 (tie share 0.078) | 0.1648 (tie share 0.946) | no |
| cand_p0.09 | R3 (starting-state familiarity) | Perforant path, 25% kept | adults 60 to 74 | 0.0222 (tie share 0.563) | 0.1429 (tie share 0.624) | no |
| cand_p0.09 | R3s (self-support of the starting state) | Intact | young adults | 0.0095 (tie share 0.720) | 0.0182 (tie share 0.400) | no |
| cand_p0.09 | R3s (self-support of the starting state) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| cand_p0.09 | R3s (self-support of the starting state) | No DG | young adults | 0.0289 (tie share 0.440) | 0.0448 (tie share 0.400) | no |
| cand_p0.09 | R3s (self-support of the starting state) | Perforant path, 75% kept | young adults | 0.0072 (tie share 0.604) | 0.0155 (tie share 0.400) | no |
| cand_p0.09 | R3s (self-support of the starting state) | Perforant path, 50% kept | young adults | 0.0045 (tie share 0.147) | 0.0123 (tie share 0.400) | no |
| cand_p0.09 | R3s (self-support of the starting state) | Perforant path, 25% kept | young adults | 0.0018 (tie share 0.860) | 0.0089 (tie share 0.467) | no |
| cand_p0.09 | R3s (self-support of the starting state) | CA1, 57% of cells removed | young adults | 0.0095 (tie share 0.720) | 0.0182 (tie share 0.400) | no |
| cand_p0.09 | R3s (self-support of the starting state) | Intact | adults 60 to 74 | 0.0093 (tie share 0.213) | 0.0166 (tie share 0.080) | no |
| cand_p0.09 | R3s (self-support of the starting state) | Perforant path, 75% kept | adults 60 to 74 | 0.0070 (tie share 0.640) | 0.0140 (tie share 0.040) | no |
| cand_p0.09 | R3s (self-support of the starting state) | Perforant path, 50% kept | adults 60 to 74 | 0.0044 (tie share 0.820) | 0.0110 (tie share 0.513) | no |
| cand_p0.09 | R3s (self-support of the starting state) | Perforant path, 25% kept | adults 60 to 74 | 0.0016 (tie share 0.640) | 0.0076 (tie share 0.011) | no |
| cand_p0.30 | R1 (CA1 comparator) | Intact | young adults | 0.9143 (tie share 0.440) | 0.6396 (tie share 0.400) | yes |
| cand_p0.30 | R1 (CA1 comparator) | No CA3 recurrent connections | young adults | 0.9094 (tie share 0.440) | 0.6387 (tie share 0.400) | yes |
| cand_p0.30 | R1 (CA1 comparator) | No CA3 (EC to CA1 only) | young adults | 0.9446 (tie share 0.440) | 0.7197 (tie share 0.400) | yes |
| cand_p0.30 | R1 (CA1 comparator) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| cand_p0.30 | R1 (CA1 comparator) | No DG | young adults | 0.5171 (tie share 0.440) | 0.6171 (tie share 0.400) | no |
| cand_p0.30 | R1 (CA1 comparator) | Perforant path, 75% kept | young adults | 0.9144 (tie share 0.440) | 0.6395 (tie share 0.400) | yes |
| cand_p0.30 | R1 (CA1 comparator) | Perforant path, 50% kept | young adults | 0.9146 (tie share 0.720) | 0.6394 (tie share 0.400) | yes |
| cand_p0.30 | R1 (CA1 comparator) | Perforant path, 25% kept | young adults | 0.9152 (tie share 0.440) | 0.6380 (tie share 0.400) | yes |
| cand_p0.30 | R1 (CA1 comparator) | CA1, 57% of cells removed | young adults | 0.8803 (tie share 0.440) | 0.6351 (tie share 0.400) | yes |
| cand_p0.30 | R1 (CA1 comparator) | Intact | adults 60 to 74 | 0.9126 (tie share 0.640) | 0.6154 (tie share 0.080) | yes |
| cand_p0.30 | R1 (CA1 comparator) | Perforant path, 75% kept | adults 60 to 74 | 0.9130 (tie share 0.640) | 0.6154 (tie share 0.080) | yes |
| cand_p0.30 | R1 (CA1 comparator) | Perforant path, 50% kept | adults 60 to 74 | 0.9128 (tie share 0.640) | 0.6158 (tie share 0.080) | yes |
| cand_p0.30 | R1 (CA1 comparator) | Perforant path, 25% kept | adults 60 to 74 | 0.9135 (tie share 0.640) | 0.6145 (tie share 0.080) | yes |
| cand_p0.30 | R2 (final-state support) | Intact | young adults | 0.0791 (tie share 0.440) | 0.0591 (tie share 0.400) | yes |
| cand_p0.30 | R2 (final-state support) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| cand_p0.30 | R2 (final-state support) | No DG | young adults | 0.0000 (tie share 0.388) | 0.0078 (tie share 0.400) | no |
| cand_p0.30 | R2 (final-state support) | Perforant path, 75% kept | young adults | 0.0782 (tie share 0.440) | 0.0578 (tie share 0.400) | yes |
| cand_p0.30 | R2 (final-state support) | Perforant path, 50% kept | young adults | 0.0768 (tie share 0.440) | 0.0563 (tie share 0.400) | yes |
| cand_p0.30 | R2 (final-state support) | Perforant path, 25% kept | young adults | 0.0754 (tie share 0.440) | 0.0549 (tie share 0.400) | yes |
| cand_p0.30 | R2 (final-state support) | CA1, 57% of cells removed | young adults | 0.0791 (tie share 0.440) | 0.0591 (tie share 0.400) | yes |
| cand_p0.30 | R2 (final-state support) | Intact | adults 60 to 74 | 0.0784 (tie share 0.820) | 0.0561 (tie share 0.080) | yes |
| cand_p0.30 | R2 (final-state support) | Perforant path, 75% kept | adults 60 to 74 | 0.0776 (tie share 0.640) | 0.0548 (tie share 0.080) | yes |
| cand_p0.30 | R2 (final-state support) | Perforant path, 50% kept | adults 60 to 74 | 0.0759 (tie share 0.640) | 0.0533 (tie share 0.080) | yes |
| cand_p0.30 | R2 (final-state support) | Perforant path, 25% kept | adults 60 to 74 | 0.0747 (tie share 0.640) | 0.0519 (tie share 0.040) | yes |
| cand_p0.30 | R3 (starting-state familiarity) | Intact | young adults | 0.1750 (tie share 0.413) | 0.2967 (tie share 0.300) | no |
| cand_p0.30 | R3 (starting-state familiarity) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| cand_p0.30 | R3 (starting-state familiarity) | No DG | young adults | 0.5294 (tie share 0.497) | 0.7251 (tie share 0.582) | no |
| cand_p0.30 | R3 (starting-state familiarity) | Perforant path, 75% kept | young adults | 0.1544 (tie share 0.572) | 0.2879 (tie share 0.776) | no |
| cand_p0.30 | R3 (starting-state familiarity) | Perforant path, 50% kept | young adults | 0.1319 (tie share 0.026) | 0.2857 (tie share 0.668) | no |
| cand_p0.30 | R3 (starting-state familiarity) | Perforant path, 25% kept | young adults | 0.0727 (tie share 0.450) | 0.2667 (tie share 0.612) | no |
| cand_p0.30 | R3 (starting-state familiarity) | CA1, 57% of cells removed | young adults | 0.1750 (tie share 0.413) | 0.2967 (tie share 0.300) | no |
| cand_p0.30 | R3 (starting-state familiarity) | Intact | adults 60 to 74 | 0.1700 (tie share 0.820) | 0.2749 (tie share 0.577) | no |
| cand_p0.30 | R3 (starting-state familiarity) | Perforant path, 75% kept | adults 60 to 74 | 0.1538 (tie share 0.692) | 0.2647 (tie share 0.942) | no |
| cand_p0.30 | R3 (starting-state familiarity) | Perforant path, 50% kept | adults 60 to 74 | 0.1273 (tie share 0.297) | 0.2545 (tie share 0.142) | no |
| cand_p0.30 | R3 (starting-state familiarity) | Perforant path, 25% kept | adults 60 to 74 | 0.0714 (tie share 0.370) | 0.2222 (tie share 0.864) | no |
| cand_p0.30 | R3s (self-support of the starting state) | Intact | young adults | 0.0108 (tie share 0.440) | 0.0188 (tie share 0.400) | no |
| cand_p0.30 | R3s (self-support of the starting state) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| cand_p0.30 | R3s (self-support of the starting state) | No DG | young adults | 0.0254 (tie share 0.440) | 0.0377 (tie share 0.400) | no |
| cand_p0.30 | R3s (self-support of the starting state) | Perforant path, 75% kept | young adults | 0.0082 (tie share 0.720) | 0.0159 (tie share 0.400) | no |
| cand_p0.30 | R3s (self-support of the starting state) | Perforant path, 50% kept | young adults | 0.0055 (tie share 0.720) | 0.0125 (tie share 0.480) | no |
| cand_p0.30 | R3s (self-support of the starting state) | Perforant path, 25% kept | young adults | 0.0026 (tie share 0.220) | 0.0086 (tie share 0.700) | no |
| cand_p0.30 | R3s (self-support of the starting state) | CA1, 57% of cells removed | young adults | 0.0108 (tie share 0.440) | 0.0188 (tie share 0.400) | no |
| cand_p0.30 | R3s (self-support of the starting state) | Intact | adults 60 to 74 | 0.0106 (tie share 0.640) | 0.0175 (tie share 0.080) | no |
| cand_p0.30 | R3s (self-support of the starting state) | Perforant path, 75% kept | adults 60 to 74 | 0.0081 (tie share 0.640) | 0.0146 (tie share 0.080) | no |
| cand_p0.30 | R3s (self-support of the starting state) | Perforant path, 50% kept | adults 60 to 74 | 0.0054 (tie share 0.320) | 0.0114 (tie share 0.080) | no |
| cand_p0.30 | R3s (self-support of the starting state) | Perforant path, 25% kept | adults 60 to 74 | 0.0025 (tie share 0.320) | 0.0075 (tie share 0.080) | no |
| cand_ctl | R1 (CA1 comparator) | Intact | young adults | 0.9111 (tie share 0.440) | 0.6387 (tie share 0.400) | yes |
| cand_ctl | R1 (CA1 comparator) | No CA3 recurrent connections | young adults | 0.9114 (tie share 0.440) | 0.6364 (tie share 0.400) | yes |
| cand_ctl | R1 (CA1 comparator) | No CA3 (EC to CA1 only) | young adults | 0.9446 (tie share 0.440) | 0.7198 (tie share 0.400) | yes |
| cand_ctl | R1 (CA1 comparator) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| cand_ctl | R1 (CA1 comparator) | No DG | young adults | 0.0000 (tie share 0.657) | 0.5534 (tie share 0.400) | no |
| cand_ctl | R1 (CA1 comparator) | Perforant path, 75% kept | young adults | 0.9109 (tie share 0.440) | 0.6382 (tie share 0.400) | yes |
| cand_ctl | R1 (CA1 comparator) | Perforant path, 50% kept | young adults | 0.9101 (tie share 0.440) | 0.6385 (tie share 0.400) | yes |
| cand_ctl | R1 (CA1 comparator) | Perforant path, 25% kept | young adults | 0.9110 (tie share 0.440) | 0.6377 (tie share 0.400) | yes |
| cand_ctl | R1 (CA1 comparator) | CA1, 57% of cells removed | young adults | 0.8789 (tie share 0.440) | 0.6334 (tie share 0.400) | yes |
| cand_ctl | R1 (CA1 comparator) | Intact | adults 60 to 74 | 0.9095 (tie share 0.640) | 0.6153 (tie share 0.080) | yes |
| cand_ctl | R1 (CA1 comparator) | Perforant path, 75% kept | adults 60 to 74 | 0.9095 (tie share 0.640) | 0.6149 (tie share 0.080) | yes |
| cand_ctl | R1 (CA1 comparator) | Perforant path, 50% kept | adults 60 to 74 | 0.9083 (tie share 0.640) | 0.6146 (tie share 0.080) | yes |
| cand_ctl | R1 (CA1 comparator) | Perforant path, 25% kept | adults 60 to 74 | 0.9094 (tie share 0.640) | 0.6150 (tie share 0.080) | yes |
| cand_ctl | R2 (final-state support) | Intact | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R2 (final-state support) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| cand_ctl | R2 (final-state support) | No DG | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R2 (final-state support) | Perforant path, 75% kept | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R2 (final-state support) | Perforant path, 50% kept | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R2 (final-state support) | Perforant path, 25% kept | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R2 (final-state support) | CA1, 57% of cells removed | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R2 (final-state support) | Intact | adults 60 to 74 | 0.0000 (tie share 0.822) | 0.0000 (tie share 0.734) | yes |
| cand_ctl | R2 (final-state support) | Perforant path, 75% kept | adults 60 to 74 | 0.0000 (tie share 0.822) | 0.0000 (tie share 0.734) | yes |
| cand_ctl | R2 (final-state support) | Perforant path, 50% kept | adults 60 to 74 | 0.0000 (tie share 0.822) | 0.0000 (tie share 0.734) | yes |
| cand_ctl | R2 (final-state support) | Perforant path, 25% kept | adults 60 to 74 | 0.0000 (tie share 0.822) | 0.0000 (tie share 0.734) | yes |
| cand_ctl | R3 (starting-state familiarity) | Intact | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R3 (starting-state familiarity) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| cand_ctl | R3 (starting-state familiarity) | No DG | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R3 (starting-state familiarity) | Perforant path, 75% kept | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R3 (starting-state familiarity) | Perforant path, 50% kept | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R3 (starting-state familiarity) | Perforant path, 25% kept | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R3 (starting-state familiarity) | CA1, 57% of cells removed | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R3 (starting-state familiarity) | Intact | adults 60 to 74 | 0.0000 (tie share 0.822) | 0.0000 (tie share 0.734) | yes |
| cand_ctl | R3 (starting-state familiarity) | Perforant path, 75% kept | adults 60 to 74 | 0.0000 (tie share 0.822) | 0.0000 (tie share 0.734) | yes |
| cand_ctl | R3 (starting-state familiarity) | Perforant path, 50% kept | adults 60 to 74 | 0.0000 (tie share 0.822) | 0.0000 (tie share 0.734) | yes |
| cand_ctl | R3 (starting-state familiarity) | Perforant path, 25% kept | adults 60 to 74 | 0.0000 (tie share 0.822) | 0.0000 (tie share 0.734) | yes |
| cand_ctl | R3s (self-support of the starting state) | Intact | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R3s (self-support of the starting state) | Vision code alone (baseline) | young adults | 1.0000 (tie share 0.529) | 0.6253 (tie share 0.400) | yes |
| cand_ctl | R3s (self-support of the starting state) | No DG | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R3s (self-support of the starting state) | Perforant path, 75% kept | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R3s (self-support of the starting state) | Perforant path, 50% kept | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R3s (self-support of the starting state) | Perforant path, 25% kept | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R3s (self-support of the starting state) | CA1, 57% of cells removed | young adults | 0.0000 (tie share 0.812) | 0.0000 (tie share 0.820) | yes |
| cand_ctl | R3s (self-support of the starting state) | Intact | adults 60 to 74 | 0.0000 (tie share 0.822) | 0.0000 (tie share 0.734) | yes |
| cand_ctl | R3s (self-support of the starting state) | Perforant path, 75% kept | adults 60 to 74 | 0.0000 (tie share 0.822) | 0.0000 (tie share 0.734) | yes |
| cand_ctl | R3s (self-support of the starting state) | Perforant path, 50% kept | adults 60 to 74 | 0.0000 (tie share 0.822) | 0.0000 (tie share 0.734) | yes |
| cand_ctl | R3s (self-support of the starting state) | Perforant path, 25% kept | adults 60 to 74 | 0.0000 (tie share 0.822) | 0.0000 (tie share 0.734) | yes |

### CA3, intact model (logged, never used to decide)

| Quantity | cand_p0.09 | cand_p0.30 | cand_ctl |
|---|---|---|---|
| closer lures C1 overlapping their studied pattern by half | 0.051 | 0.081 | 0.025 |
| closer lures C2 overlapping their studied pattern by half | 0.000 | 0.001 | 0.000 |
| closer lures C3 overlapping their studied pattern by half | 0.000 | 0.000 | 0.000 |
| closer lures C4 overlapping their studied pattern by half | 0.000 | 0.000 | 0.000 |
| closer lures C5 overlapping their studied pattern by half | 0.000 | 0.000 | 0.000 |
| repeats overlapping any stored pattern by half | 0.629 | 0.812 | 0.400 |
| other-drawer lures overlapping any stored pattern by half | 0.000 | 0.000 | 0.000 |
| foils overlapping any stored pattern by half | 0.000 | 0.000 | 0.000 |
| repeats overlapping their own pattern by half | 0.629 | 0.812 | 0.400 |
| sustained share of target, repeats | 0.001 | 0.002 | 0.001 |
| sustained share of target, closer lures | 0.001 | 0.001 | 0.001 |
| sustained share of target, other-drawer lures | 0.001 | 0.001 | 0.001 |
| sustained share of target, foils | 0.001 | 0.001 | 0.001 |
| sustained share of target, closer lures C1 | 0.001 | 0.001 | 0.001 |
| sustained share of target, closer lures C2 | 0.001 | 0.001 | 0.001 |
| sustained share of target, closer lures C3 | 0.001 | 0.001 | 0.000 |
| sustained share of target, closer lures C4 | 0.001 | 0.001 | 0.001 |
| sustained share of target, closer lures C5 | 0.001 | 0.001 | 0.000 |
| starting cells, repeats | 14.947 | 16.255 | 14.146 |
| final cells under input, repeats | 64.661 | 66.078 | 64.411 |
| silent under input, repeats | 0.000 | 0.000 | 0.000 |
| starting cells, closer lures | 21.126 | 22.684 | 21.403 |
| final cells under input, closer lures | 56.104 | 57.042 | 56.572 |
| silent under input, closer lures | 0.000 | 0.000 | 0.000 |
| starting cells, other-drawer lures | 15.049 | 16.306 | 14.177 |
| final cells under input, other-drawer lures | 63.650 | 64.021 | 64.508 |
| silent under input, other-drawer lures | 0.000 | 0.000 | 0.000 |
| starting cells, foils | 14.978 | 16.252 | 14.179 |
| final cells under input, foils | 63.779 | 64.062 | 64.593 |
| silent under input, foils | 0.000 | 0.000 | 0.000 |
| repeats on their own pattern exactly | 0.000 | 0.000 | 0.000 |
| foils on a stored pattern exactly | 0.000 | 0.000 | 0.000 |
| rounds, repeats | 27.521 | 27.540 | 27.569 |
| rounds, closer lures | 27.534 | 27.572 | 27.543 |
| rounds, foils | 27.540 | 27.574 | 27.579 |
| items without a fixed point under input | 1.000 | 1.000 | 1.000 |
| items alternating under input | 0.000 | 0.000 | 0.000 |
| items without a fixed point after withdrawal | 0.057 | 0.071 | 0.045 |
| final state's share in DG's own pattern, repeats | 0.601 | 0.597 | 0.596 |
| final state's share in DG's own pattern, closer lures | 0.606 | 0.587 | 0.619 |
| final state's share in DG's own pattern, foils | 0.590 | 0.581 | 0.595 |
| athorny cells active under input, any item | 0.000 | 0.000 | 0.000 |

### DG (logged)

| Quantity | cand_p0.09 | cand_p0.30 | cand_ctl |
|---|---|---|---|
| repeats | 1.000 | 1.000 | 1.000 |
| closer lures | 0.507 | 0.507 | 0.507 |
| other-drawer lures | 0.212 | 0.212 | 0.212 |
| repeats studied 1 to 16 | 1.000 | 1.000 | 1.000 |
| repeats studied 17 to 32 | 1.000 | 1.000 | 1.000 |
| repeats studied 33 to 48 | 1.000 | 1.000 | 1.000 |
| repeats studied 49 to 64 | 1.000 | 1.000 | 1.000 |
| repeats studied 65 to 80 | 1.000 | 1.000 | 1.000 |
| repeats studied 81 to 96 | 1.000 | 1.000 | 1.000 |
| repeats studied 97 to 112 | 1.000 | 1.000 | 1.000 |
| repeats studied 113 to 128 | 1.000 | 1.000 | 1.000 |
| smallest repeat overlap | 1.000 | 1.000 | 1.000 |
| DG cells at test | 510.711 | 510.711 | 510.711 |
| study dg_cells_mean | 572.081 | 572.081 | 572.081 |
| study stored_cells_mean | 66.902 | 66.688 | 66.606 |
| study stored_cells_min | 48.587 | 48.425 | 48.425 |
| study stored_cells_max | 94.800 | 94.287 | 94.562 |
| study stored_empty | 0.000 | 0.000 | 0.000 |
| study drawings above DG saturation | 7.000 | 7.000 | 7.000 |
| study athorny cells | 816.000 | 816.000 | 816.000 |
| study stored athorny cells | 0.000 | 0.000 | 0.000 |
| study stored cells | 685074.000 | 682885.000 | 682048.000 |
| study athorny share of stored cells | 0.000 | 0.000 | 0.000 |
| study athorny share of cells | 0.240 | 0.240 | 0.240 |

## E9's EC-on control (reproduction)

### e9_ec, R1 (CA1 comparator), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.126 ± 0.018 | 0.740 ± 0.018 | 0.000 ± 0.000 | 0.337 ± 0.020 | 0.241 ± 0.022 | 0.140 ± 0.059 | 0.019 ± 0.042 | -0.088 ± 0.046 |
| No CA3 recurrent connections | 0.041 ± 0.028 | 0.133 ± 0.018 | 0.000 ± 0.000 | 0.171 ± 0.070 | 0.142 ± 0.057 | 0.079 ± 0.061 | -0.024 ± 0.036 | -0.157 ± 0.066 |
| No CA3 (EC to CA1 only) | 0.060 ± 0.023 | 0.743 ± 0.018 | 0.000 ± 0.000 | 0.167 ± 0.020 | 0.137 ± 0.031 | 0.093 ± 0.030 | 0.015 ± 0.050 | -0.102 ± 0.043 |
| No DG | 0.015 ± 0.034 | 0.274 ± 0.025 | 0.000 ± 0.000 | 0.140 ± 0.054 | 0.118 ± 0.060 | 0.040 ± 0.040 | -0.050 ± 0.047 | -0.169 ± 0.068 |
| Perforant path, 75% kept | 0.123 ± 0.018 | 0.739 ± 0.019 | 0.000 ± 0.000 | 0.300 ± 0.053 | 0.218 ± 0.041 | 0.152 ± 0.061 | 0.033 ± 0.036 | -0.071 ± 0.043 |
| Perforant path, 50% kept | 0.108 ± 0.030 | 0.737 ± 0.019 | 0.000 ± 0.000 | 0.266 ± 0.047 | 0.205 ± 0.056 | 0.123 ± 0.060 | 0.029 ± 0.030 | -0.068 ± 0.057 |
| Perforant path, 25% kept | 0.057 ± 0.025 | 0.707 ± 0.017 | 0.000 ± 0.000 | 0.161 ± 0.051 | 0.115 ± 0.026 | 0.075 ± 0.039 | -0.001 ± 0.041 | -0.058 ± 0.040 |
| No CA1 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 74.0 ± 1.8 | 25.8 ± 1.9 | 0.2 ± 0.1 | 0.0 ± 0.0 | 34.3 ± 1.8 | 65.7 ± 1.8 | 0.0 ± 0.0 | 21.7 ± 1.4 | 78.3 ± 1.4 |
| No CA3 recurrent connections | 13.3 ± 1.8 | 84.4 ± 1.9 | 2.3 ± 0.8 | 0.0 ± 0.0 | 55.2 ± 2.4 | 44.8 ± 2.4 | 0.0 ± 0.0 | 51.1 ± 2.5 | 48.9 ± 2.5 |
| No CA3 (EC to CA1 only) | 74.3 ± 1.8 | 25.7 ± 1.8 | 0.0 ± 0.0 | 0.0 ± 0.0 | 88.6 ± 1.1 | 11.4 ± 1.1 | 0.0 ± 0.0 | 82.6 ± 2.1 | 17.4 ± 2.1 |
| No DG | 27.4 ± 2.5 | 59.5 ± 3.2 | 13.2 ± 2.0 | 0.0 ± 0.0 | 47.0 ± 2.4 | 53.0 ± 2.4 | 0.0 ± 0.0 | 45.5 ± 2.4 | 54.5 ± 2.4 |
| Perforant path, 75% kept | 73.9 ± 1.9 | 25.7 ± 1.8 | 0.3 ± 0.2 | 0.0 ± 0.0 | 32.5 ± 2.2 | 67.5 ± 2.2 | 0.0 ± 0.0 | 20.2 ± 1.5 | 79.8 ± 1.5 |
| Perforant path, 50% kept | 73.7 ± 1.9 | 25.0 ± 1.9 | 1.3 ± 0.7 | 0.0 ± 0.0 | 29.4 ± 1.7 | 70.6 ± 1.7 | 0.0 ± 0.0 | 18.5 ± 2.1 | 81.5 ± 2.1 |
| Perforant path, 25% kept | 70.7 ± 1.7 | 21.6 ± 1.8 | 7.7 ± 1.4 | 0.0 ± 0.0 | 21.5 ± 1.2 | 78.5 ± 1.2 | 0.0 ± 0.0 | 15.8 ± 2.0 | 84.2 ± 2.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 55.4 ± 2.5 | 45.8 ± 3.1 | 35.7 ± 5.0 | 23.6 ± 4.6 | 12.9 ± 4.3 |
| No CA3 recurrent connections | 68.2 ± 7.4 | 65.3 ± 4.7 | 59.0 ± 5.8 | 48.7 ± 4.6 | 35.4 ± 5.5 |
| No CA3 (EC to CA1 only) | 99.4 ± 0.9 | 96.3 ± 1.3 | 91.9 ± 3.4 | 84.1 ± 4.6 | 72.4 ± 3.5 |
| No DG | 59.6 ± 6.4 | 57.4 ± 4.7 | 49.5 ± 2.4 | 40.5 ± 4.6 | 28.6 ± 5.4 |
| Perforant path, 75% kept | 50.2 ± 6.2 | 42.1 ± 4.4 | 35.4 ± 5.8 | 23.5 ± 4.2 | 13.1 ± 4.0 |
| Perforant path, 50% kept | 45.1 ± 5.1 | 39.0 ± 4.1 | 30.8 ± 5.3 | 21.4 ± 1.8 | 11.7 ± 4.8 |
| Perforant path, 25% kept | 31.9 ± 4.7 | 27.3 ± 2.4 | 23.3 ± 3.3 | 15.7 ± 3.0 | 10.0 ± 3.4 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.741 ± 0.057 | 1.227 ± 0.029 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.741 ± 0.057 | 1.227 ± 0.029 | 3.607 ± 0.208 | -1.021 ± 0.102 | 0.377 ± 0.052 | 0.594 ± 0.040 | 3.229 ± 0.196 | -1.210 ± 0.108 | 0.998 ± 0.001 | 0.591 ± 0.009 | 0.998 ± 0.001 |
| No CA3 recurrent connections | 1.987 ± 0.081 | 2.104 ± 0.040 | 0.000 ± 0.000 | 3.098 ± 0.000 | 1.987 ± 0.081 | 2.104 ± 0.040 | 1.968 ± 0.167 | -1.012 ± 0.074 | 0.104 ± 0.071 | -0.079 ± 0.050 | 1.865 ± 0.170 | -1.063 ± 0.072 | 0.967 ± 0.005 | 0.536 ± 0.019 | 0.964 ± 0.006 |
| No CA3 (EC to CA1 only) | 3.749 ± 0.055 | 1.224 ± 0.027 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.749 ± 0.055 | 1.224 ± 0.027 | 2.157 ± 0.087 | -2.019 ± 0.044 | 0.263 ± 0.098 | -1.072 ± 0.055 | 1.894 ± 0.057 | -2.151 ± 0.029 | 1.000 ± 0.000 | 0.570 ± 0.017 | 1.000 ± 0.000 |
| No DG | 2.496 ± 0.074 | 1.850 ± 0.037 | 0.000 ± 0.000 | 3.098 ± 0.000 | 2.496 ± 0.074 | 1.850 ± 0.037 | 1.232 ± 0.132 | -0.504 ± 0.043 | 0.037 ± 0.085 | 0.094 ± 0.043 | 1.195 ± 0.116 | -0.522 ± 0.052 | 0.859 ± 0.018 | 0.512 ± 0.019 | 0.854 ± 0.014 |
| Perforant path, 75% kept | 3.739 ± 0.058 | 1.228 ± 0.029 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.739 ± 0.058 | 1.228 ± 0.029 | 3.505 ± 0.214 | -0.919 ± 0.100 | 0.380 ± 0.052 | 0.643 ± 0.051 | 3.125 ± 0.218 | -1.109 ± 0.101 | 0.997 ± 0.002 | 0.579 ± 0.012 | 0.997 ± 0.002 |
| Perforant path, 50% kept | 3.733 ± 0.059 | 1.232 ± 0.030 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.733 ± 0.059 | 1.232 ± 0.030 | 3.124 ± 0.215 | -0.666 ± 0.084 | 0.354 ± 0.102 | 0.719 ± 0.038 | 2.770 ± 0.150 | -0.843 ± 0.106 | 0.991 ± 0.005 | 0.572 ± 0.016 | 0.990 ± 0.005 |
| Perforant path, 25% kept | 3.642 ± 0.050 | 1.277 ± 0.025 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.642 ± 0.050 | 1.277 ± 0.025 | 2.431 ± 0.157 | -0.212 ± 0.042 | 0.216 ± 0.098 | 0.896 ± 0.043 | 2.215 ± 0.093 | -0.320 ± 0.056 | 0.950 ± 0.010 | 0.540 ± 0.020 | 0.947 ± 0.010 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### e9_ec, R1 (CA1 comparator), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.054 ± 0.022 | 0.740 ± 0.018 | 0.025 ± 0.003 | 0.119 ± 0.034 | 0.141 ± 0.031 | 0.063 ± 0.029 | -0.002 ± 0.022 | -0.050 ± 0.015 |
| No CA3 recurrent connections | 0.128 ± 0.033 | 0.133 ± 0.018 | 0.000 ± 0.000 | 0.224 ± 0.041 | 0.179 ± 0.043 | 0.136 ± 0.039 | 0.098 ± 0.028 | 0.002 ± 0.023 |
| No CA3 (EC to CA1 only) | 0.135 ± 0.023 | 0.743 ± 0.018 | 0.026 ± 0.003 | 0.039 ± 0.025 | 0.167 ± 0.024 | 0.167 ± 0.023 | 0.164 ± 0.024 | 0.139 ± 0.027 |
| No DG | 0.082 ± 0.029 | 0.274 ± 0.025 | 0.000 ± 0.000 | 0.083 ± 0.034 | 0.092 ± 0.031 | 0.101 ± 0.030 | 0.097 ± 0.028 | 0.035 ± 0.030 |
| Perforant path, 75% kept | 0.037 ± 0.024 | 0.739 ± 0.019 | 0.024 ± 0.004 | 0.098 ± 0.027 | 0.123 ± 0.031 | 0.041 ± 0.031 | -0.020 ± 0.027 | -0.057 ± 0.022 |
| Perforant path, 50% kept | 0.037 ± 0.024 | 0.737 ± 0.019 | 0.022 ± 0.003 | 0.096 ± 0.024 | 0.111 ± 0.032 | 0.042 ± 0.029 | -0.011 ± 0.023 | -0.054 ± 0.021 |
| Perforant path, 25% kept | 0.035 ± 0.019 | 0.707 ± 0.017 | 0.017 ± 0.003 | 0.082 ± 0.026 | 0.094 ± 0.022 | 0.038 ± 0.023 | 0.000 ± 0.019 | -0.039 ± 0.019 |
| No CA1 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 74.0 ± 1.8 | 25.8 ± 1.9 | 0.2 ± 0.1 | 2.5 ± 0.3 | 27.1 ± 2.5 | 70.4 ± 2.7 | 0.0 ± 0.0 | 21.7 ± 1.4 | 78.3 ± 1.4 |
| No CA3 recurrent connections | 13.3 ± 1.8 | 84.4 ± 1.9 | 2.3 ± 0.8 | 0.0 ± 0.0 | 63.9 ± 3.1 | 36.1 ± 3.1 | 0.0 ± 0.0 | 51.1 ± 2.5 | 48.9 ± 2.5 |
| No CA3 (EC to CA1 only) | 74.3 ± 1.8 | 25.7 ± 1.8 | 0.0 ± 0.0 | 2.6 ± 0.3 | 96.2 ± 0.4 | 1.2 ± 0.3 | 0.0 ± 0.0 | 82.6 ± 2.1 | 17.4 ± 2.1 |
| No DG | 27.4 ± 2.5 | 59.5 ± 3.2 | 13.2 ± 2.0 | 0.0 ± 0.0 | 53.7 ± 2.3 | 46.3 ± 2.3 | 0.0 ± 0.0 | 45.5 ± 2.4 | 54.5 ± 2.4 |
| Perforant path, 75% kept | 73.9 ± 1.9 | 25.7 ± 1.8 | 0.3 ± 0.2 | 2.4 ± 0.4 | 23.9 ± 2.2 | 73.7 ± 2.6 | 0.0 ± 0.0 | 20.2 ± 1.5 | 79.8 ± 1.5 |
| Perforant path, 50% kept | 73.7 ± 1.9 | 25.0 ± 1.9 | 1.3 ± 0.7 | 2.2 ± 0.3 | 22.2 ± 2.2 | 75.6 ± 2.4 | 0.0 ± 0.0 | 18.5 ± 2.1 | 81.5 ± 2.1 |
| Perforant path, 25% kept | 70.7 ± 1.7 | 21.6 ± 1.8 | 7.7 ± 1.4 | 1.7 ± 0.3 | 19.3 ± 1.8 | 79.0 ± 1.9 | 0.0 ± 0.0 | 15.8 ± 2.0 | 84.2 ± 2.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 12.1 ± 1.6 | 0.4 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 12.9 ± 1.5 | 0.1 ± 0.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 11.6 ± 2.1 | 0.3 ± 0.3 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 10.8 ± 1.4 | 0.3 ± 0.3 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 8.4 ± 1.3 | 0.2 ± 0.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 33.6 ± 3.4 | 35.8 ± 3.4 | 27.9 ± 3.5 | 21.4 ± 2.3 | 16.7 ± 1.4 |
| No CA3 recurrent connections | 73.5 ± 3.2 | 68.9 ± 4.0 | 64.6 ± 3.7 | 60.9 ± 2.7 | 51.3 ± 3.0 |
| No CA3 (EC to CA1 only) | 86.6 ± 1.6 | 99.3 ± 0.4 | 99.4 ± 0.3 | 99.1 ± 0.3 | 96.6 ± 0.8 |
| No DG | 53.8 ± 2.7 | 54.7 ± 2.5 | 55.6 ± 2.4 | 55.2 ± 2.5 | 49.1 ± 2.4 |
| Perforant path, 75% kept | 30.0 ± 2.6 | 32.5 ± 3.2 | 24.3 ± 3.1 | 18.3 ± 2.3 | 14.5 ± 1.7 |
| Perforant path, 50% kept | 28.2 ± 2.1 | 29.6 ± 3.0 | 22.7 ± 2.6 | 17.5 ± 2.3 | 13.1 ± 2.2 |
| Perforant path, 25% kept | 24.0 ± 2.5 | 25.2 ± 1.9 | 19.6 ± 2.1 | 15.8 ± 2.1 | 11.9 ± 2.1 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.741 ± 0.057 | 1.227 ± 0.029 | 1.135 ± 0.059 | 2.530 ± 0.030 | 2.606 ± 0.096 | 0.659 ± 0.033 | 3.607 ± 0.208 | -1.021 ± 0.102 | 0.244 ± 0.073 | 0.660 ± 0.055 | 3.363 ± 0.213 | -1.143 ± 0.110 | 0.998 ± 0.001 | 0.492 ± 0.033 | 0.980 ± 0.003 |
| No CA3 recurrent connections | 1.987 ± 0.081 | 2.104 ± 0.040 | -0.449 ± 0.000 | 3.322 ± 0.000 | 2.436 ± 0.081 | 2.328 ± 0.040 | 1.968 ± 0.167 | -1.012 ± 0.074 | 0.328 ± 0.086 | -0.192 ± 0.058 | 1.640 ± 0.202 | -1.176 ± 0.060 | 0.967 ± 0.005 | 0.589 ± 0.022 | 0.957 ± 0.007 |
| No CA3 (EC to CA1 only) | 3.749 ± 0.055 | 1.224 ± 0.027 | 1.154 ± 0.053 | 2.521 ± 0.026 | 2.595 ± 0.077 | 0.647 ± 0.038 | 2.157 ± 0.087 | -2.019 ± 0.044 | 1.311 ± 0.172 | -1.596 ± 0.026 | 0.846 ± 0.093 | -2.675 ± 0.046 | 1.000 ± 0.000 | 0.865 ± 0.009 | 0.977 ± 0.003 |
| No DG | 2.496 ± 0.074 | 1.850 ± 0.037 | -0.449 ± 0.000 | 3.322 ± 0.000 | 2.944 ± 0.074 | 2.074 ± 0.037 | 1.232 ± 0.132 | -0.504 ± 0.043 | 0.205 ± 0.073 | 0.010 ± 0.046 | 1.027 ± 0.123 | -0.606 ± 0.046 | 0.859 ± 0.018 | 0.563 ± 0.020 | 0.836 ± 0.016 |
| Perforant path, 75% kept | 3.739 ± 0.058 | 1.228 ± 0.029 | 1.116 ± 0.076 | 2.540 ± 0.038 | 2.623 ± 0.116 | 0.671 ± 0.035 | 3.505 ± 0.214 | -0.919 ± 0.100 | 0.197 ± 0.089 | 0.734 ± 0.051 | 3.308 ± 0.206 | -1.018 ± 0.113 | 0.997 ± 0.002 | 0.475 ± 0.035 | 0.980 ± 0.003 |
| Perforant path, 50% kept | 3.733 ± 0.059 | 1.232 ± 0.030 | 1.086 ± 0.057 | 2.555 ± 0.028 | 2.646 ± 0.091 | 0.688 ± 0.036 | 3.124 ± 0.215 | -0.666 ± 0.084 | 0.201 ± 0.088 | 0.795 ± 0.064 | 2.923 ± 0.192 | -0.767 ± 0.099 | 0.991 ± 0.005 | 0.481 ± 0.029 | 0.976 ± 0.004 |
| Perforant path, 25% kept | 3.642 ± 0.050 | 1.277 ± 0.025 | 0.984 ± 0.060 | 2.606 ± 0.030 | 2.658 ± 0.101 | 0.785 ± 0.022 | 2.431 ± 0.157 | -0.212 ± 0.042 | 0.196 ± 0.073 | 0.905 ± 0.066 | 2.234 ± 0.127 | -0.310 ± 0.052 | 0.950 ± 0.010 | 0.502 ± 0.022 | 0.939 ± 0.010 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### e9_ec, R2 (final-state support), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.418 ± 0.035 | 0.411 ± 0.039 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.001 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.443 ± 0.038 | 0.384 ± 0.038 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.469 ± 0.039 | 0.357 ± 0.035 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.449 ± 0.025 | 0.300 ± 0.040 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.418 ± 0.035 | 0.411 ± 0.039 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 79.6 ± 1.4 | 0.0 ± 0.0 | 20.4 ± 1.4 | 41.1 ± 3.9 | 0.0 ± 0.0 | 58.9 ± 3.9 | 37.8 ± 3.9 | 0.0 ± 0.0 | 62.2 ± 3.9 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 0.0 ± 0.1 | 0.0 ± 0.0 | 100.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 79.5 ± 1.4 | 0.0 ± 0.0 | 20.5 ± 1.4 | 38.4 ± 3.8 | 0.0 ± 0.0 | 61.6 ± 3.8 | 35.3 ± 3.7 | 0.0 ± 0.0 | 64.7 ± 3.7 |
| Perforant path, 50% kept | 78.8 ± 1.5 | 0.0 ± 0.0 | 21.2 ± 1.5 | 35.7 ± 3.5 | 0.0 ± 0.0 | 64.3 ± 3.5 | 31.8 ± 4.2 | 0.0 ± 0.0 | 68.2 ± 4.2 |
| Perforant path, 25% kept | 74.3 ± 1.8 | 0.0 ± 0.0 | 25.7 ± 1.8 | 30.0 ± 4.0 | 0.0 ± 0.0 | 70.0 ± 4.0 | 29.4 ± 3.5 | 0.0 ± 0.0 | 70.6 ± 3.5 |
| No CA1 | 79.6 ± 1.4 | 0.0 ± 0.0 | 20.4 ± 1.4 | 41.1 ± 3.9 | 0.0 ± 0.0 | 58.9 ± 3.9 | 37.8 ± 3.9 | 0.0 ± 0.0 | 62.2 ± 3.9 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 43.1 ± 4.3 | 41.8 ± 5.0 | 39.5 ± 4.0 | 41.0 ± 6.5 | 40.5 ± 6.7 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 38.4 ± 4.3 | 37.3 ± 5.1 | 38.7 ± 4.1 | 37.5 ± 6.9 | 40.4 ± 6.5 |
| Perforant path, 50% kept | 37.2 ± 4.3 | 34.6 ± 7.0 | 37.0 ± 5.3 | 36.9 ± 6.7 | 32.6 ± 4.9 |
| Perforant path, 25% kept | 28.4 ± 6.3 | 28.7 ± 6.4 | 29.5 ± 4.0 | 31.8 ± 6.8 | 31.0 ± 4.4 |
| No CA1 | 43.1 ± 4.3 | 41.8 ± 5.0 | 39.5 ± 4.0 | 41.0 ± 6.5 | 40.5 ± 6.7 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 1.138 ± 0.091 | -0.256 ± 0.067 | 0.088 ± 0.096 | 0.269 ± 0.090 | 1.051 ± 0.093 | -0.300 ± 0.064 | 1.138 ± 0.091 | -0.256 ± 0.067 | 0.088 ± 0.096 | 0.269 ± 0.090 | 1.051 ± 0.093 | -0.300 ± 0.064 | 0.782 ± 0.016 | 0.528 ± 0.022 | 0.755 ± 0.021 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.051 ± 0.162 | 3.072 ± 0.081 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.051 ± 0.162 | 3.072 ± 0.081 | 0.051 ± 0.162 | 3.072 ± 0.081 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.051 ± 0.162 | 3.072 ± 0.081 | 0.821 ± 0.016 | 0.503 ± 0.011 | 0.819 ± 0.016 |
| Perforant path, 75% kept | 1.203 ± 0.104 | -0.223 ± 0.059 | 0.084 ± 0.115 | 0.337 ± 0.081 | 1.119 ± 0.081 | -0.265 ± 0.069 | 1.203 ± 0.104 | -0.223 ± 0.059 | 0.084 ± 0.115 | 0.337 ± 0.081 | 1.119 ± 0.081 | -0.265 ± 0.069 | 0.795 ± 0.016 | 0.530 ± 0.023 | 0.771 ± 0.014 |
| Perforant path, 50% kept | 1.271 ± 0.110 | -0.162 ± 0.074 | 0.107 ± 0.072 | 0.421 ± 0.101 | 1.165 ± 0.080 | -0.215 ± 0.065 | 1.271 ± 0.110 | -0.162 ± 0.074 | 0.107 ± 0.072 | 0.421 ± 0.101 | 1.165 ± 0.080 | -0.215 ± 0.065 | 0.807 ± 0.012 | 0.528 ± 0.013 | 0.783 ± 0.013 |
| Perforant path, 25% kept | 1.194 ± 0.072 | -0.054 ± 0.074 | 0.017 ± 0.100 | 0.534 ± 0.095 | 1.177 ± 0.089 | -0.063 ± 0.076 | 1.194 ± 0.072 | -0.054 ± 0.074 | 0.017 ± 0.100 | 0.534 ± 0.095 | 1.177 ± 0.089 | -0.063 ± 0.076 | 0.792 ± 0.011 | 0.512 ± 0.022 | 0.782 ± 0.015 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### e9_ec, R2 (final-state support), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.418 ± 0.035 | 0.396 ± 0.035 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.001 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.443 ± 0.038 | 0.386 ± 0.045 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.469 ± 0.039 | 0.366 ± 0.036 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.449 ± 0.025 | 0.339 ± 0.033 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.418 ± 0.035 | 0.396 ± 0.035 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 79.6 ± 1.4 | 0.0 ± 0.0 | 20.4 ± 1.4 | 39.6 ± 3.5 | 0.0 ± 0.0 | 60.4 ± 3.5 | 37.8 ± 3.9 | 0.0 ± 0.0 | 62.2 ± 3.9 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 0.0 ± 0.1 | 0.0 ± 0.0 | 100.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 79.5 ± 1.4 | 0.0 ± 0.0 | 20.5 ± 1.4 | 38.6 ± 4.5 | 0.0 ± 0.0 | 61.4 ± 4.5 | 35.3 ± 3.7 | 0.0 ± 0.0 | 64.7 ± 3.7 |
| Perforant path, 50% kept | 78.8 ± 1.5 | 0.0 ± 0.0 | 21.2 ± 1.5 | 36.6 ± 3.6 | 0.0 ± 0.0 | 63.4 ± 3.6 | 31.8 ± 4.2 | 0.0 ± 0.0 | 68.2 ± 4.2 |
| Perforant path, 25% kept | 74.3 ± 1.8 | 0.0 ± 0.0 | 25.7 ± 1.8 | 33.9 ± 3.3 | 0.0 ± 0.0 | 66.1 ± 3.3 | 29.4 ± 3.5 | 0.0 ± 0.0 | 70.6 ± 3.5 |
| No CA1 | 79.6 ± 1.4 | 0.0 ± 0.0 | 20.4 ± 1.4 | 39.6 ± 3.5 | 0.0 ± 0.0 | 60.4 ± 3.5 | 37.8 ± 3.9 | 0.0 ± 0.0 | 62.2 ± 3.9 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 46.2 ± 2.6 | 42.2 ± 3.2 | 38.3 ± 4.4 | 36.1 ± 4.2 | 35.1 ± 4.3 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 44.6 ± 3.9 | 40.8 ± 4.2 | 37.6 ± 5.2 | 35.9 ± 5.7 | 34.0 ± 4.8 |
| Perforant path, 50% kept | 42.5 ± 3.0 | 37.9 ± 3.1 | 35.7 ± 4.0 | 33.9 ± 4.8 | 33.0 ± 4.0 |
| Perforant path, 25% kept | 38.5 ± 3.1 | 35.7 ± 3.4 | 32.9 ± 4.7 | 31.5 ± 3.7 | 30.9 ± 3.1 |
| No CA1 | 46.2 ± 2.6 | 42.2 ± 3.2 | 38.3 ± 4.4 | 36.1 ± 4.2 | 35.1 ± 4.3 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 1.138 ± 0.091 | -0.256 ± 0.067 | 0.048 ± 0.088 | 0.289 ± 0.086 | 1.090 ± 0.069 | -0.280 ± 0.064 | 1.138 ± 0.091 | -0.256 ± 0.067 | 0.048 ± 0.088 | 0.289 ± 0.086 | 1.090 ± 0.069 | -0.280 ± 0.064 | 0.782 ± 0.016 | 0.506 ± 0.027 | 0.764 ± 0.018 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.051 ± 0.162 | 3.072 ± 0.081 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.162 | 3.296 ± 0.081 | 0.051 ± 0.162 | 3.072 ± 0.081 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.162 | 3.296 ± 0.081 | 0.821 ± 0.016 | 0.309 ± 0.023 | 0.901 ± 0.016 |
| Perforant path, 75% kept | 1.203 ± 0.104 | -0.223 ± 0.059 | 0.087 ± 0.109 | 0.336 ± 0.095 | 1.117 ± 0.093 | -0.266 ± 0.078 | 1.203 ± 0.104 | -0.223 ± 0.059 | 0.087 ± 0.109 | 0.336 ± 0.095 | 1.117 ± 0.093 | -0.266 ± 0.078 | 0.795 ± 0.016 | 0.530 ± 0.031 | 0.767 ± 0.021 |
| Perforant path, 50% kept | 1.271 ± 0.110 | -0.162 ± 0.074 | 0.131 ± 0.109 | 0.409 ± 0.092 | 1.140 ± 0.073 | -0.227 ± 0.068 | 1.271 ± 0.110 | -0.162 ± 0.074 | 0.131 ± 0.109 | 0.409 ± 0.092 | 1.140 ± 0.073 | -0.227 ± 0.068 | 0.807 ± 0.012 | 0.538 ± 0.028 | 0.772 ± 0.018 |
| Perforant path, 25% kept | 1.194 ± 0.072 | -0.054 ± 0.074 | 0.127 ± 0.082 | 0.480 ± 0.088 | 1.067 ± 0.073 | -0.118 ± 0.065 | 1.194 ± 0.072 | -0.054 ± 0.074 | 0.127 ± 0.082 | 0.480 ± 0.088 | 1.067 ± 0.073 | -0.118 ± 0.065 | 0.792 ± 0.011 | 0.534 ± 0.027 | 0.761 ± 0.016 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### e9_ec, R3 (starting-state familiarity), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.034 ± 0.026 | 0.765 ± 0.021 | 0.000 ± 0.000 | 0.025 ± 0.030 | 0.011 ± 0.028 | 0.051 ± 0.048 | 0.046 ± 0.024 | 0.038 ± 0.059 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | -0.001 ± 0.026 | -0.184 ± 0.026 | 0.846 ± 0.017 | 0.105 ± 0.063 | 0.019 ± 0.053 | -0.026 ± 0.036 | -0.044 ± 0.035 | -0.043 ± 0.031 |
| Perforant path, 75% kept | 0.019 ± 0.010 | 0.601 ± 0.014 | 0.000 ± 0.000 | 0.007 ± 0.026 | 0.017 ± 0.021 | 0.027 ± 0.023 | 0.020 ± 0.033 | 0.023 ± 0.026 |
| Perforant path, 50% kept | 0.004 ± 0.007 | 0.306 ± 0.016 | 0.000 ± 0.000 | 0.005 ± 0.013 | 0.007 ± 0.009 | 0.005 ± 0.011 | 0.001 ± 0.006 | 0.004 ± 0.009 |
| Perforant path, 25% kept | 0.001 ± 0.001 | 0.008 ± 0.005 | 0.000 ± 0.000 | 0.002 ± 0.005 | 0.000 ± 0.000 | 0.001 ± 0.003 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.034 ± 0.026 | 0.765 ± 0.021 | 0.000 ± 0.000 | 0.025 ± 0.030 | 0.011 ± 0.028 | 0.051 ± 0.048 | 0.046 ± 0.024 | 0.038 ± 0.059 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 76.5 ± 2.1 | 20.6 ± 2.0 | 2.9 ± 0.5 | 0.0 ± 0.0 | 19.9 ± 3.9 | 80.1 ± 3.9 | 0.0 ± 0.0 | 16.5 ± 2.7 | 83.5 ± 2.7 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 66.1 ± 2.7 | 33.9 ± 2.8 | 0.0 ± 0.1 | 84.6 ± 1.7 | 15.4 ± 1.7 | 0.0 ± 0.1 | 84.5 ± 2.0 | 15.5 ± 2.0 | 0.0 ± 0.1 |
| Perforant path, 75% kept | 60.1 ± 1.4 | 32.5 ± 1.2 | 7.4 ± 1.0 | 0.0 ± 0.0 | 6.8 ± 1.3 | 93.2 ± 1.3 | 0.0 ± 0.0 | 4.9 ± 1.3 | 95.1 ± 1.3 |
| Perforant path, 50% kept | 30.6 ± 1.6 | 49.2 ± 2.9 | 20.3 ± 2.3 | 0.0 ± 0.0 | 0.8 ± 0.6 | 99.2 ± 0.6 | 0.0 ± 0.0 | 0.4 ± 0.3 | 99.6 ± 0.3 |
| Perforant path, 25% kept | 0.8 ± 0.5 | 25.8 ± 1.4 | 73.4 ± 1.6 | 0.0 ± 0.0 | 0.1 ± 0.1 | 99.9 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA1 | 76.5 ± 2.1 | 20.6 ± 2.0 | 2.9 ± 0.5 | 0.0 ± 0.0 | 19.9 ± 3.9 | 80.1 ± 3.9 | 0.0 ± 0.0 | 16.5 ± 2.7 | 83.5 ± 2.7 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 73.9 ± 6.0 | 82.6 ± 4.8 | 87.2 ± 3.0 | 88.9 ± 2.6 | 88.8 ± 3.5 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 19.0 ± 4.7 | 17.6 ± 3.6 | 21.5 ± 6.1 | 21.1 ± 3.5 | 20.3 ± 6.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 26.0 ± 5.8 | 17.4 ± 4.8 | 12.8 ± 3.0 | 11.1 ± 2.6 | 11.2 ± 3.5 |
| Perforant path, 75% kept | 5.6 ± 3.1 | 6.6 ± 1.9 | 7.7 ± 3.1 | 6.9 ± 2.8 | 7.2 ± 2.6 |
| Perforant path, 50% kept | 0.9 ± 1.1 | 1.1 ± 0.9 | 0.9 ± 1.1 | 0.5 ± 0.5 | 0.8 ± 1.0 |
| Perforant path, 25% kept | 0.2 ± 0.5 | 0.0 ± 0.0 | 0.1 ± 0.3 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 19.0 ± 4.7 | 17.6 ± 3.6 | 21.5 ± 6.1 | 21.1 ± 3.5 | 20.3 ± 6.0 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.821 ± 0.069 | 1.188 ± 0.034 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.821 ± 0.069 | 1.188 ± 0.034 | 2.862 ± 0.132 | -0.455 ± 0.064 | 0.127 ± 0.097 | 0.913 ± 0.112 | 2.735 ± 0.160 | -0.518 ± 0.079 | 0.978 ± 0.004 | 0.532 ± 0.015 | 0.977 ± 0.004 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | -0.600 ± 0.086 | -0.716 ± 0.067 | 0.002 ± 0.114 | -1.017 ± 0.054 | -0.602 ± 0.107 | -0.717 ± 0.051 | -0.034 ± 0.194 | -3.047 ± 0.083 | 0.000 ± 0.161 | -3.064 ± 0.072 | -0.034 ± 0.108 | -3.047 ± 0.115 | 0.459 ± 0.017 | 0.495 ± 0.015 | 0.461 ± 0.024 |
| Perforant path, 75% kept | 3.354 ± 0.036 | 1.421 ± 0.018 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.354 ± 0.036 | 1.421 ± 0.018 | 3.099 ± 0.138 | 0.106 ± 0.073 | 0.167 ± 0.096 | 1.572 ± 0.098 | 2.932 ± 0.119 | 0.022 ± 0.057 | 0.952 ± 0.006 | 0.524 ± 0.016 | 0.950 ± 0.007 |
| Perforant path, 50% kept | 2.591 ± 0.044 | 1.802 ± 0.022 | 0.000 ± 0.000 | 3.098 ± 0.000 | 2.591 ± 0.044 | 1.802 ± 0.022 | 3.508 ± 0.283 | 0.921 ± 0.172 | 0.235 ± 0.372 | 2.557 ± 0.248 | 3.273 ± 0.292 | 0.803 ± 0.179 | 0.891 ± 0.014 | 0.521 ± 0.013 | 0.888 ± 0.016 |
| Perforant path, 25% kept | 0.688 ± 0.207 | 2.754 ± 0.104 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.688 ± 0.207 | 2.754 ± 0.104 | 2.474 ± 0.048 | 1.861 ± 0.024 | 0.085 ± 0.185 | 3.055 ± 0.092 | 2.388 ± 0.216 | 1.818 ± 0.081 | 0.716 ± 0.014 | 0.513 ± 0.021 | 0.709 ± 0.018 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### e9_ec, R3 (starting-state familiarity), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.401 ± 0.052 | 0.765 ± 0.021 | 0.000 ± 0.000 | 0.483 ± 0.051 | 0.443 ± 0.057 | 0.387 ± 0.051 | 0.351 ± 0.050 | 0.339 ± 0.057 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | -0.154 ± 0.020 | -0.184 ± 0.026 | 0.999 ± 0.001 | -0.154 ± 0.020 | -0.154 ± 0.020 | -0.153 ± 0.019 | -0.153 ± 0.020 | -0.154 ± 0.020 |
| Perforant path, 75% kept | 0.270 ± 0.034 | 0.601 ± 0.014 | 0.000 ± 0.000 | 0.359 ± 0.040 | 0.308 ± 0.037 | 0.253 ± 0.037 | 0.218 ± 0.038 | 0.210 ± 0.032 |
| Perforant path, 50% kept | 0.068 ± 0.017 | 0.306 ± 0.016 | 0.000 ± 0.000 | 0.125 ± 0.026 | 0.085 ± 0.022 | 0.054 ± 0.020 | 0.039 ± 0.015 | 0.036 ± 0.010 |
| Perforant path, 25% kept | 0.002 ± 0.001 | 0.008 ± 0.005 | 0.000 ± 0.000 | 0.006 ± 0.005 | 0.002 ± 0.002 | 0.001 ± 0.001 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.401 ± 0.052 | 0.765 ± 0.021 | 0.000 ± 0.000 | 0.483 ± 0.051 | 0.443 ± 0.057 | 0.387 ± 0.051 | 0.351 ± 0.050 | 0.339 ± 0.057 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 76.5 ± 2.1 | 20.6 ± 2.0 | 2.9 ± 0.5 | 0.0 ± 0.0 | 56.5 ± 6.3 | 43.5 ± 6.3 | 0.0 ± 0.0 | 16.5 ± 2.7 | 83.5 ± 2.7 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 66.1 ± 2.7 | 33.9 ± 2.8 | 0.0 ± 0.1 | 99.9 ± 0.1 | 0.1 ± 0.1 | 0.0 ± 0.0 | 84.5 ± 2.0 | 15.5 ± 2.0 | 0.0 ± 0.1 |
| Perforant path, 75% kept | 60.1 ± 1.4 | 32.5 ± 1.2 | 7.4 ± 1.0 | 0.0 ± 0.0 | 31.9 ± 4.2 | 68.1 ± 4.2 | 0.0 ± 0.0 | 4.9 ± 1.3 | 95.1 ± 1.3 |
| Perforant path, 50% kept | 30.6 ± 1.6 | 49.2 ± 2.9 | 20.3 ± 2.3 | 0.0 ± 0.0 | 7.2 ± 1.6 | 92.8 ± 1.6 | 0.0 ± 0.0 | 0.4 ± 0.3 | 99.6 ± 0.3 |
| Perforant path, 25% kept | 0.8 ± 0.5 | 25.8 ± 1.4 | 73.4 ± 1.6 | 0.0 ± 0.0 | 0.2 ± 0.1 | 99.8 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA1 | 76.5 ± 2.1 | 20.6 ± 2.0 | 2.9 ± 0.5 | 0.0 ± 0.0 | 56.5 ± 6.3 | 43.5 ± 6.3 | 0.0 ± 0.0 | 16.5 ± 2.7 | 83.5 ± 2.7 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 99.9 ± 0.1 | 99.9 ± 0.1 | 99.8 ± 0.2 | 99.9 ± 0.2 | 99.9 ± 0.1 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 64.8 ± 5.8 | 60.7 ± 7.0 | 55.2 ± 6.1 | 51.6 ± 6.1 | 50.4 ± 7.2 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.1 ± 0.1 | 0.1 ± 0.1 | 0.2 ± 0.2 | 0.1 ± 0.2 | 0.1 ± 0.1 |
| Perforant path, 75% kept | 40.9 ± 4.8 | 35.7 ± 4.3 | 30.2 ± 4.6 | 26.8 ± 4.5 | 25.9 ± 3.8 |
| Perforant path, 50% kept | 12.9 ± 2.5 | 8.9 ± 2.1 | 5.8 ± 1.9 | 4.3 ± 1.4 | 4.0 ± 1.0 |
| Perforant path, 25% kept | 0.6 ± 0.5 | 0.2 ± 0.2 | 0.1 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 64.8 ± 5.8 | 60.7 ± 7.0 | 55.2 ± 6.1 | 51.6 ± 6.1 | 50.4 ± 7.2 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.821 ± 0.069 | 1.188 ± 0.034 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.269 ± 0.069 | 1.412 ± 0.034 | 2.862 ± 0.132 | -0.455 ± 0.064 | 1.143 ± 0.130 | 0.405 ± 0.119 | 1.719 ± 0.147 | -1.026 ± 0.104 | 0.978 ± 0.004 | 0.804 ± 0.017 | 0.969 ± 0.005 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | -0.600 ± 0.086 | -0.716 ± 0.067 | 2.056 ± 0.266 | -2.044 ± 0.115 | -2.657 ± 0.218 | -1.744 ± 0.135 | -0.034 ± 0.194 | -3.047 ± 0.083 | 0.483 ± 0.108 | -3.305 ± 0.054 | -0.517 ± 0.144 | -3.288 ± 0.072 | 0.459 ± 0.017 | 0.845 ± 0.015 | 0.274 ± 0.027 |
| Perforant path, 75% kept | 3.354 ± 0.036 | 1.421 ± 0.018 | -0.449 ± 0.000 | 3.322 ± 0.000 | 3.802 ± 0.036 | 1.645 ± 0.018 | 3.099 ± 0.138 | 0.106 ± 0.073 | 1.182 ± 0.097 | 1.064 ± 0.110 | 1.917 ± 0.127 | -0.486 ± 0.072 | 0.952 ± 0.006 | 0.831 ± 0.015 | 0.932 ± 0.009 |
| Perforant path, 50% kept | 2.591 ± 0.044 | 1.802 ± 0.022 | -0.449 ± 0.000 | 3.322 ± 0.000 | 3.040 ± 0.044 | 2.027 ± 0.022 | 3.508 ± 0.283 | 0.921 ± 0.172 | 1.204 ± 0.347 | 2.073 ± 0.152 | 2.304 ± 0.125 | 0.319 ± 0.080 | 0.891 ± 0.014 | 0.860 ± 0.015 | 0.839 ± 0.021 |
| Perforant path, 25% kept | 0.688 ± 0.207 | 2.754 ± 0.104 | -0.449 ± 0.000 | 3.322 ± 0.000 | 1.137 ± 0.207 | 2.978 ± 0.104 | 2.474 ± 0.048 | 1.861 ± 0.024 | 0.171 ± 0.218 | 3.012 ± 0.109 | 2.303 ± 0.230 | 1.775 ± 0.109 | 0.716 ± 0.014 | 0.927 ± 0.009 | 0.461 ± 0.021 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### e9_ec, R3s (self-support of the starting state), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.060 ± 0.020 | 0.762 ± 0.022 | 0.000 ± 0.000 | 0.066 ± 0.038 | 0.042 ± 0.016 | 0.074 ± 0.046 | 0.069 ± 0.020 | 0.050 ± 0.039 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.008 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.049 ± 0.010 | 0.604 ± 0.014 | 0.000 ± 0.000 | 0.050 ± 0.049 | 0.040 ± 0.025 | 0.062 ± 0.033 | 0.040 ± 0.024 | 0.050 ± 0.025 |
| Perforant path, 50% kept | 0.016 ± 0.012 | 0.321 ± 0.018 | 0.000 ± 0.000 | 0.011 ± 0.021 | 0.019 ± 0.017 | 0.020 ± 0.030 | 0.014 ± 0.011 | 0.013 ± 0.022 |
| Perforant path, 25% kept | 0.002 ± 0.003 | 0.015 ± 0.007 | 0.000 ± 0.000 | 0.003 ± 0.005 | 0.004 ± 0.006 | 0.002 ± 0.006 | -0.000 ± 0.001 | 0.002 ± 0.005 |
| No CA1 | 0.060 ± 0.020 | 0.762 ± 0.022 | 0.000 ± 0.000 | 0.066 ± 0.038 | 0.042 ± 0.016 | 0.074 ± 0.046 | 0.069 ± 0.020 | 0.050 ± 0.039 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 76.2 ± 2.2 | 22.5 ± 2.3 | 1.3 ± 0.4 | 0.0 ± 0.0 | 22.5 ± 3.6 | 77.5 ± 3.6 | 0.0 ± 0.0 | 16.5 ± 2.6 | 83.5 ± 2.6 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 0.8 ± 0.4 | 99.2 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 60.4 ± 1.4 | 36.1 ± 1.3 | 3.5 ± 0.5 | 0.0 ± 0.0 | 12.4 ± 1.8 | 87.6 ± 1.8 | 0.0 ± 0.0 | 7.5 ± 1.7 | 92.5 ± 1.7 |
| Perforant path, 50% kept | 32.1 ± 1.8 | 55.7 ± 2.4 | 12.2 ± 1.9 | 0.0 ± 0.0 | 3.6 ± 1.2 | 96.4 ± 1.2 | 0.0 ± 0.0 | 2.1 ± 0.7 | 97.9 ± 0.7 |
| Perforant path, 25% kept | 1.5 ± 0.7 | 43.3 ± 2.3 | 55.2 ± 2.2 | 0.0 ± 0.0 | 0.2 ± 0.3 | 99.8 ± 0.3 | 0.0 ± 0.0 | 0.0 ± 0.1 | 100.0 ± 0.1 |
| No CA1 | 76.2 ± 2.2 | 22.5 ± 2.3 | 1.3 ± 0.4 | 0.0 ± 0.0 | 22.5 ± 3.6 | 77.5 ± 3.6 | 0.0 ± 0.0 | 16.5 ± 2.6 | 83.5 ± 2.6 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 23.1 ± 5.6 | 20.6 ± 3.2 | 23.9 ± 5.7 | 23.4 ± 3.6 | 21.4 ± 4.4 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 12.5 ± 5.0 | 11.6 ± 2.7 | 13.7 ± 4.4 | 11.5 ± 2.5 | 12.6 ± 2.8 |
| Perforant path, 50% kept | 3.2 ± 2.1 | 4.0 ± 1.8 | 4.1 ± 3.0 | 3.4 ± 1.1 | 3.3 ± 1.8 |
| Perforant path, 25% kept | 0.3 ± 0.5 | 0.5 ± 0.6 | 0.2 ± 0.6 | 0.0 ± 0.0 | 0.2 ± 0.5 |
| No CA1 | 23.1 ± 5.6 | 20.6 ± 3.2 | 23.9 ± 5.7 | 23.4 ± 3.6 | 21.4 ± 4.4 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.811 ± 0.073 | 1.192 ± 0.037 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.811 ± 0.073 | 1.192 ± 0.037 | 3.192 ± 0.145 | -0.620 ± 0.084 | 0.218 ± 0.066 | 0.867 ± 0.108 | 2.974 ± 0.133 | -0.729 ± 0.099 | 0.989 ± 0.003 | 0.543 ± 0.012 | 0.989 ± 0.003 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.657 ± 0.263 | 2.769 ± 0.132 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.657 ± 0.263 | 2.769 ± 0.132 | 0.000 ± 0.000 | -3.098 ± 0.000 | 0.000 ± 0.000 | -3.098 ± 0.000 | 0.000 ± 0.000 | -3.098 ± 0.000 | 0.921 ± 0.011 | 0.525 ± 0.015 | 0.918 ± 0.012 |
| Perforant path, 75% kept | 3.361 ± 0.037 | 1.417 ± 0.019 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.361 ± 0.037 | 1.417 ± 0.019 | 3.246 ± 0.136 | -0.181 ± 0.069 | 0.285 ± 0.068 | 1.299 ± 0.100 | 2.961 ± 0.106 | -0.324 ± 0.055 | 0.975 ± 0.003 | 0.535 ± 0.013 | 0.973 ± 0.004 |
| Perforant path, 50% kept | 2.633 ± 0.050 | 1.781 ± 0.025 | 0.000 ± 0.000 | 3.098 ± 0.000 | 2.633 ± 0.050 | 1.781 ± 0.025 | 3.215 ± 0.195 | 0.440 ± 0.106 | 0.247 ± 0.215 | 1.924 ± 0.123 | 2.968 ± 0.203 | 0.316 ± 0.068 | 0.933 ± 0.009 | 0.531 ± 0.010 | 0.930 ± 0.010 |
| Perforant path, 25% kept | 0.919 ± 0.175 | 2.638 ± 0.088 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.919 ± 0.175 | 2.638 ± 0.088 | 2.933 ± 0.137 | 1.597 ± 0.052 | 0.238 ± 0.291 | 2.945 ± 0.174 | 2.695 ± 0.300 | 1.478 ± 0.157 | 0.789 ± 0.016 | 0.518 ± 0.020 | 0.781 ± 0.018 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### e9_ec, R3s (self-support of the starting state), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.219 ± 0.040 | 0.762 ± 0.022 | 0.000 ± 0.000 | 0.322 ± 0.044 | 0.261 ± 0.048 | 0.199 ± 0.044 | 0.167 ± 0.042 | 0.147 ± 0.035 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.008 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.157 ± 0.024 | 0.604 ± 0.014 | 0.000 ± 0.000 | 0.253 ± 0.028 | 0.198 ± 0.029 | 0.130 ± 0.025 | 0.107 ± 0.030 | 0.099 ± 0.029 |
| Perforant path, 50% kept | 0.067 ± 0.016 | 0.321 ± 0.018 | 0.000 ± 0.000 | 0.138 ± 0.023 | 0.088 ± 0.016 | 0.049 ± 0.019 | 0.037 ± 0.019 | 0.024 ± 0.014 |
| Perforant path, 25% kept | 0.010 ± 0.004 | 0.015 ± 0.007 | 0.000 ± 0.000 | 0.027 ± 0.010 | 0.011 ± 0.006 | 0.006 ± 0.005 | 0.003 ± 0.003 | 0.002 ± 0.002 |
| No CA1 | 0.219 ± 0.040 | 0.762 ± 0.022 | 0.000 ± 0.000 | 0.322 ± 0.044 | 0.261 ± 0.048 | 0.199 ± 0.044 | 0.167 ± 0.042 | 0.147 ± 0.035 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 76.2 ± 2.2 | 22.5 ± 2.3 | 1.3 ± 0.4 | 0.0 ± 0.0 | 38.4 ± 5.3 | 61.6 ± 5.3 | 0.0 ± 0.0 | 16.5 ± 2.6 | 83.5 ± 2.6 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 0.8 ± 0.4 | 99.2 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 60.4 ± 1.4 | 36.1 ± 1.3 | 3.5 ± 0.5 | 0.0 ± 0.0 | 23.3 ± 3.8 | 76.7 ± 3.8 | 0.0 ± 0.0 | 7.5 ± 1.7 | 92.5 ± 1.7 |
| Perforant path, 50% kept | 32.1 ± 1.8 | 55.7 ± 2.4 | 12.2 ± 1.9 | 0.0 ± 0.0 | 8.8 ± 1.8 | 91.2 ± 1.8 | 0.0 ± 0.0 | 2.1 ± 0.7 | 97.9 ± 0.7 |
| Perforant path, 25% kept | 1.5 ± 0.7 | 43.3 ± 2.3 | 55.2 ± 2.2 | 0.0 ± 0.0 | 1.0 ± 0.4 | 99.0 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.1 | 100.0 ± 0.1 |
| No CA1 | 76.2 ± 2.2 | 22.5 ± 2.3 | 1.3 ± 0.4 | 0.0 ± 0.0 | 38.4 ± 5.3 | 61.6 ± 5.3 | 0.0 ± 0.0 | 16.5 ± 2.6 | 83.5 ± 2.6 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 48.7 ± 5.3 | 42.6 ± 5.8 | 36.4 ± 5.8 | 33.2 ± 5.7 | 31.2 ± 4.9 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 32.8 ± 3.9 | 27.3 ± 4.1 | 20.5 ± 4.1 | 18.2 ± 4.0 | 17.5 ± 4.0 |
| Perforant path, 50% kept | 15.9 ± 2.5 | 10.9 ± 1.7 | 6.9 ± 2.1 | 5.8 ± 1.9 | 4.4 ± 1.5 |
| Perforant path, 25% kept | 2.7 ± 1.0 | 1.1 ± 0.6 | 0.6 ± 0.5 | 0.3 ± 0.2 | 0.2 ± 0.2 |
| No CA1 | 48.7 ± 5.3 | 42.6 ± 5.8 | 36.4 ± 5.8 | 33.2 ± 5.7 | 31.2 ± 4.9 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.811 ± 0.073 | 1.192 ± 0.037 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.260 ± 0.073 | 1.417 ± 0.037 | 3.192 ± 0.145 | -0.620 ± 0.084 | 0.680 ± 0.104 | 0.636 ± 0.111 | 2.512 ± 0.130 | -0.960 ± 0.111 | 0.989 ± 0.003 | 0.721 ± 0.020 | 0.987 ± 0.003 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.657 ± 0.263 | 2.769 ± 0.132 | -0.449 ± 0.000 | 3.322 ± 0.000 | 1.106 ± 0.263 | 2.994 ± 0.132 | 0.000 ± 0.000 | -3.098 ± 0.000 | 0.449 ± 0.000 | -3.322 ± 0.000 | -0.449 ± 0.000 | -3.322 ± 0.000 | 0.921 ± 0.011 | 0.327 ± 0.025 | 0.937 ± 0.011 |
| Perforant path, 75% kept | 3.361 ± 0.037 | 1.417 ± 0.019 | -0.449 ± 0.000 | 3.322 ± 0.000 | 3.810 ± 0.037 | 1.641 ± 0.019 | 3.246 ± 0.136 | -0.181 ± 0.069 | 0.707 ± 0.067 | 1.088 ± 0.117 | 2.539 ± 0.139 | -0.534 ± 0.068 | 0.975 ± 0.003 | 0.761 ± 0.013 | 0.968 ± 0.004 |
| Perforant path, 50% kept | 2.633 ± 0.050 | 1.781 ± 0.025 | -0.449 ± 0.000 | 3.322 ± 0.000 | 3.082 ± 0.050 | 2.006 ± 0.025 | 3.215 ± 0.195 | 0.440 ± 0.106 | 0.687 ± 0.167 | 1.704 ± 0.123 | 2.528 ± 0.148 | 0.096 ± 0.071 | 0.933 ± 0.009 | 0.807 ± 0.014 | 0.904 ± 0.014 |
| Perforant path, 25% kept | 0.919 ± 0.175 | 2.638 ± 0.088 | -0.449 ± 0.000 | 3.322 ± 0.000 | 1.368 ± 0.175 | 2.863 ± 0.088 | 2.933 ± 0.137 | 1.597 ± 0.052 | 0.714 ± 0.203 | 2.706 ± 0.093 | 2.218 ± 0.164 | 1.240 ± 0.089 | 0.789 ± 0.016 | 0.901 ± 0.010 | 0.613 ± 0.020 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### e9_ec, each arm with its own thresholds, R1 (CA1 comparator), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.054 ± 0.022 | 0.740 ± 0.018 | 0.025 ± 0.003 | 0.119 ± 0.034 | 0.141 ± 0.031 | 0.063 ± 0.029 | -0.002 ± 0.022 | -0.050 ± 0.015 |
| No CA3 recurrent connections | 0.089 ± 0.038 | 0.765 ± 0.018 | 0.006 ± 0.002 | 0.198 ± 0.048 | 0.150 ± 0.045 | 0.091 ± 0.040 | 0.042 ± 0.037 | -0.037 ± 0.030 |
| No CA3 (EC to CA1 only) | 0.536 ± 0.018 | 0.742 ± 0.018 | 0.026 ± 0.003 | 0.614 ± 0.018 | 0.721 ± 0.019 | 0.644 ± 0.020 | 0.478 ± 0.030 | 0.224 ± 0.021 |
| No DG | 0.000 ± 0.000 | 0.530 ± 0.042 | 0.350 ± 0.018 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.024 ± 0.027 | 0.740 ± 0.019 | 0.024 ± 0.004 | 0.083 ± 0.030 | 0.110 ± 0.034 | 0.029 ± 0.032 | -0.032 ± 0.029 | -0.071 ± 0.027 |
| Perforant path, 50% kept | 0.017 ± 0.024 | 0.738 ± 0.019 | 0.022 ± 0.003 | 0.072 ± 0.022 | 0.094 ± 0.031 | 0.021 ± 0.029 | -0.029 ± 0.025 | -0.073 ± 0.022 |
| Perforant path, 25% kept | 0.003 ± 0.024 | 0.758 ± 0.013 | 0.021 ± 0.003 | 0.028 ± 0.029 | 0.060 ± 0.033 | 0.010 ± 0.029 | -0.020 ± 0.028 | -0.065 ± 0.021 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### e9_ec, each arm with its own thresholds, R2 (final-state support), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.000 ± 0.000 | 0.418 ± 0.035 | 0.396 ± 0.035 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.355 ± 0.085 | 0.223 ± 0.087 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.441 ± 0.041 | 0.396 ± 0.049 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.465 ± 0.045 | 0.379 ± 0.041 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.435 ± 0.037 | 0.398 ± 0.038 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### e9_ec, each arm with its own thresholds, R3 (starting-state familiarity), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.401 ± 0.052 | 0.765 ± 0.021 | 0.000 ± 0.000 | 0.483 ± 0.051 | 0.443 ± 0.057 | 0.387 ± 0.051 | 0.351 ± 0.050 | 0.339 ± 0.057 |
| No DG | 0.000 ± 0.000 | -0.101 ± 0.022 | 1.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.464 ± 0.034 | 0.758 ± 0.023 | 0.000 ± 0.000 | 0.542 ± 0.037 | 0.507 ± 0.027 | 0.444 ± 0.030 | 0.422 ± 0.043 | 0.405 ± 0.042 |
| Perforant path, 50% kept | 0.521 ± 0.039 | 0.763 ± 0.022 | 0.009 ± 0.004 | 0.571 ± 0.040 | 0.558 ± 0.036 | 0.505 ± 0.039 | 0.487 ± 0.047 | 0.481 ± 0.046 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.165 ± 0.028 | 0.992 ± 0.003 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### e9_ec, each arm with its own thresholds, R3s (self-support of the starting state), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.219 ± 0.040 | 0.762 ± 0.022 | 0.000 ± 0.000 | 0.322 ± 0.044 | 0.261 ± 0.048 | 0.199 ± 0.044 | 0.167 ± 0.042 | 0.147 ± 0.035 |
| No DG | -0.247 ± 0.046 | 0.785 ± 0.015 | 0.000 ± 0.000 | -0.242 ± 0.046 | -0.249 ± 0.044 | -0.245 ± 0.048 | -0.244 ± 0.052 | -0.256 ± 0.054 |
| Perforant path, 75% kept | 0.289 ± 0.030 | 0.761 ± 0.024 | 0.000 ± 0.000 | 0.389 ± 0.026 | 0.329 ± 0.026 | 0.274 ± 0.034 | 0.238 ± 0.040 | 0.216 ± 0.041 |
| Perforant path, 50% kept | 0.385 ± 0.029 | 0.760 ± 0.025 | 0.001 ± 0.001 | 0.469 ± 0.025 | 0.429 ± 0.031 | 0.360 ± 0.032 | 0.339 ± 0.040 | 0.328 ± 0.042 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.352 ± 0.028 | 0.968 ± 0.006 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### e9_ec, older adults' criteria, R1 (CA1 comparator), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 75.6 ± 1.8 | 24.2 ± 1.8 | 0.2 ± 0.1 | 2.6 ± 0.3 | 32.2 ± 3.1 | 65.2 ± 3.4 | 0.0 ± 0.0 | 32.4 ± 1.5 | 67.6 ± 1.5 |
| Perforant path, 75% kept | 75.6 ± 1.8 | 24.1 ± 1.8 | 0.3 ± 0.2 | 2.5 ± 0.4 | 29.3 ± 2.8 | 68.2 ± 3.1 | 0.0 ± 0.0 | 32.9 ± 1.8 | 67.1 ± 1.8 |
| Perforant path, 50% kept | 75.5 ± 1.9 | 23.3 ± 1.8 | 1.2 ± 0.6 | 2.3 ± 0.3 | 29.9 ± 3.1 | 67.8 ± 3.3 | 0.0 ± 0.0 | 33.0 ± 1.9 | 67.0 ± 1.9 |
| Perforant path, 25% kept | 77.3 ± 1.8 | 16.4 ± 1.5 | 6.4 ± 1.0 | 2.3 ± 0.3 | 33.1 ± 3.0 | 64.6 ± 3.0 | 0.0 ± 0.0 | 35.9 ± 2.6 | 64.1 ± 2.6 |

### e9_ec, older adults' criteria, R2 (final-state support), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 80.6 ± 1.5 | 0.0 ± 0.0 | 19.4 ± 1.5 | 41.4 ± 4.2 | 0.0 ± 0.0 | 58.6 ± 4.2 | 39.2 ± 3.9 | 0.0 ± 0.0 | 60.8 ± 3.9 |
| Perforant path, 75% kept | 80.8 ± 1.6 | 0.0 ± 0.0 | 19.2 ± 1.6 | 41.0 ± 5.2 | 0.0 ± 0.0 | 59.0 ± 5.2 | 37.2 ± 4.4 | 0.0 ± 0.0 | 62.8 ± 4.4 |
| Perforant path, 50% kept | 80.9 ± 1.6 | 0.0 ± 0.0 | 19.1 ± 1.6 | 39.6 ± 3.7 | 0.0 ± 0.0 | 60.4 ± 3.7 | 34.8 ± 4.9 | 0.0 ± 0.0 | 65.2 ± 4.9 |
| Perforant path, 25% kept | 79.8 ± 1.9 | 0.0 ± 0.0 | 20.2 ± 1.9 | 42.4 ± 4.4 | 0.0 ± 0.0 | 57.6 ± 4.4 | 37.3 ± 5.4 | 0.0 ± 0.0 | 62.7 ± 5.4 |

### e9_ec, older adults' criteria, R3 (starting-state familiarity), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 77.3 ± 2.0 | 19.9 ± 2.0 | 2.8 ± 0.4 | 0.0 ± 0.0 | 68.5 ± 5.2 | 31.5 ± 5.2 | 0.0 ± 0.0 | 23.9 ± 2.9 | 76.1 ± 2.9 |
| Perforant path, 75% kept | 77.0 ± 2.3 | 16.9 ± 1.7 | 6.1 ± 0.9 | 0.0 ± 0.0 | 73.4 ± 4.1 | 26.6 ± 4.1 | 0.0 ± 0.0 | 22.5 ± 2.8 | 77.5 ± 2.8 |
| Perforant path, 50% kept | 77.6 ± 2.1 | 8.4 ± 0.9 | 14.1 ± 2.1 | 1.7 ± 0.6 | 75.5 ± 3.0 | 22.7 ± 3.3 | 0.1 ± 0.1 | 21.9 ± 1.8 | 78.0 ± 1.7 |
| Perforant path, 25% kept | 77.3 ± 2.4 | 0.0 ± 0.0 | 22.7 ± 2.4 | 99.3 ± 0.3 | 0.0 ± 0.0 | 0.7 ± 0.3 | 62.0 ± 1.9 | 0.0 ± 0.0 | 38.0 ± 1.9 |

### e9_ec, older adults' criteria, R3s (self-support of the starting state), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 77.0 ± 2.2 | 21.8 ± 2.1 | 1.2 ± 0.4 | 0.0 ± 0.0 | 51.7 ± 5.3 | 48.3 ± 5.3 | 0.0 ± 0.0 | 24.1 ± 2.7 | 75.9 ± 2.7 |
| Perforant path, 75% kept | 77.3 ± 2.2 | 19.7 ± 2.2 | 3.0 ± 0.4 | 0.0 ± 0.0 | 57.3 ± 4.6 | 42.7 ± 4.6 | 0.0 ± 0.0 | 21.8 ± 2.4 | 78.2 ± 2.4 |
| Perforant path, 50% kept | 77.6 ± 2.4 | 13.8 ± 1.3 | 8.7 ± 1.3 | 0.1 ± 0.1 | 66.5 ± 2.8 | 33.4 ± 2.8 | 0.0 ± 0.0 | 22.2 ± 3.1 | 77.8 ± 3.1 |
| Perforant path, 25% kept | 77.1 ± 2.5 | 0.0 ± 0.0 | 22.9 ± 2.5 | 97.5 ± 0.5 | 0.0 ± 0.0 | 2.5 ± 0.5 | 44.7 ± 1.9 | 0.0 ± 0.0 | 55.3 ± 1.9 |

## E9's model at 1.9 units (reproduction control)

### e9_dg1.9, R1 (CA1 comparator), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.141 ± 0.018 | 0.740 ± 0.019 | 0.000 ± 0.000 | 0.449 ± 0.047 | 0.258 ± 0.042 | 0.144 ± 0.055 | -0.021 ± 0.041 | -0.088 ± 0.038 |
| No CA3 recurrent connections | 0.047 ± 0.033 | 0.160 ± 0.022 | 0.000 ± 0.000 | 0.210 ± 0.072 | 0.148 ± 0.057 | 0.060 ± 0.051 | -0.019 ± 0.035 | -0.153 ± 0.067 |
| No CA3 (EC to CA1 only) | 0.064 ± 0.024 | 0.743 ± 0.018 | 0.000 ± 0.000 | 0.209 ± 0.022 | 0.162 ± 0.028 | 0.100 ± 0.058 | -0.004 ± 0.044 | -0.132 ± 0.060 |
| No DG | 0.013 ± 0.034 | 0.274 ± 0.025 | 0.000 ± 0.000 | 0.147 ± 0.058 | 0.114 ± 0.071 | 0.028 ± 0.037 | -0.055 ± 0.050 | -0.166 ± 0.059 |
| Perforant path, 75% kept | 0.132 ± 0.024 | 0.740 ± 0.019 | 0.000 ± 0.000 | 0.419 ± 0.039 | 0.232 ± 0.060 | 0.134 ± 0.051 | -0.019 ± 0.042 | -0.073 ± 0.039 |
| Perforant path, 50% kept | 0.135 ± 0.029 | 0.739 ± 0.019 | 0.000 ± 0.000 | 0.401 ± 0.051 | 0.231 ± 0.036 | 0.135 ± 0.067 | 0.001 ± 0.046 | -0.064 ± 0.040 |
| Perforant path, 25% kept | 0.105 ± 0.027 | 0.730 ± 0.019 | 0.000 ± 0.000 | 0.353 ± 0.045 | 0.167 ± 0.061 | 0.093 ± 0.058 | -0.018 ± 0.027 | -0.044 ± 0.033 |
| No CA1 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 74.0 ± 1.9 | 25.9 ± 1.9 | 0.1 ± 0.1 | 0.0 ± 0.0 | 35.9 ± 1.0 | 64.1 ± 1.0 | 0.0 ± 0.0 | 21.8 ± 1.7 | 78.2 ± 1.7 |
| No CA3 recurrent connections | 16.0 ± 2.2 | 82.1 ± 2.0 | 1.9 ± 0.6 | 0.0 ± 0.0 | 47.3 ± 2.9 | 52.7 ± 2.9 | 0.0 ± 0.0 | 42.6 ± 2.2 | 57.4 ± 2.2 |
| No CA3 (EC to CA1 only) | 74.3 ± 1.8 | 25.7 ± 1.8 | 0.0 ± 0.0 | 0.0 ± 0.0 | 84.3 ± 1.4 | 15.7 ± 1.4 | 0.0 ± 0.0 | 77.9 ± 1.9 | 22.1 ± 1.9 |
| No DG | 27.4 ± 2.5 | 56.7 ± 3.4 | 15.9 ± 1.8 | 0.0 ± 0.0 | 38.4 ± 2.4 | 61.6 ± 2.4 | 0.0 ± 0.0 | 37.1 ± 2.6 | 62.9 ± 2.6 |
| Perforant path, 75% kept | 74.0 ± 1.9 | 25.9 ± 1.9 | 0.1 ± 0.2 | 0.0 ± 0.0 | 33.7 ± 1.7 | 66.3 ± 1.7 | 0.0 ± 0.0 | 20.5 ± 2.0 | 79.5 ± 2.0 |
| Perforant path, 50% kept | 73.9 ± 1.9 | 25.7 ± 1.9 | 0.3 ± 0.3 | 0.0 ± 0.0 | 31.9 ± 1.9 | 68.1 ± 1.9 | 0.0 ± 0.0 | 18.4 ± 1.6 | 81.6 ± 1.6 |
| Perforant path, 25% kept | 73.0 ± 1.9 | 25.3 ± 2.0 | 1.7 ± 0.6 | 0.0 ± 0.0 | 26.6 ± 1.4 | 73.4 ± 1.4 | 0.0 ± 0.0 | 16.1 ± 1.5 | 83.9 ± 1.5 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 66.7 ± 4.6 | 47.6 ± 4.2 | 36.2 ± 5.0 | 19.7 ± 3.8 | 13.0 ± 4.2 |
| No CA3 recurrent connections | 63.7 ± 7.7 | 57.4 ± 4.7 | 48.7 ± 4.9 | 40.7 ± 4.1 | 27.3 ± 6.0 |
| No CA3 (EC to CA1 only) | 98.8 ± 1.2 | 94.1 ± 1.4 | 87.9 ± 6.0 | 77.5 ± 4.4 | 64.7 ± 4.7 |
| No DG | 51.8 ± 5.9 | 48.6 ± 5.6 | 40.0 ± 3.4 | 31.6 ± 5.1 | 20.5 ± 4.7 |
| Perforant path, 75% kept | 62.4 ± 4.3 | 43.7 ± 5.4 | 34.0 ± 5.0 | 18.6 ± 3.9 | 13.2 ± 3.1 |
| Perforant path, 50% kept | 58.5 ± 4.6 | 41.5 ± 2.9 | 31.9 ± 6.6 | 18.6 ± 3.6 | 12.1 ± 3.7 |
| Perforant path, 25% kept | 51.4 ± 4.4 | 32.8 ± 5.1 | 25.4 ± 5.4 | 14.3 ± 1.9 | 11.6 ± 3.2 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.741 ± 0.058 | 1.227 ± 0.029 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.741 ± 0.058 | 1.227 ± 0.029 | 3.755 ± 0.188 | -1.101 ± 0.111 | 0.417 ± 0.059 | 0.568 ± 0.034 | 3.338 ± 0.204 | -1.309 ± 0.098 | 0.999 ± 0.001 | 0.602 ± 0.008 | 0.999 ± 0.001 |
| No CA3 recurrent connections | 2.101 ± 0.090 | 2.047 ± 0.045 | 0.000 ± 0.000 | 3.098 ± 0.000 | 2.101 ± 0.090 | 2.047 ± 0.045 | 2.252 ± 0.169 | -0.941 ± 0.052 | 0.119 ± 0.083 | 0.126 ± 0.051 | 2.133 ± 0.164 | -1.000 ± 0.064 | 0.977 ± 0.005 | 0.535 ± 0.018 | 0.974 ± 0.006 |
| No CA3 (EC to CA1 only) | 3.749 ± 0.055 | 1.224 ± 0.027 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.749 ± 0.055 | 1.224 ± 0.027 | 2.330 ± 0.065 | -1.933 ± 0.033 | 0.239 ± 0.087 | -0.888 ± 0.044 | 2.091 ± 0.058 | -2.052 ± 0.029 | 1.000 ± 0.000 | 0.570 ± 0.017 | 1.000 ± 0.000 |
| No DG | 2.496 ± 0.074 | 1.850 ± 0.037 | 0.000 ± 0.000 | 3.098 ± 0.000 | 2.496 ± 0.074 | 1.850 ± 0.037 | 1.327 ± 0.133 | -0.335 ± 0.027 | 0.034 ± 0.091 | 0.311 ± 0.047 | 1.293 ± 0.103 | -0.352 ± 0.046 | 0.859 ± 0.018 | 0.512 ± 0.019 | 0.854 ± 0.014 |
| Perforant path, 75% kept | 3.741 ± 0.058 | 1.227 ± 0.029 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.741 ± 0.058 | 1.227 ± 0.029 | 3.750 ± 0.265 | -1.052 ± 0.105 | 0.403 ± 0.081 | 0.622 ± 0.045 | 3.347 ± 0.254 | -1.253 ± 0.105 | 0.999 ± 0.001 | 0.592 ± 0.017 | 0.999 ± 0.002 |
| Perforant path, 50% kept | 3.739 ± 0.058 | 1.228 ± 0.029 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.739 ± 0.058 | 1.228 ± 0.029 | 3.649 ± 0.341 | -0.926 ± 0.149 | 0.429 ± 0.095 | 0.684 ± 0.032 | 3.220 ± 0.292 | -1.141 ± 0.173 | 0.998 ± 0.002 | 0.591 ± 0.011 | 0.997 ± 0.002 |
| Perforant path, 25% kept | 3.711 ± 0.058 | 1.242 ± 0.029 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.711 ± 0.058 | 1.242 ± 0.029 | 3.108 ± 0.161 | -0.564 ± 0.085 | 0.364 ± 0.096 | 0.807 ± 0.024 | 2.743 ± 0.172 | -0.747 ± 0.071 | 0.990 ± 0.004 | 0.570 ± 0.023 | 0.988 ± 0.004 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### e9_dg1.9, R1 (CA1 comparator), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.264 ± 0.026 | 0.740 ± 0.019 | 0.044 ± 0.004 | 0.335 ± 0.026 | 0.416 ± 0.027 | 0.293 ± 0.036 | 0.184 ± 0.034 | 0.091 ± 0.037 |
| No CA3 recurrent connections | 0.255 ± 0.027 | 0.160 ± 0.022 | 0.000 ± 0.000 | 0.424 ± 0.033 | 0.346 ± 0.030 | 0.261 ± 0.037 | 0.179 ± 0.033 | 0.063 ± 0.023 |
| No CA3 (EC to CA1 only) | 0.175 ± 0.021 | 0.743 ± 0.018 | 0.026 ± 0.003 | 0.086 ± 0.024 | 0.212 ± 0.022 | 0.211 ± 0.022 | 0.206 ± 0.021 | 0.162 ± 0.024 |
| No DG | 0.078 ± 0.027 | 0.274 ± 0.025 | 0.000 ± 0.000 | 0.086 ± 0.028 | 0.093 ± 0.024 | 0.098 ± 0.030 | 0.088 ± 0.034 | 0.025 ± 0.025 |
| Perforant path, 75% kept | 0.255 ± 0.024 | 0.740 ± 0.019 | 0.044 ± 0.005 | 0.337 ± 0.025 | 0.423 ± 0.033 | 0.275 ± 0.031 | 0.173 ± 0.032 | 0.069 ± 0.027 |
| Perforant path, 50% kept | 0.270 ± 0.018 | 0.739 ± 0.019 | 0.045 ± 0.004 | 0.359 ± 0.016 | 0.442 ± 0.022 | 0.294 ± 0.034 | 0.174 ± 0.034 | 0.078 ± 0.027 |
| Perforant path, 25% kept | 0.300 ± 0.022 | 0.730 ± 0.019 | 0.046 ± 0.004 | 0.383 ± 0.022 | 0.475 ± 0.022 | 0.333 ± 0.027 | 0.206 ± 0.034 | 0.105 ± 0.033 |
| No CA1 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 74.0 ± 1.9 | 25.9 ± 1.9 | 0.1 ± 0.1 | 4.4 ± 0.4 | 48.2 ± 3.1 | 47.4 ± 3.3 | 0.0 ± 0.0 | 21.8 ± 1.7 | 78.2 ± 1.7 |
| No CA3 recurrent connections | 16.0 ± 2.2 | 82.1 ± 2.0 | 1.9 ± 0.6 | 0.0 ± 0.0 | 68.1 ± 1.8 | 31.9 ± 1.8 | 0.0 ± 0.0 | 42.6 ± 2.2 | 57.4 ± 2.2 |
| No CA3 (EC to CA1 only) | 74.3 ± 1.8 | 25.7 ± 1.8 | 0.0 ± 0.0 | 2.6 ± 0.3 | 95.4 ± 0.4 | 2.0 ± 0.3 | 0.0 ± 0.0 | 77.9 ± 1.9 | 22.1 ± 1.9 |
| No DG | 27.4 ± 2.5 | 56.7 ± 3.4 | 15.9 ± 1.8 | 0.0 ± 0.0 | 45.0 ± 1.9 | 55.0 ± 1.9 | 0.0 ± 0.0 | 37.1 ± 2.6 | 62.9 ± 2.6 |
| Perforant path, 75% kept | 74.0 ± 1.9 | 25.9 ± 1.9 | 0.1 ± 0.2 | 4.4 ± 0.5 | 46.0 ± 2.7 | 49.5 ± 3.0 | 0.0 ± 0.0 | 20.5 ± 2.0 | 79.5 ± 2.0 |
| Perforant path, 50% kept | 73.9 ± 1.9 | 25.7 ± 1.9 | 0.3 ± 0.3 | 4.5 ± 0.4 | 45.4 ± 1.9 | 50.1 ± 2.2 | 0.0 ± 0.0 | 18.4 ± 1.6 | 81.6 ± 1.6 |
| Perforant path, 25% kept | 73.0 ± 1.9 | 25.3 ± 2.0 | 1.7 ± 0.6 | 4.6 ± 0.4 | 46.1 ± 1.6 | 49.3 ± 1.8 | 0.0 ± 0.0 | 16.1 ± 1.5 | 83.9 ± 1.5 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 20.8 ± 1.9 | 0.9 ± 0.5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 12.9 ± 1.5 | 0.1 ± 0.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 21.2 ± 2.3 | 1.0 ± 0.6 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 21.6 ± 1.8 | 1.0 ± 0.6 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 21.9 ± 1.6 | 1.1 ± 0.7 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 55.4 ± 2.2 | 63.4 ± 3.4 | 51.2 ± 4.0 | 40.2 ± 4.3 | 30.9 ± 3.9 |
| No CA3 recurrent connections | 85.0 ± 1.8 | 77.3 ± 2.2 | 68.7 ± 3.1 | 60.5 ± 2.1 | 49.0 ± 2.6 |
| No CA3 (EC to CA1 only) | 86.5 ± 1.6 | 99.1 ± 0.5 | 99.0 ± 0.4 | 98.5 ± 0.5 | 94.1 ± 1.0 |
| No DG | 45.8 ± 2.1 | 46.4 ± 2.2 | 47.0 ± 2.1 | 46.0 ± 2.7 | 39.7 ± 1.6 |
| Perforant path, 75% kept | 54.2 ± 2.0 | 62.8 ± 3.3 | 48.0 ± 3.9 | 37.8 ± 3.4 | 27.4 ± 3.2 |
| Perforant path, 50% kept | 54.4 ± 1.9 | 62.7 ± 3.1 | 47.8 ± 3.2 | 35.9 ± 3.2 | 26.2 ± 2.3 |
| Perforant path, 25% kept | 54.4 ± 1.8 | 63.6 ± 2.0 | 49.4 ± 2.1 | 36.7 ± 2.5 | 26.6 ± 3.2 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.741 ± 0.058 | 1.227 ± 0.029 | 1.387 ± 0.047 | 2.404 ± 0.023 | 2.354 ± 0.084 | 0.534 ± 0.032 | 3.755 ± 0.188 | -1.101 ± 0.111 | 0.842 ± 0.069 | 0.356 ± 0.063 | 2.914 ± 0.217 | -1.521 ± 0.107 | 0.999 ± 0.001 | 0.669 ± 0.030 | 0.966 ± 0.003 |
| No CA3 recurrent connections | 2.101 ± 0.090 | 2.047 ± 0.045 | -0.419 ± 0.095 | 3.307 ± 0.048 | 2.519 ± 0.142 | 2.257 ± 0.060 | 2.252 ± 0.169 | -0.941 ± 0.052 | 0.656 ± 0.073 | -0.143 ± 0.040 | 1.596 ± 0.152 | -1.269 ± 0.060 | 0.977 ± 0.005 | 0.686 ± 0.017 | 0.952 ± 0.007 |
| No CA3 (EC to CA1 only) | 3.749 ± 0.055 | 1.224 ± 0.027 | 1.154 ± 0.053 | 2.521 ± 0.026 | 2.595 ± 0.077 | 0.647 ± 0.038 | 2.330 ± 0.065 | -1.933 ± 0.033 | 1.289 ± 0.124 | -1.413 ± 0.032 | 1.041 ± 0.074 | -2.578 ± 0.037 | 1.000 ± 0.000 | 0.865 ± 0.009 | 0.977 ± 0.003 |
| No DG | 2.496 ± 0.074 | 1.850 ± 0.037 | -0.449 ± 0.000 | 3.322 ± 0.000 | 2.944 ± 0.074 | 2.074 ± 0.037 | 1.327 ± 0.133 | -0.335 ± 0.027 | 0.202 ± 0.069 | 0.228 ± 0.048 | 1.125 ± 0.103 | -0.436 ± 0.036 | 0.859 ± 0.018 | 0.563 ± 0.020 | 0.836 ± 0.016 |
| Perforant path, 75% kept | 3.741 ± 0.058 | 1.227 ± 0.029 | 1.395 ± 0.059 | 2.400 ± 0.030 | 2.345 ± 0.092 | 0.530 ± 0.036 | 3.750 ± 0.265 | -1.052 ± 0.105 | 0.835 ± 0.075 | 0.406 ± 0.063 | 2.915 ± 0.250 | -1.469 ± 0.115 | 0.999 ± 0.001 | 0.661 ± 0.027 | 0.965 ± 0.003 |
| Perforant path, 50% kept | 3.739 ± 0.058 | 1.228 ± 0.029 | 1.405 ± 0.043 | 2.396 ± 0.021 | 2.334 ± 0.080 | 0.526 ± 0.031 | 3.649 ± 0.341 | -0.926 ± 0.149 | 0.896 ± 0.063 | 0.451 ± 0.048 | 2.753 ± 0.339 | -1.374 ± 0.150 | 0.998 ± 0.002 | 0.668 ± 0.025 | 0.963 ± 0.004 |
| Perforant path, 25% kept | 3.711 ± 0.058 | 1.242 ± 0.029 | 1.415 ± 0.039 | 2.391 ± 0.020 | 2.297 ± 0.074 | 0.535 ± 0.033 | 3.108 ± 0.161 | -0.564 ± 0.085 | 1.008 ± 0.079 | 0.485 ± 0.037 | 2.100 ± 0.131 | -1.069 ± 0.092 | 0.990 ± 0.004 | 0.699 ± 0.019 | 0.952 ± 0.004 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### e9_dg1.9, R2 (final-state support), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.419 ± 0.047 | 0.434 ± 0.032 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.001 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.423 ± 0.037 | 0.421 ± 0.037 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.436 ± 0.038 | 0.407 ± 0.033 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.422 ± 0.038 | 0.394 ± 0.028 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.419 ± 0.047 | 0.434 ± 0.032 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 79.6 ± 1.4 | 0.0 ± 0.0 | 20.4 ± 1.4 | 43.4 ± 3.2 | 0.0 ± 0.0 | 56.6 ± 3.2 | 37.7 ± 4.7 | 0.0 ± 0.0 | 62.3 ± 4.7 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 0.0 ± 0.1 | 0.0 ± 0.0 | 100.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 79.5 ± 1.4 | 0.0 ± 0.0 | 20.5 ± 1.4 | 42.1 ± 3.7 | 0.0 ± 0.0 | 57.9 ± 3.7 | 37.3 ± 3.8 | 0.0 ± 0.0 | 62.7 ± 3.8 |
| Perforant path, 50% kept | 79.4 ± 1.5 | 0.0 ± 0.0 | 20.6 ± 1.5 | 40.7 ± 3.3 | 0.0 ± 0.0 | 59.3 ± 3.3 | 35.8 ± 3.6 | 0.0 ± 0.0 | 64.2 ± 3.6 |
| Perforant path, 25% kept | 78.6 ± 1.6 | 0.0 ± 0.0 | 21.4 ± 1.6 | 39.4 ± 2.8 | 0.0 ± 0.0 | 60.6 ± 2.8 | 36.4 ± 4.4 | 0.0 ± 0.0 | 63.6 ± 4.4 |
| No CA1 | 79.6 ± 1.4 | 0.0 ± 0.0 | 20.4 ± 1.4 | 43.4 ± 3.2 | 0.0 ± 0.0 | 56.6 ± 3.2 | 37.7 ± 4.7 | 0.0 ± 0.0 | 62.3 ± 4.7 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 48.1 ± 4.8 | 43.8 ± 3.3 | 43.0 ± 5.6 | 42.4 ± 6.6 | 41.1 ± 6.7 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 47.0 ± 6.8 | 41.6 ± 5.9 | 42.1 ± 3.9 | 40.2 ± 6.3 | 40.5 ± 5.8 |
| Perforant path, 50% kept | 43.8 ± 2.8 | 40.6 ± 5.0 | 39.9 ± 4.7 | 40.5 ± 6.8 | 39.0 ± 5.3 |
| Perforant path, 25% kept | 41.6 ± 5.7 | 40.8 ± 7.6 | 37.9 ± 4.5 | 37.4 ± 4.2 | 40.0 ± 5.6 |
| No CA1 | 48.1 ± 4.8 | 43.8 ± 3.3 | 43.0 ± 5.6 | 42.4 ± 6.6 | 41.1 ± 6.7 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 1.141 ± 0.128 | -0.255 ± 0.071 | 0.151 ± 0.109 | 0.241 ± 0.091 | 0.991 ± 0.084 | -0.330 ± 0.055 | 1.141 ± 0.128 | -0.255 ± 0.071 | 0.151 ± 0.109 | 0.241 ± 0.091 | 0.991 ± 0.084 | -0.330 ± 0.055 | 0.784 ± 0.022 | 0.541 ± 0.023 | 0.746 ± 0.018 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.051 ± 0.162 | 3.072 ± 0.081 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.051 ± 0.162 | 3.072 ± 0.081 | 0.051 ± 0.162 | 3.072 ± 0.081 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.051 ± 0.162 | 3.072 ± 0.081 | 0.821 ± 0.016 | 0.503 ± 0.011 | 0.819 ± 0.016 |
| Perforant path, 75% kept | 1.150 ± 0.101 | -0.249 ± 0.062 | 0.125 ± 0.105 | 0.263 ± 0.082 | 1.024 ± 0.091 | -0.312 ± 0.061 | 1.150 ± 0.101 | -0.249 ± 0.062 | 0.125 ± 0.105 | 0.263 ± 0.082 | 1.024 ± 0.091 | -0.312 ± 0.061 | 0.783 ± 0.019 | 0.532 ± 0.026 | 0.754 ± 0.019 |
| Perforant path, 50% kept | 1.184 ± 0.109 | -0.228 ± 0.054 | 0.127 ± 0.086 | 0.300 ± 0.080 | 1.057 ± 0.086 | -0.292 ± 0.057 | 1.184 ± 0.109 | -0.228 ± 0.054 | 0.127 ± 0.086 | 0.300 ± 0.080 | 1.057 ± 0.086 | -0.292 ± 0.057 | 0.793 ± 0.017 | 0.536 ± 0.017 | 0.761 ± 0.018 |
| Perforant path, 25% kept | 1.142 ± 0.103 | -0.221 ± 0.077 | 0.081 ± 0.085 | 0.310 ± 0.089 | 1.061 ± 0.058 | -0.261 ± 0.059 | 1.142 ± 0.103 | -0.221 ± 0.077 | 0.081 ± 0.085 | 0.310 ± 0.089 | 1.061 ± 0.058 | -0.261 ± 0.059 | 0.788 ± 0.018 | 0.519 ± 0.017 | 0.769 ± 0.017 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### e9_dg1.9, R2 (final-state support), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.419 ± 0.047 | 0.429 ± 0.021 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.001 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.423 ± 0.037 | 0.450 ± 0.026 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.436 ± 0.038 | 0.470 ± 0.023 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.422 ± 0.038 | 0.478 ± 0.024 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.419 ± 0.047 | 0.429 ± 0.021 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 79.6 ± 1.4 | 0.0 ± 0.0 | 20.4 ± 1.4 | 42.9 ± 2.1 | 0.0 ± 0.0 | 57.1 ± 2.1 | 37.7 ± 4.7 | 0.0 ± 0.0 | 62.3 ± 4.7 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 0.0 ± 0.1 | 0.0 ± 0.0 | 100.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 79.5 ± 1.4 | 0.0 ± 0.0 | 20.5 ± 1.4 | 45.0 ± 2.6 | 0.0 ± 0.0 | 55.0 ± 2.6 | 37.3 ± 3.8 | 0.0 ± 0.0 | 62.7 ± 3.8 |
| Perforant path, 50% kept | 79.4 ± 1.5 | 0.0 ± 0.0 | 20.6 ± 1.5 | 47.0 ± 2.3 | 0.0 ± 0.0 | 53.0 ± 2.3 | 35.8 ± 3.6 | 0.0 ± 0.0 | 64.2 ± 3.6 |
| Perforant path, 25% kept | 78.6 ± 1.6 | 0.0 ± 0.0 | 21.4 ± 1.6 | 47.8 ± 2.4 | 0.0 ± 0.0 | 52.2 ± 2.4 | 36.4 ± 4.4 | 0.0 ± 0.0 | 63.6 ± 4.4 |
| No CA1 | 79.6 ± 1.4 | 0.0 ± 0.0 | 20.4 ± 1.4 | 42.9 ± 2.1 | 0.0 ± 0.0 | 57.1 ± 2.1 | 37.7 ± 4.7 | 0.0 ± 0.0 | 62.3 ± 4.7 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 58.8 ± 2.4 | 50.8 ± 2.7 | 40.6 ± 1.9 | 33.8 ± 2.3 | 30.6 ± 2.7 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 61.2 ± 2.7 | 52.1 ± 2.5 | 42.8 ± 3.3 | 36.4 ± 2.6 | 32.7 ± 3.5 |
| Perforant path, 50% kept | 62.2 ± 2.1 | 54.0 ± 2.7 | 44.5 ± 3.4 | 38.7 ± 2.8 | 35.5 ± 2.9 |
| Perforant path, 25% kept | 62.6 ± 2.9 | 55.0 ± 2.0 | 45.8 ± 3.1 | 39.1 ± 3.4 | 36.2 ± 3.3 |
| No CA1 | 58.8 ± 2.4 | 50.8 ± 2.7 | 40.6 ± 1.9 | 33.8 ± 2.3 | 30.6 ± 2.7 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 1.141 ± 0.128 | -0.255 ± 0.071 | 0.137 ± 0.099 | 0.247 ± 0.083 | 1.004 ± 0.057 | -0.323 ± 0.044 | 1.141 ± 0.128 | -0.255 ± 0.071 | 0.137 ± 0.099 | 0.247 ± 0.083 | 1.004 ± 0.057 | -0.323 ± 0.044 | 0.784 ± 0.022 | 0.507 ± 0.017 | 0.745 ± 0.015 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.051 ± 0.162 | 3.072 ± 0.081 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.162 | 3.296 ± 0.081 | 0.051 ± 0.162 | 3.072 ± 0.081 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.162 | 3.296 ± 0.081 | 0.821 ± 0.016 | 0.309 ± 0.023 | 0.901 ± 0.016 |
| Perforant path, 75% kept | 1.150 ± 0.101 | -0.249 ± 0.062 | 0.201 ± 0.083 | 0.225 ± 0.074 | 0.949 ± 0.062 | -0.350 ± 0.049 | 1.150 ± 0.101 | -0.249 ± 0.062 | 0.201 ± 0.083 | 0.225 ± 0.074 | 0.949 ± 0.062 | -0.350 ± 0.049 | 0.783 ± 0.019 | 0.537 ± 0.019 | 0.731 ± 0.016 |
| Perforant path, 50% kept | 1.184 ± 0.109 | -0.228 ± 0.054 | 0.288 ± 0.069 | 0.220 ± 0.070 | 0.896 ± 0.063 | -0.372 ± 0.046 | 1.184 ± 0.109 | -0.228 ± 0.054 | 0.288 ± 0.069 | 0.220 ± 0.070 | 0.896 ± 0.063 | -0.372 ± 0.046 | 0.793 ± 0.017 | 0.571 ± 0.014 | 0.720 ± 0.017 |
| Perforant path, 25% kept | 1.142 ± 0.103 | -0.221 ± 0.077 | 0.294 ± 0.084 | 0.203 ± 0.084 | 0.848 ± 0.054 | -0.368 ± 0.052 | 1.142 ± 0.103 | -0.221 ± 0.077 | 0.294 ± 0.084 | 0.203 ± 0.084 | 0.848 ± 0.054 | -0.368 ± 0.052 | 0.788 ± 0.018 | 0.575 ± 0.015 | 0.713 ± 0.016 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### e9_dg1.9, R3 (starting-state familiarity), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.034 ± 0.026 | 0.765 ± 0.021 | 0.000 ± 0.000 | 0.025 ± 0.030 | 0.011 ± 0.028 | 0.051 ± 0.048 | 0.046 ± 0.024 | 0.038 ± 0.059 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | -0.001 ± 0.026 | -0.184 ± 0.026 | 0.846 ± 0.017 | 0.105 ± 0.063 | 0.019 ± 0.053 | -0.026 ± 0.036 | -0.044 ± 0.035 | -0.043 ± 0.031 |
| Perforant path, 75% kept | 0.019 ± 0.010 | 0.601 ± 0.014 | 0.000 ± 0.000 | 0.007 ± 0.026 | 0.017 ± 0.021 | 0.027 ± 0.023 | 0.020 ± 0.033 | 0.023 ± 0.026 |
| Perforant path, 50% kept | 0.004 ± 0.007 | 0.306 ± 0.016 | 0.000 ± 0.000 | 0.005 ± 0.013 | 0.007 ± 0.009 | 0.005 ± 0.011 | 0.001 ± 0.006 | 0.004 ± 0.009 |
| Perforant path, 25% kept | 0.001 ± 0.001 | 0.008 ± 0.005 | 0.000 ± 0.000 | 0.002 ± 0.005 | 0.000 ± 0.000 | 0.001 ± 0.003 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.034 ± 0.026 | 0.765 ± 0.021 | 0.000 ± 0.000 | 0.025 ± 0.030 | 0.011 ± 0.028 | 0.051 ± 0.048 | 0.046 ± 0.024 | 0.038 ± 0.059 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 76.5 ± 2.1 | 20.6 ± 2.0 | 2.9 ± 0.5 | 0.0 ± 0.0 | 19.9 ± 3.9 | 80.1 ± 3.9 | 0.0 ± 0.0 | 16.5 ± 2.7 | 83.5 ± 2.7 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 66.1 ± 2.7 | 33.9 ± 2.8 | 0.0 ± 0.1 | 84.6 ± 1.7 | 15.4 ± 1.7 | 0.0 ± 0.1 | 84.5 ± 2.0 | 15.5 ± 2.0 | 0.0 ± 0.1 |
| Perforant path, 75% kept | 60.1 ± 1.4 | 32.5 ± 1.2 | 7.4 ± 1.0 | 0.0 ± 0.0 | 6.8 ± 1.3 | 93.2 ± 1.3 | 0.0 ± 0.0 | 4.9 ± 1.3 | 95.1 ± 1.3 |
| Perforant path, 50% kept | 30.6 ± 1.6 | 49.2 ± 2.9 | 20.3 ± 2.3 | 0.0 ± 0.0 | 0.8 ± 0.6 | 99.2 ± 0.6 | 0.0 ± 0.0 | 0.4 ± 0.3 | 99.6 ± 0.3 |
| Perforant path, 25% kept | 0.8 ± 0.5 | 25.8 ± 1.4 | 73.4 ± 1.6 | 0.0 ± 0.0 | 0.1 ± 0.1 | 99.9 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA1 | 76.5 ± 2.1 | 20.6 ± 2.0 | 2.9 ± 0.5 | 0.0 ± 0.0 | 19.9 ± 3.9 | 80.1 ± 3.9 | 0.0 ± 0.0 | 16.5 ± 2.7 | 83.5 ± 2.7 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 73.9 ± 6.0 | 82.6 ± 4.8 | 87.2 ± 3.0 | 88.9 ± 2.6 | 88.8 ± 3.5 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 19.0 ± 4.7 | 17.6 ± 3.6 | 21.5 ± 6.1 | 21.1 ± 3.5 | 20.3 ± 6.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 26.0 ± 5.8 | 17.4 ± 4.8 | 12.8 ± 3.0 | 11.1 ± 2.6 | 11.2 ± 3.5 |
| Perforant path, 75% kept | 5.6 ± 3.1 | 6.6 ± 1.9 | 7.7 ± 3.1 | 6.9 ± 2.8 | 7.2 ± 2.6 |
| Perforant path, 50% kept | 0.9 ± 1.1 | 1.1 ± 0.9 | 0.9 ± 1.1 | 0.5 ± 0.5 | 0.8 ± 1.0 |
| Perforant path, 25% kept | 0.2 ± 0.5 | 0.0 ± 0.0 | 0.1 ± 0.3 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 19.0 ± 4.7 | 17.6 ± 3.6 | 21.5 ± 6.1 | 21.1 ± 3.5 | 20.3 ± 6.0 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.821 ± 0.069 | 1.188 ± 0.034 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.821 ± 0.069 | 1.188 ± 0.034 | 2.862 ± 0.132 | -0.455 ± 0.064 | 0.127 ± 0.097 | 0.913 ± 0.112 | 2.735 ± 0.160 | -0.518 ± 0.079 | 0.978 ± 0.004 | 0.532 ± 0.015 | 0.977 ± 0.004 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | -0.600 ± 0.086 | -0.716 ± 0.067 | 0.002 ± 0.114 | -1.017 ± 0.054 | -0.602 ± 0.107 | -0.717 ± 0.051 | -0.034 ± 0.194 | -3.047 ± 0.083 | 0.000 ± 0.161 | -3.064 ± 0.072 | -0.034 ± 0.108 | -3.047 ± 0.115 | 0.459 ± 0.017 | 0.495 ± 0.015 | 0.461 ± 0.024 |
| Perforant path, 75% kept | 3.354 ± 0.036 | 1.421 ± 0.018 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.354 ± 0.036 | 1.421 ± 0.018 | 3.099 ± 0.138 | 0.106 ± 0.073 | 0.167 ± 0.096 | 1.572 ± 0.098 | 2.932 ± 0.119 | 0.022 ± 0.057 | 0.952 ± 0.006 | 0.524 ± 0.016 | 0.950 ± 0.007 |
| Perforant path, 50% kept | 2.591 ± 0.044 | 1.802 ± 0.022 | 0.000 ± 0.000 | 3.098 ± 0.000 | 2.591 ± 0.044 | 1.802 ± 0.022 | 3.508 ± 0.283 | 0.921 ± 0.172 | 0.235 ± 0.372 | 2.557 ± 0.248 | 3.273 ± 0.292 | 0.803 ± 0.179 | 0.891 ± 0.014 | 0.521 ± 0.013 | 0.888 ± 0.016 |
| Perforant path, 25% kept | 0.688 ± 0.207 | 2.754 ± 0.104 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.688 ± 0.207 | 2.754 ± 0.104 | 2.474 ± 0.048 | 1.861 ± 0.024 | 0.085 ± 0.185 | 3.055 ± 0.092 | 2.388 ± 0.216 | 1.818 ± 0.081 | 0.716 ± 0.014 | 0.513 ± 0.021 | 0.709 ± 0.018 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### e9_dg1.9, R3 (starting-state familiarity), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.401 ± 0.052 | 0.765 ± 0.021 | 0.000 ± 0.000 | 0.483 ± 0.051 | 0.443 ± 0.057 | 0.387 ± 0.051 | 0.351 ± 0.050 | 0.339 ± 0.057 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | -0.154 ± 0.020 | -0.184 ± 0.026 | 0.999 ± 0.001 | -0.154 ± 0.020 | -0.154 ± 0.020 | -0.153 ± 0.019 | -0.153 ± 0.020 | -0.154 ± 0.020 |
| Perforant path, 75% kept | 0.270 ± 0.034 | 0.601 ± 0.014 | 0.000 ± 0.000 | 0.359 ± 0.040 | 0.308 ± 0.037 | 0.253 ± 0.037 | 0.218 ± 0.038 | 0.210 ± 0.032 |
| Perforant path, 50% kept | 0.068 ± 0.017 | 0.306 ± 0.016 | 0.000 ± 0.000 | 0.125 ± 0.026 | 0.085 ± 0.022 | 0.054 ± 0.020 | 0.039 ± 0.015 | 0.036 ± 0.010 |
| Perforant path, 25% kept | 0.002 ± 0.001 | 0.008 ± 0.005 | 0.000 ± 0.000 | 0.006 ± 0.005 | 0.002 ± 0.002 | 0.001 ± 0.001 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.401 ± 0.052 | 0.765 ± 0.021 | 0.000 ± 0.000 | 0.483 ± 0.051 | 0.443 ± 0.057 | 0.387 ± 0.051 | 0.351 ± 0.050 | 0.339 ± 0.057 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 76.5 ± 2.1 | 20.6 ± 2.0 | 2.9 ± 0.5 | 0.0 ± 0.0 | 56.5 ± 6.3 | 43.5 ± 6.3 | 0.0 ± 0.0 | 16.5 ± 2.7 | 83.5 ± 2.7 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 66.1 ± 2.7 | 33.9 ± 2.8 | 0.0 ± 0.1 | 99.9 ± 0.1 | 0.1 ± 0.1 | 0.0 ± 0.0 | 84.5 ± 2.0 | 15.5 ± 2.0 | 0.0 ± 0.1 |
| Perforant path, 75% kept | 60.1 ± 1.4 | 32.5 ± 1.2 | 7.4 ± 1.0 | 0.0 ± 0.0 | 31.9 ± 4.2 | 68.1 ± 4.2 | 0.0 ± 0.0 | 4.9 ± 1.3 | 95.1 ± 1.3 |
| Perforant path, 50% kept | 30.6 ± 1.6 | 49.2 ± 2.9 | 20.3 ± 2.3 | 0.0 ± 0.0 | 7.2 ± 1.6 | 92.8 ± 1.6 | 0.0 ± 0.0 | 0.4 ± 0.3 | 99.6 ± 0.3 |
| Perforant path, 25% kept | 0.8 ± 0.5 | 25.8 ± 1.4 | 73.4 ± 1.6 | 0.0 ± 0.0 | 0.2 ± 0.1 | 99.8 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA1 | 76.5 ± 2.1 | 20.6 ± 2.0 | 2.9 ± 0.5 | 0.0 ± 0.0 | 56.5 ± 6.3 | 43.5 ± 6.3 | 0.0 ± 0.0 | 16.5 ± 2.7 | 83.5 ± 2.7 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 99.9 ± 0.1 | 99.9 ± 0.1 | 99.8 ± 0.2 | 99.9 ± 0.2 | 99.9 ± 0.1 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 64.8 ± 5.8 | 60.7 ± 7.0 | 55.2 ± 6.1 | 51.6 ± 6.1 | 50.4 ± 7.2 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.1 ± 0.1 | 0.1 ± 0.1 | 0.2 ± 0.2 | 0.1 ± 0.2 | 0.1 ± 0.1 |
| Perforant path, 75% kept | 40.9 ± 4.8 | 35.7 ± 4.3 | 30.2 ± 4.6 | 26.8 ± 4.5 | 25.9 ± 3.8 |
| Perforant path, 50% kept | 12.9 ± 2.5 | 8.9 ± 2.1 | 5.8 ± 1.9 | 4.3 ± 1.4 | 4.0 ± 1.0 |
| Perforant path, 25% kept | 0.6 ± 0.5 | 0.2 ± 0.2 | 0.1 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 64.8 ± 5.8 | 60.7 ± 7.0 | 55.2 ± 6.1 | 51.6 ± 6.1 | 50.4 ± 7.2 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.821 ± 0.069 | 1.188 ± 0.034 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.269 ± 0.069 | 1.412 ± 0.034 | 2.862 ± 0.132 | -0.455 ± 0.064 | 1.143 ± 0.130 | 0.405 ± 0.119 | 1.719 ± 0.147 | -1.026 ± 0.104 | 0.978 ± 0.004 | 0.804 ± 0.017 | 0.969 ± 0.005 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | -0.600 ± 0.086 | -0.716 ± 0.067 | 2.056 ± 0.266 | -2.044 ± 0.115 | -2.657 ± 0.218 | -1.744 ± 0.135 | -0.034 ± 0.194 | -3.047 ± 0.083 | 0.483 ± 0.108 | -3.305 ± 0.054 | -0.517 ± 0.144 | -3.288 ± 0.072 | 0.459 ± 0.017 | 0.845 ± 0.015 | 0.274 ± 0.027 |
| Perforant path, 75% kept | 3.354 ± 0.036 | 1.421 ± 0.018 | -0.449 ± 0.000 | 3.322 ± 0.000 | 3.802 ± 0.036 | 1.645 ± 0.018 | 3.099 ± 0.138 | 0.106 ± 0.073 | 1.182 ± 0.097 | 1.064 ± 0.110 | 1.917 ± 0.127 | -0.486 ± 0.072 | 0.952 ± 0.006 | 0.831 ± 0.015 | 0.932 ± 0.009 |
| Perforant path, 50% kept | 2.591 ± 0.044 | 1.802 ± 0.022 | -0.449 ± 0.000 | 3.322 ± 0.000 | 3.040 ± 0.044 | 2.027 ± 0.022 | 3.508 ± 0.283 | 0.921 ± 0.172 | 1.204 ± 0.347 | 2.073 ± 0.152 | 2.304 ± 0.125 | 0.319 ± 0.080 | 0.891 ± 0.014 | 0.860 ± 0.015 | 0.839 ± 0.021 |
| Perforant path, 25% kept | 0.688 ± 0.207 | 2.754 ± 0.104 | -0.449 ± 0.000 | 3.322 ± 0.000 | 1.137 ± 0.207 | 2.978 ± 0.104 | 2.474 ± 0.048 | 1.861 ± 0.024 | 0.171 ± 0.218 | 3.012 ± 0.109 | 2.303 ± 0.230 | 1.775 ± 0.109 | 0.716 ± 0.014 | 0.927 ± 0.009 | 0.461 ± 0.021 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### e9_dg1.9, R3s (self-support of the starting state), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.060 ± 0.020 | 0.762 ± 0.022 | 0.000 ± 0.000 | 0.066 ± 0.038 | 0.042 ± 0.016 | 0.074 ± 0.046 | 0.069 ± 0.020 | 0.050 ± 0.039 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.008 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.049 ± 0.010 | 0.604 ± 0.014 | 0.000 ± 0.000 | 0.050 ± 0.049 | 0.040 ± 0.025 | 0.062 ± 0.033 | 0.040 ± 0.024 | 0.050 ± 0.025 |
| Perforant path, 50% kept | 0.016 ± 0.012 | 0.321 ± 0.018 | 0.000 ± 0.000 | 0.011 ± 0.021 | 0.019 ± 0.017 | 0.020 ± 0.030 | 0.014 ± 0.011 | 0.013 ± 0.022 |
| Perforant path, 25% kept | 0.002 ± 0.003 | 0.015 ± 0.007 | 0.000 ± 0.000 | 0.003 ± 0.005 | 0.004 ± 0.006 | 0.002 ± 0.006 | -0.000 ± 0.001 | 0.002 ± 0.005 |
| No CA1 | 0.060 ± 0.020 | 0.762 ± 0.022 | 0.000 ± 0.000 | 0.066 ± 0.038 | 0.042 ± 0.016 | 0.074 ± 0.046 | 0.069 ± 0.020 | 0.050 ± 0.039 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 76.2 ± 2.2 | 22.5 ± 2.3 | 1.3 ± 0.4 | 0.0 ± 0.0 | 22.5 ± 3.6 | 77.5 ± 3.6 | 0.0 ± 0.0 | 16.5 ± 2.6 | 83.5 ± 2.6 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 0.8 ± 0.4 | 99.2 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 60.4 ± 1.4 | 36.1 ± 1.3 | 3.5 ± 0.5 | 0.0 ± 0.0 | 12.4 ± 1.8 | 87.6 ± 1.8 | 0.0 ± 0.0 | 7.5 ± 1.7 | 92.5 ± 1.7 |
| Perforant path, 50% kept | 32.1 ± 1.8 | 55.7 ± 2.4 | 12.2 ± 1.9 | 0.0 ± 0.0 | 3.6 ± 1.2 | 96.4 ± 1.2 | 0.0 ± 0.0 | 2.1 ± 0.7 | 97.9 ± 0.7 |
| Perforant path, 25% kept | 1.5 ± 0.7 | 43.3 ± 2.3 | 55.2 ± 2.2 | 0.0 ± 0.0 | 0.2 ± 0.3 | 99.8 ± 0.3 | 0.0 ± 0.0 | 0.0 ± 0.1 | 100.0 ± 0.1 |
| No CA1 | 76.2 ± 2.2 | 22.5 ± 2.3 | 1.3 ± 0.4 | 0.0 ± 0.0 | 22.5 ± 3.6 | 77.5 ± 3.6 | 0.0 ± 0.0 | 16.5 ± 2.6 | 83.5 ± 2.6 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 23.1 ± 5.6 | 20.6 ± 3.2 | 23.9 ± 5.7 | 23.4 ± 3.6 | 21.4 ± 4.4 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 12.5 ± 5.0 | 11.6 ± 2.7 | 13.7 ± 4.4 | 11.5 ± 2.5 | 12.6 ± 2.8 |
| Perforant path, 50% kept | 3.2 ± 2.1 | 4.0 ± 1.8 | 4.1 ± 3.0 | 3.4 ± 1.1 | 3.3 ± 1.8 |
| Perforant path, 25% kept | 0.3 ± 0.5 | 0.5 ± 0.6 | 0.2 ± 0.6 | 0.0 ± 0.0 | 0.2 ± 0.5 |
| No CA1 | 23.1 ± 5.6 | 20.6 ± 3.2 | 23.9 ± 5.7 | 23.4 ± 3.6 | 21.4 ± 4.4 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.811 ± 0.073 | 1.192 ± 0.037 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.811 ± 0.073 | 1.192 ± 0.037 | 3.192 ± 0.145 | -0.620 ± 0.084 | 0.218 ± 0.066 | 0.867 ± 0.108 | 2.974 ± 0.133 | -0.729 ± 0.099 | 0.989 ± 0.003 | 0.543 ± 0.012 | 0.989 ± 0.003 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.657 ± 0.263 | 2.769 ± 0.132 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.657 ± 0.263 | 2.769 ± 0.132 | 0.000 ± 0.000 | -3.098 ± 0.000 | 0.000 ± 0.000 | -3.098 ± 0.000 | 0.000 ± 0.000 | -3.098 ± 0.000 | 0.921 ± 0.011 | 0.525 ± 0.015 | 0.918 ± 0.012 |
| Perforant path, 75% kept | 3.361 ± 0.037 | 1.417 ± 0.019 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.361 ± 0.037 | 1.417 ± 0.019 | 3.246 ± 0.136 | -0.181 ± 0.069 | 0.285 ± 0.068 | 1.299 ± 0.100 | 2.961 ± 0.106 | -0.324 ± 0.055 | 0.975 ± 0.003 | 0.535 ± 0.013 | 0.973 ± 0.004 |
| Perforant path, 50% kept | 2.633 ± 0.050 | 1.781 ± 0.025 | 0.000 ± 0.000 | 3.098 ± 0.000 | 2.633 ± 0.050 | 1.781 ± 0.025 | 3.215 ± 0.195 | 0.440 ± 0.106 | 0.247 ± 0.215 | 1.924 ± 0.123 | 2.968 ± 0.203 | 0.316 ± 0.068 | 0.933 ± 0.009 | 0.531 ± 0.010 | 0.930 ± 0.010 |
| Perforant path, 25% kept | 0.919 ± 0.175 | 2.638 ± 0.088 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.919 ± 0.175 | 2.638 ± 0.088 | 2.933 ± 0.137 | 1.597 ± 0.052 | 0.238 ± 0.291 | 2.945 ± 0.174 | 2.695 ± 0.300 | 1.478 ± 0.157 | 0.789 ± 0.016 | 0.518 ± 0.020 | 0.781 ± 0.018 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### e9_dg1.9, R3s (self-support of the starting state), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.219 ± 0.040 | 0.762 ± 0.022 | 0.000 ± 0.000 | 0.322 ± 0.044 | 0.261 ± 0.048 | 0.199 ± 0.044 | 0.167 ± 0.042 | 0.147 ± 0.035 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.008 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.157 ± 0.024 | 0.604 ± 0.014 | 0.000 ± 0.000 | 0.253 ± 0.028 | 0.198 ± 0.029 | 0.130 ± 0.025 | 0.107 ± 0.030 | 0.099 ± 0.029 |
| Perforant path, 50% kept | 0.067 ± 0.016 | 0.321 ± 0.018 | 0.000 ± 0.000 | 0.138 ± 0.023 | 0.088 ± 0.016 | 0.049 ± 0.019 | 0.037 ± 0.019 | 0.024 ± 0.014 |
| Perforant path, 25% kept | 0.010 ± 0.004 | 0.015 ± 0.007 | 0.000 ± 0.000 | 0.027 ± 0.010 | 0.011 ± 0.006 | 0.006 ± 0.005 | 0.003 ± 0.003 | 0.002 ± 0.002 |
| No CA1 | 0.219 ± 0.040 | 0.762 ± 0.022 | 0.000 ± 0.000 | 0.322 ± 0.044 | 0.261 ± 0.048 | 0.199 ± 0.044 | 0.167 ± 0.042 | 0.147 ± 0.035 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 76.2 ± 2.2 | 22.5 ± 2.3 | 1.3 ± 0.4 | 0.0 ± 0.0 | 38.4 ± 5.3 | 61.6 ± 5.3 | 0.0 ± 0.0 | 16.5 ± 2.6 | 83.5 ± 2.6 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 0.8 ± 0.4 | 99.2 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 60.4 ± 1.4 | 36.1 ± 1.3 | 3.5 ± 0.5 | 0.0 ± 0.0 | 23.3 ± 3.8 | 76.7 ± 3.8 | 0.0 ± 0.0 | 7.5 ± 1.7 | 92.5 ± 1.7 |
| Perforant path, 50% kept | 32.1 ± 1.8 | 55.7 ± 2.4 | 12.2 ± 1.9 | 0.0 ± 0.0 | 8.8 ± 1.8 | 91.2 ± 1.8 | 0.0 ± 0.0 | 2.1 ± 0.7 | 97.9 ± 0.7 |
| Perforant path, 25% kept | 1.5 ± 0.7 | 43.3 ± 2.3 | 55.2 ± 2.2 | 0.0 ± 0.0 | 1.0 ± 0.4 | 99.0 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.1 | 100.0 ± 0.1 |
| No CA1 | 76.2 ± 2.2 | 22.5 ± 2.3 | 1.3 ± 0.4 | 0.0 ± 0.0 | 38.4 ± 5.3 | 61.6 ± 5.3 | 0.0 ± 0.0 | 16.5 ± 2.6 | 83.5 ± 2.6 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 48.7 ± 5.3 | 42.6 ± 5.8 | 36.4 ± 5.8 | 33.2 ± 5.7 | 31.2 ± 4.9 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 32.8 ± 3.9 | 27.3 ± 4.1 | 20.5 ± 4.1 | 18.2 ± 4.0 | 17.5 ± 4.0 |
| Perforant path, 50% kept | 15.9 ± 2.5 | 10.9 ± 1.7 | 6.9 ± 2.1 | 5.8 ± 1.9 | 4.4 ± 1.5 |
| Perforant path, 25% kept | 2.7 ± 1.0 | 1.1 ± 0.6 | 0.6 ± 0.5 | 0.3 ± 0.2 | 0.2 ± 0.2 |
| No CA1 | 48.7 ± 5.3 | 42.6 ± 5.8 | 36.4 ± 5.8 | 33.2 ± 5.7 | 31.2 ± 4.9 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.811 ± 0.073 | 1.192 ± 0.037 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.260 ± 0.073 | 1.417 ± 0.037 | 3.192 ± 0.145 | -0.620 ± 0.084 | 0.680 ± 0.104 | 0.636 ± 0.111 | 2.512 ± 0.130 | -0.960 ± 0.111 | 0.989 ± 0.003 | 0.721 ± 0.020 | 0.987 ± 0.003 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.657 ± 0.263 | 2.769 ± 0.132 | -0.449 ± 0.000 | 3.322 ± 0.000 | 1.106 ± 0.263 | 2.994 ± 0.132 | 0.000 ± 0.000 | -3.098 ± 0.000 | 0.449 ± 0.000 | -3.322 ± 0.000 | -0.449 ± 0.000 | -3.322 ± 0.000 | 0.921 ± 0.011 | 0.327 ± 0.025 | 0.937 ± 0.011 |
| Perforant path, 75% kept | 3.361 ± 0.037 | 1.417 ± 0.019 | -0.449 ± 0.000 | 3.322 ± 0.000 | 3.810 ± 0.037 | 1.641 ± 0.019 | 3.246 ± 0.136 | -0.181 ± 0.069 | 0.707 ± 0.067 | 1.088 ± 0.117 | 2.539 ± 0.139 | -0.534 ± 0.068 | 0.975 ± 0.003 | 0.761 ± 0.013 | 0.968 ± 0.004 |
| Perforant path, 50% kept | 2.633 ± 0.050 | 1.781 ± 0.025 | -0.449 ± 0.000 | 3.322 ± 0.000 | 3.082 ± 0.050 | 2.006 ± 0.025 | 3.215 ± 0.195 | 0.440 ± 0.106 | 0.687 ± 0.167 | 1.704 ± 0.123 | 2.528 ± 0.148 | 0.096 ± 0.071 | 0.933 ± 0.009 | 0.807 ± 0.014 | 0.904 ± 0.014 |
| Perforant path, 25% kept | 0.919 ± 0.175 | 2.638 ± 0.088 | -0.449 ± 0.000 | 3.322 ± 0.000 | 1.368 ± 0.175 | 2.863 ± 0.088 | 2.933 ± 0.137 | 1.597 ± 0.052 | 0.714 ± 0.203 | 2.706 ± 0.093 | 2.218 ± 0.164 | 1.240 ± 0.089 | 0.789 ± 0.016 | 0.901 ± 0.010 | 0.613 ± 0.020 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### e9_dg1.9, each arm with its own thresholds, R1 (CA1 comparator), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.264 ± 0.026 | 0.740 ± 0.019 | 0.044 ± 0.004 | 0.335 ± 0.026 | 0.416 ± 0.027 | 0.293 ± 0.036 | 0.184 ± 0.034 | 0.091 ± 0.037 |
| No CA3 recurrent connections | 0.220 ± 0.027 | 0.793 ± 0.015 | 0.022 ± 0.002 | 0.388 ± 0.030 | 0.350 ± 0.033 | 0.222 ± 0.031 | 0.127 ± 0.031 | 0.016 ± 0.026 |
| No CA3 (EC to CA1 only) | 0.536 ± 0.018 | 0.742 ± 0.018 | 0.026 ± 0.003 | 0.614 ± 0.018 | 0.721 ± 0.019 | 0.644 ± 0.020 | 0.478 ± 0.030 | 0.224 ± 0.021 |
| No DG | 0.000 ± 0.000 | 0.530 ± 0.042 | 0.350 ± 0.018 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.251 ± 0.024 | 0.740 ± 0.019 | 0.044 ± 0.005 | 0.330 ± 0.024 | 0.419 ± 0.034 | 0.271 ± 0.030 | 0.169 ± 0.033 | 0.068 ± 0.026 |
| Perforant path, 50% kept | 0.252 ± 0.019 | 0.739 ± 0.019 | 0.045 ± 0.004 | 0.336 ± 0.017 | 0.422 ± 0.024 | 0.274 ± 0.036 | 0.163 ± 0.029 | 0.065 ± 0.027 |
| Perforant path, 25% kept | 0.267 ± 0.021 | 0.744 ± 0.018 | 0.048 ± 0.004 | 0.329 ± 0.024 | 0.432 ± 0.021 | 0.305 ± 0.025 | 0.184 ± 0.031 | 0.087 ± 0.031 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### e9_dg1.9, each arm with its own thresholds, R2 (final-state support), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.000 ± 0.000 | 0.419 ± 0.047 | 0.429 ± 0.021 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.355 ± 0.085 | 0.223 ± 0.087 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.422 ± 0.037 | 0.451 ± 0.025 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.436 ± 0.038 | 0.471 ± 0.021 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.421 ± 0.039 | 0.486 ± 0.025 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### e9_dg1.9, each arm with its own thresholds, R3 (starting-state familiarity), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.401 ± 0.052 | 0.765 ± 0.021 | 0.000 ± 0.000 | 0.483 ± 0.051 | 0.443 ± 0.057 | 0.387 ± 0.051 | 0.351 ± 0.050 | 0.339 ± 0.057 |
| No DG | 0.000 ± 0.000 | -0.101 ± 0.022 | 1.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.464 ± 0.034 | 0.758 ± 0.023 | 0.000 ± 0.000 | 0.542 ± 0.037 | 0.507 ± 0.027 | 0.444 ± 0.030 | 0.422 ± 0.043 | 0.405 ± 0.042 |
| Perforant path, 50% kept | 0.521 ± 0.039 | 0.763 ± 0.022 | 0.009 ± 0.004 | 0.571 ± 0.040 | 0.558 ± 0.036 | 0.505 ± 0.039 | 0.487 ± 0.047 | 0.481 ± 0.046 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.165 ± 0.028 | 0.992 ± 0.003 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### e9_dg1.9, each arm with its own thresholds, R3s (self-support of the starting state), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.219 ± 0.040 | 0.762 ± 0.022 | 0.000 ± 0.000 | 0.322 ± 0.044 | 0.261 ± 0.048 | 0.199 ± 0.044 | 0.167 ± 0.042 | 0.147 ± 0.035 |
| No DG | -0.247 ± 0.046 | 0.785 ± 0.015 | 0.000 ± 0.000 | -0.242 ± 0.046 | -0.249 ± 0.044 | -0.245 ± 0.048 | -0.244 ± 0.052 | -0.256 ± 0.054 |
| Perforant path, 75% kept | 0.289 ± 0.030 | 0.761 ± 0.024 | 0.000 ± 0.000 | 0.389 ± 0.026 | 0.329 ± 0.026 | 0.274 ± 0.034 | 0.238 ± 0.040 | 0.216 ± 0.041 |
| Perforant path, 50% kept | 0.385 ± 0.029 | 0.760 ± 0.025 | 0.001 ± 0.001 | 0.469 ± 0.025 | 0.429 ± 0.031 | 0.360 ± 0.032 | 0.339 ± 0.040 | 0.328 ± 0.042 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.352 ± 0.028 | 0.968 ± 0.006 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### e9_dg1.9, older adults' criteria, R1 (CA1 comparator), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 75.6 ± 1.8 | 24.3 ± 1.8 | 0.1 ± 0.1 | 4.6 ± 0.4 | 53.0 ± 3.3 | 42.5 ± 3.6 | 0.0 ± 0.0 | 31.8 ± 2.0 | 68.2 ± 2.0 |
| Perforant path, 75% kept | 75.6 ± 1.8 | 24.3 ± 1.9 | 0.1 ± 0.2 | 4.7 ± 0.5 | 50.8 ± 3.0 | 44.6 ± 3.3 | 0.0 ± 0.0 | 31.3 ± 1.9 | 68.7 ± 1.9 |
| Perforant path, 50% kept | 75.5 ± 1.8 | 24.2 ± 1.8 | 0.3 ± 0.3 | 4.7 ± 0.4 | 50.8 ± 2.3 | 44.4 ± 2.6 | 0.0 ± 0.0 | 31.7 ± 2.1 | 68.3 ± 2.1 |
| Perforant path, 25% kept | 76.1 ± 1.6 | 22.5 ± 1.8 | 1.4 ± 0.6 | 5.2 ± 0.4 | 54.4 ± 1.8 | 40.4 ± 1.9 | 0.0 ± 0.0 | 32.6 ± 2.0 | 67.4 ± 2.0 |

### e9_dg1.9, older adults' criteria, R2 (final-state support), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 80.7 ± 1.4 | 0.0 ± 0.0 | 19.3 ± 1.4 | 44.2 ± 2.5 | 0.0 ± 0.0 | 55.8 ± 2.5 | 39.1 ± 4.9 | 0.0 ± 0.0 | 60.9 ± 4.9 |
| Perforant path, 75% kept | 80.6 ± 1.5 | 0.0 ± 0.0 | 19.4 ± 1.5 | 46.6 ± 2.9 | 0.0 ± 0.0 | 53.4 ± 2.9 | 38.7 ± 3.9 | 0.0 ± 0.0 | 61.3 ± 3.9 |
| Perforant path, 50% kept | 80.6 ± 1.5 | 0.0 ± 0.0 | 19.4 ± 1.5 | 48.7 ± 2.5 | 0.0 ± 0.0 | 51.3 ± 2.5 | 37.2 ± 3.7 | 0.0 ± 0.0 | 62.8 ± 3.7 |
| Perforant path, 25% kept | 80.4 ± 1.6 | 0.0 ± 0.0 | 19.6 ± 1.6 | 50.0 ± 2.4 | 0.0 ± 0.0 | 50.0 ± 2.4 | 38.5 ± 4.6 | 0.0 ± 0.0 | 61.5 ± 4.6 |

### e9_dg1.9, older adults' criteria, R3 (starting-state familiarity), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 77.3 ± 2.0 | 19.9 ± 2.0 | 2.8 ± 0.4 | 0.0 ± 0.0 | 68.5 ± 5.2 | 31.5 ± 5.2 | 0.0 ± 0.0 | 23.9 ± 2.9 | 76.1 ± 2.9 |
| Perforant path, 75% kept | 77.0 ± 2.3 | 16.9 ± 1.7 | 6.1 ± 0.9 | 0.0 ± 0.0 | 73.4 ± 4.1 | 26.6 ± 4.1 | 0.0 ± 0.0 | 22.5 ± 2.8 | 77.5 ± 2.8 |
| Perforant path, 50% kept | 77.6 ± 2.1 | 8.4 ± 0.9 | 14.1 ± 2.1 | 1.7 ± 0.6 | 75.5 ± 3.0 | 22.7 ± 3.3 | 0.1 ± 0.1 | 21.9 ± 1.8 | 78.0 ± 1.7 |
| Perforant path, 25% kept | 77.3 ± 2.4 | 0.0 ± 0.0 | 22.7 ± 2.4 | 99.3 ± 0.3 | 0.0 ± 0.0 | 0.7 ± 0.3 | 62.0 ± 1.9 | 0.0 ± 0.0 | 38.0 ± 1.9 |

### e9_dg1.9, older adults' criteria, R3s (self-support of the starting state), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 77.0 ± 2.2 | 21.8 ± 2.1 | 1.2 ± 0.4 | 0.0 ± 0.0 | 51.7 ± 5.3 | 48.3 ± 5.3 | 0.0 ± 0.0 | 24.1 ± 2.7 | 75.9 ± 2.7 |
| Perforant path, 75% kept | 77.3 ± 2.2 | 19.7 ± 2.2 | 3.0 ± 0.4 | 0.0 ± 0.0 | 57.3 ± 4.6 | 42.7 ± 4.6 | 0.0 ± 0.0 | 21.8 ± 2.4 | 78.2 ± 2.4 |
| Perforant path, 50% kept | 77.6 ± 2.4 | 13.8 ± 1.3 | 8.7 ± 1.3 | 0.1 ± 0.1 | 66.5 ± 2.8 | 33.4 ± 2.8 | 0.0 ± 0.0 | 22.2 ± 3.1 | 77.8 ± 3.1 |
| Perforant path, 25% kept | 77.1 ± 2.5 | 0.0 ± 0.0 | 22.9 ± 2.5 | 97.5 ± 0.5 | 0.0 ± 0.0 | 2.5 ± 0.5 | 44.7 ± 1.9 | 0.0 ± 0.0 | 55.3 ± 1.9 |

## evaluation candidate, plateau share 0.09 (twenty-third amendment)

### cand_p0.09, R1 (CA1 comparator), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.036 ± 0.036 | 0.754 ± 0.021 | 0.000 ± 0.000 | 0.227 ± 0.055 | 0.105 ± 0.048 | 0.023 ± 0.060 | -0.042 ± 0.047 | -0.118 ± 0.048 |
| No CA3 recurrent connections | 0.036 ± 0.025 | 0.742 ± 0.025 | 0.000 ± 0.000 | 0.215 ± 0.060 | 0.098 ± 0.042 | 0.025 ± 0.052 | -0.033 ± 0.038 | -0.108 ± 0.038 |
| No CA3 (EC to CA1 only) | 0.082 ± 0.021 | 0.949 ± 0.011 | 0.000 ± 0.001 | 0.331 ± 0.029 | 0.216 ± 0.034 | 0.101 ± 0.041 | -0.037 ± 0.043 | -0.177 ± 0.060 |
| No DG | 0.027 ± 0.020 | 0.001 ± 0.001 | 0.000 ± 0.000 | 0.137 ± 0.037 | 0.096 ± 0.043 | 0.016 ± 0.033 | -0.020 ± 0.031 | -0.085 ± 0.033 |
| Perforant path, 75% kept | 0.037 ± 0.035 | 0.759 ± 0.026 | 0.000 ± 0.000 | 0.222 ± 0.059 | 0.102 ± 0.052 | 0.029 ± 0.056 | -0.039 ± 0.041 | -0.109 ± 0.046 |
| Perforant path, 50% kept | 0.029 ± 0.034 | 0.769 ± 0.024 | 0.000 ± 0.000 | 0.209 ± 0.055 | 0.096 ± 0.051 | 0.026 ± 0.054 | -0.047 ± 0.037 | -0.122 ± 0.048 |
| Perforant path, 25% kept | 0.034 ± 0.034 | 0.772 ± 0.026 | 0.000 ± 0.000 | 0.220 ± 0.054 | 0.100 ± 0.056 | 0.029 ± 0.056 | -0.041 ± 0.042 | -0.121 ± 0.043 |
| CA1, 57% of cells removed | 0.041 ± 0.032 | 0.537 ± 0.026 | 0.000 ± 0.000 | 0.211 ± 0.068 | 0.114 ± 0.055 | 0.032 ± 0.044 | -0.033 ± 0.035 | -0.107 ± 0.036 |
| No CA1 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 75.4 ± 2.1 | 24.6 ± 2.1 | 0.0 ± 0.1 | 0.0 ± 0.0 | 28.4 ± 2.0 | 71.6 ± 2.0 | 0.0 ± 0.0 | 24.8 ± 2.1 | 75.2 ± 2.1 |
| No CA3 recurrent connections | 74.2 ± 2.5 | 25.8 ± 2.5 | 0.1 ± 0.1 | 0.0 ± 0.0 | 27.7 ± 1.4 | 72.3 ± 1.4 | 0.0 ± 0.0 | 24.1 ± 1.7 | 75.9 ± 1.7 |
| No CA3 (EC to CA1 only) | 94.9 ± 1.1 | 5.1 ± 1.1 | 0.0 ± 0.0 | 0.0 ± 0.1 | 71.1 ± 2.1 | 28.9 ± 2.1 | 0.0 ± 0.0 | 62.9 ± 2.1 | 37.1 ± 2.1 |
| No DG | 0.1 ± 0.1 | 51.3 ± 2.3 | 48.6 ± 2.2 | 0.0 ± 0.0 | 19.6 ± 1.3 | 80.4 ± 1.3 | 0.0 ± 0.0 | 16.9 ± 2.2 | 83.1 ± 2.2 |
| Perforant path, 75% kept | 75.9 ± 2.6 | 24.1 ± 2.6 | 0.0 ± 0.1 | 0.0 ± 0.0 | 28.4 ± 1.8 | 71.6 ± 1.8 | 0.0 ± 0.0 | 24.7 ± 2.2 | 75.3 ± 2.2 |
| Perforant path, 50% kept | 76.9 ± 2.4 | 23.1 ± 2.4 | 0.0 ± 0.1 | 0.0 ± 0.0 | 28.1 ± 1.8 | 71.9 ± 1.8 | 0.0 ± 0.0 | 25.2 ± 2.0 | 74.8 ± 2.0 |
| Perforant path, 25% kept | 77.2 ± 2.6 | 22.8 ± 2.6 | 0.0 ± 0.1 | 0.0 ± 0.0 | 28.3 ± 1.7 | 71.7 ± 1.7 | 0.0 ± 0.0 | 24.9 ± 2.2 | 75.1 ± 2.2 |
| CA1, 57% of cells removed | 53.7 ± 2.6 | 46.3 ± 2.7 | 0.1 ± 0.1 | 0.0 ± 0.0 | 27.2 ± 2.1 | 72.8 ± 2.1 | 0.0 ± 0.0 | 23.2 ± 1.5 | 76.8 ± 1.5 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.1 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| CA1, 57% of cells removed | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 47.5 ± 5.2 | 35.4 ± 4.1 | 27.2 ± 4.1 | 20.6 ± 4.4 | 13.1 ± 3.3 |
| No CA3 recurrent connections | 45.6 ± 6.3 | 33.9 ± 3.4 | 26.6 ± 3.9 | 20.8 ± 3.6 | 13.3 ± 3.2 |
| No CA3 (EC to CA1 only) | 96.0 ± 2.4 | 84.4 ± 3.3 | 72.9 ± 4.3 | 59.2 ± 4.5 | 45.2 ± 5.9 |
| No DG | 30.6 ± 3.6 | 26.5 ± 4.0 | 18.5 ± 3.7 | 14.8 ± 2.4 | 8.4 ± 2.3 |
| Perforant path, 75% kept | 46.8 ± 5.6 | 34.8 ± 3.9 | 27.6 ± 3.7 | 20.8 ± 4.0 | 13.8 ± 3.1 |
| Perforant path, 50% kept | 46.1 ± 5.5 | 34.9 ± 3.6 | 27.8 ± 3.6 | 20.6 ± 3.7 | 13.0 ± 3.5 |
| Perforant path, 25% kept | 46.9 ± 5.2 | 34.9 ± 4.3 | 27.8 ± 3.7 | 20.8 ± 4.1 | 12.8 ± 2.8 |
| CA1, 57% of cells removed | 44.3 ± 6.5 | 34.5 ± 4.3 | 26.4 ± 3.4 | 19.9 ± 3.4 | 12.5 ± 3.1 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.783 ± 0.067 | 1.206 ± 0.033 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.783 ± 0.067 | 1.206 ± 0.033 | 3.709 ± 0.123 | -1.175 ± 0.094 | 0.108 ± 0.109 | 0.626 ± 0.030 | 3.601 ± 0.181 | -1.229 ± 0.063 | 1.000 ± 0.000 | 0.527 ± 0.022 | 1.000 ± 0.000 |
| No CA3 recurrent connections | 3.746 ± 0.078 | 1.225 ± 0.039 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.746 ± 0.078 | 1.225 ± 0.039 | 3.664 ± 0.170 | -1.129 ± 0.099 | 0.112 ± 0.077 | 0.647 ± 0.028 | 3.552 ± 0.208 | -1.185 ± 0.075 | 0.999 ± 0.000 | 0.526 ± 0.022 | 0.999 ± 0.000 |
| No CA3 (EC to CA1 only) | 4.728 ± 0.095 | 0.734 ± 0.047 | 0.034 ± 0.108 | 3.081 ± 0.054 | 4.694 ± 0.161 | 0.717 ± 0.062 | 2.770 ± 0.055 | -1.713 ± 0.028 | 0.228 ± 0.059 | -0.441 ± 0.050 | 2.543 ± 0.061 | -1.827 ± 0.030 | 1.000 ± 0.000 | 0.570 ± 0.017 | 1.000 ± 0.000 |
| No DG | 0.154 ± 0.205 | 3.021 ± 0.102 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.154 ± 0.205 | 3.021 ± 0.102 | 0.994 ± 0.123 | 0.463 ± 0.042 | 0.106 ± 0.080 | 0.907 ± 0.059 | 0.889 ± 0.084 | 0.410 ± 0.030 | 0.708 ± 0.023 | 0.514 ± 0.021 | 0.698 ± 0.015 |
| Perforant path, 75% kept | 3.801 ± 0.083 | 1.197 ± 0.041 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.801 ± 0.083 | 1.197 ± 0.041 | 3.749 ± 0.101 | -1.189 ± 0.075 | 0.115 ± 0.107 | 0.627 ± 0.030 | 3.634 ± 0.145 | -1.247 ± 0.044 | 1.000 ± 0.000 | 0.528 ± 0.022 | 1.000 ± 0.000 |
| Perforant path, 50% kept | 3.832 ± 0.079 | 1.182 ± 0.039 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.832 ± 0.079 | 1.182 ± 0.039 | 3.731 ± 0.120 | -1.198 ± 0.065 | 0.089 ± 0.103 | 0.623 ± 0.028 | 3.642 ± 0.146 | -1.243 ± 0.044 | 1.000 ± 0.000 | 0.527 ± 0.022 | 1.000 ± 0.000 |
| Perforant path, 25% kept | 3.843 ± 0.086 | 1.176 ± 0.043 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.843 ± 0.086 | 1.176 ± 0.043 | 3.742 ± 0.113 | -1.193 ± 0.070 | 0.105 ± 0.106 | 0.626 ± 0.028 | 3.637 ± 0.140 | -1.245 ± 0.047 | 1.000 ± 0.000 | 0.527 ± 0.022 | 1.000 ± 0.000 |
| CA1, 57% of cells removed | 3.190 ± 0.066 | 1.503 ± 0.033 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.190 ± 0.066 | 1.503 ± 0.033 | 3.728 ± 0.140 | -1.131 ± 0.100 | 0.127 ± 0.099 | 0.669 ± 0.028 | 3.601 ± 0.189 | -1.195 ± 0.082 | 1.000 ± 0.000 | 0.526 ± 0.022 | 0.999 ± 0.000 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### cand_p0.09, R1 (CA1 comparator), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.337 ± 0.029 | 0.754 ± 0.021 | 0.015 ± 0.002 | 0.547 ± 0.028 | 0.502 ± 0.034 | 0.338 ± 0.035 | 0.214 ± 0.032 | 0.083 ± 0.034 |
| No CA3 recurrent connections | 0.328 ± 0.028 | 0.742 ± 0.025 | 0.016 ± 0.002 | 0.540 ± 0.027 | 0.487 ± 0.027 | 0.323 ± 0.036 | 0.206 ± 0.033 | 0.081 ± 0.030 |
| No CA3 (EC to CA1 only) | 0.227 ± 0.024 | 0.949 ± 0.011 | 0.094 ± 0.004 | -0.069 ± 0.032 | 0.311 ± 0.017 | 0.345 ± 0.022 | 0.329 ± 0.026 | 0.217 ± 0.033 |
| No DG | 0.097 ± 0.026 | 0.001 ± 0.001 | 0.000 ± 0.000 | 0.148 ± 0.034 | 0.125 ± 0.025 | 0.105 ± 0.029 | 0.081 ± 0.026 | 0.026 ± 0.028 |
| Perforant path, 75% kept | 0.338 ± 0.029 | 0.759 ± 0.026 | 0.017 ± 0.003 | 0.541 ± 0.026 | 0.502 ± 0.029 | 0.345 ± 0.033 | 0.220 ± 0.034 | 0.084 ± 0.035 |
| Perforant path, 50% kept | 0.337 ± 0.028 | 0.769 ± 0.024 | 0.018 ± 0.003 | 0.532 ± 0.034 | 0.507 ± 0.033 | 0.344 ± 0.029 | 0.215 ± 0.034 | 0.084 ± 0.031 |
| Perforant path, 25% kept | 0.339 ± 0.029 | 0.772 ± 0.026 | 0.020 ± 0.003 | 0.526 ± 0.033 | 0.514 ± 0.027 | 0.353 ± 0.033 | 0.219 ± 0.033 | 0.083 ± 0.033 |
| CA1, 57% of cells removed | 0.328 ± 0.024 | 0.537 ± 0.026 | 0.010 ± 0.002 | 0.573 ± 0.020 | 0.485 ± 0.028 | 0.316 ± 0.032 | 0.196 ± 0.027 | 0.072 ± 0.025 |
| No CA1 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 75.4 ± 2.1 | 24.6 ± 2.1 | 0.0 ± 0.1 | 1.5 ± 0.2 | 58.5 ± 1.7 | 40.0 ± 1.7 | 0.0 ± 0.0 | 24.8 ± 2.1 | 75.2 ± 2.1 |
| No CA3 recurrent connections | 74.2 ± 2.5 | 25.8 ± 2.5 | 0.1 ± 0.1 | 1.6 ± 0.2 | 56.9 ± 1.6 | 41.6 ± 1.6 | 0.0 ± 0.0 | 24.1 ± 1.7 | 75.9 ± 1.7 |
| No CA3 (EC to CA1 only) | 94.9 ± 1.1 | 5.1 ± 1.1 | 0.0 ± 0.0 | 9.4 ± 0.4 | 85.5 ± 0.8 | 5.1 ± 0.6 | 0.0 ± 0.0 | 62.9 ± 2.1 | 37.1 ± 2.1 |
| No DG | 0.1 ± 0.1 | 51.3 ± 2.3 | 48.6 ± 2.2 | 0.0 ± 0.0 | 26.6 ± 1.6 | 73.4 ± 1.6 | 0.0 ± 0.0 | 16.9 ± 2.2 | 83.1 ± 2.2 |
| Perforant path, 75% kept | 75.9 ± 2.6 | 24.1 ± 2.6 | 0.0 ± 0.1 | 1.7 ± 0.3 | 58.5 ± 1.7 | 39.8 ± 1.7 | 0.0 ± 0.0 | 24.7 ± 2.2 | 75.3 ± 2.2 |
| Perforant path, 50% kept | 76.9 ± 2.4 | 23.1 ± 2.4 | 0.0 ± 0.1 | 1.8 ± 0.3 | 58.9 ± 1.6 | 39.3 ± 1.6 | 0.0 ± 0.0 | 25.2 ± 2.0 | 74.8 ± 2.0 |
| Perforant path, 25% kept | 77.2 ± 2.6 | 22.8 ± 2.6 | 0.0 ± 0.1 | 2.0 ± 0.3 | 58.8 ± 1.6 | 39.2 ± 1.6 | 0.0 ± 0.0 | 24.9 ± 2.2 | 75.1 ± 2.2 |
| CA1, 57% of cells removed | 53.7 ± 2.6 | 46.3 ± 2.7 | 0.1 ± 0.1 | 1.0 ± 0.2 | 56.0 ± 1.5 | 43.0 ± 1.5 | 0.0 ± 0.0 | 23.2 ± 1.5 | 76.8 ± 1.5 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 7.6 ± 1.0 | 0.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 7.9 ± 1.2 | 0.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 42.5 ± 1.8 | 4.4 ± 0.9 | 0.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 8.4 ± 1.3 | 0.1 ± 0.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 9.0 ± 1.4 | 0.1 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 10.0 ± 1.3 | 0.1 ± 0.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| CA1, 57% of cells removed | 4.8 ± 1.1 | 0.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 79.6 ± 1.5 | 75.0 ± 2.7 | 58.6 ± 2.4 | 46.2 ± 1.9 | 33.1 ± 2.2 |
| No CA3 recurrent connections | 78.1 ± 1.7 | 72.8 ± 1.9 | 56.4 ± 2.6 | 44.7 ± 2.1 | 32.2 ± 2.2 |
| No CA3 (EC to CA1 only) | 56.0 ± 2.1 | 93.9 ± 1.0 | 97.4 ± 0.6 | 95.7 ± 0.8 | 84.6 ± 1.9 |
| No DG | 31.7 ± 2.6 | 29.4 ± 1.6 | 27.4 ± 1.5 | 25.0 ± 1.9 | 19.5 ± 1.8 |
| Perforant path, 75% kept | 78.7 ± 1.7 | 74.8 ± 2.2 | 59.2 ± 2.3 | 46.7 ± 2.0 | 33.1 ± 2.3 |
| Perforant path, 50% kept | 78.4 ± 2.3 | 75.9 ± 2.5 | 59.6 ± 2.0 | 46.8 ± 2.3 | 33.6 ± 2.1 |
| Perforant path, 25% kept | 77.5 ± 2.0 | 76.2 ± 2.0 | 60.1 ± 2.4 | 46.7 ± 1.9 | 33.1 ± 2.0 |
| CA1, 57% of cells removed | 80.5 ± 1.3 | 71.6 ± 2.2 | 54.8 ± 2.3 | 42.7 ± 1.9 | 30.4 ± 1.7 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.783 ± 0.067 | 1.206 ± 0.033 | 0.935 ± 0.050 | 2.630 ± 0.025 | 2.848 ± 0.068 | 0.739 ± 0.048 | 3.709 ± 0.123 | -1.175 ± 0.094 | 0.934 ± 0.085 | 0.213 ± 0.036 | 2.775 ± 0.131 | -1.642 ± 0.084 | 1.000 ± 0.000 | 0.744 ± 0.015 | 0.987 ± 0.002 |
| No CA3 recurrent connections | 3.746 ± 0.078 | 1.225 ± 0.039 | 0.949 ± 0.061 | 2.623 ± 0.031 | 2.797 ± 0.091 | 0.750 ± 0.054 | 3.664 ± 0.170 | -1.129 ± 0.099 | 0.916 ± 0.080 | 0.245 ± 0.027 | 2.748 ± 0.174 | -1.587 ± 0.094 | 0.999 ± 0.000 | 0.737 ± 0.015 | 0.985 ± 0.002 |
| No CA3 (EC to CA1 only) | 4.728 ± 0.095 | 0.734 ± 0.047 | 1.781 ± 0.024 | 2.207 ± 0.012 | 2.947 ± 0.090 | -0.157 ± 0.053 | 2.770 ± 0.055 | -1.713 ± 0.028 | 1.309 ± 0.098 | -0.982 ± 0.034 | 1.461 ± 0.064 | -2.367 ± 0.032 | 1.000 ± 0.000 | 0.865 ± 0.009 | 0.977 ± 0.003 |
| No DG | 0.154 ± 0.205 | 3.021 ± 0.102 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.602 ± 0.205 | 3.245 ± 0.102 | 0.994 ± 0.123 | 0.463 ± 0.042 | 0.334 ± 0.099 | 0.793 ± 0.052 | 0.660 ± 0.072 | 0.296 ± 0.037 | 0.708 ± 0.023 | 0.602 ± 0.021 | 0.639 ± 0.020 |
| Perforant path, 75% kept | 3.801 ± 0.083 | 1.197 ± 0.041 | 0.980 ± 0.066 | 2.608 ± 0.033 | 2.821 ± 0.087 | 0.708 ± 0.061 | 3.749 ± 0.101 | -1.189 ± 0.075 | 0.944 ± 0.086 | 0.213 ± 0.038 | 2.805 ± 0.122 | -1.661 ± 0.055 | 1.000 ± 0.000 | 0.746 ± 0.015 | 0.986 ± 0.002 |
| Perforant path, 50% kept | 3.832 ± 0.079 | 1.182 ± 0.039 | 1.005 ± 0.063 | 2.595 ± 0.031 | 2.827 ± 0.075 | 0.679 ± 0.060 | 3.731 ± 0.120 | -1.198 ± 0.065 | 0.939 ± 0.080 | 0.198 ± 0.035 | 2.792 ± 0.117 | -1.667 ± 0.057 | 1.000 ± 0.000 | 0.748 ± 0.015 | 0.986 ± 0.002 |
| Perforant path, 25% kept | 3.843 ± 0.086 | 1.176 ± 0.043 | 1.048 ± 0.055 | 2.574 ± 0.027 | 2.795 ± 0.086 | 0.652 ± 0.058 | 3.742 ± 0.113 | -1.193 ± 0.070 | 0.952 ± 0.083 | 0.202 ± 0.037 | 2.790 ± 0.116 | -1.669 ± 0.057 | 1.000 ± 0.000 | 0.749 ± 0.015 | 0.985 ± 0.002 |
| CA1, 57% of cells removed | 3.190 ± 0.066 | 1.503 ± 0.033 | 0.755 ± 0.085 | 2.720 ± 0.042 | 2.435 ± 0.089 | 1.126 ± 0.062 | 3.728 ± 0.140 | -1.131 ± 0.100 | 0.908 ± 0.071 | 0.279 ± 0.027 | 2.820 ± 0.167 | -1.585 ± 0.086 | 1.000 ± 0.000 | 0.735 ± 0.016 | 0.980 ± 0.002 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### cand_p0.09, R2 (final-state support), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.018 ± 0.020 | 0.816 ± 0.019 | 0.013 ± 0.006 | 0.041 ± 0.037 | 0.008 ± 0.029 | 0.004 ± 0.039 | 0.012 ± 0.024 | 0.024 ± 0.052 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.009 ± 0.006 | 0.810 ± 0.017 | 0.010 ± 0.006 | 0.027 ± 0.031 | 0.005 ± 0.031 | 0.001 ± 0.031 | -0.003 ± 0.029 | 0.014 ± 0.038 |
| Perforant path, 50% kept | 0.008 ± 0.013 | 0.801 ± 0.018 | 0.008 ± 0.004 | 0.029 ± 0.033 | 0.005 ± 0.023 | -0.009 ± 0.042 | 0.003 ± 0.032 | 0.010 ± 0.036 |
| Perforant path, 25% kept | 0.001 ± 0.008 | 0.789 ± 0.020 | 0.005 ± 0.004 | 0.022 ± 0.037 | -0.007 ± 0.021 | -0.013 ± 0.034 | -0.008 ± 0.020 | 0.010 ± 0.032 |
| CA1, 57% of cells removed | 0.018 ± 0.020 | 0.816 ± 0.019 | 0.013 ± 0.006 | 0.041 ± 0.037 | 0.008 ± 0.029 | 0.004 ± 0.039 | 0.012 ± 0.024 | 0.024 ± 0.052 |
| No CA1 | 0.018 ± 0.020 | 0.816 ± 0.019 | 0.013 ± 0.006 | 0.041 ± 0.037 | 0.008 ± 0.029 | 0.004 ± 0.039 | 0.012 ± 0.024 | 0.024 ± 0.052 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 82.9 ± 1.4 | 13.6 ± 1.2 | 3.5 ± 0.5 | 1.2 ± 0.6 | 18.2 ± 1.9 | 80.5 ± 2.4 | 1.3 ± 0.8 | 16.4 ± 2.8 | 82.2 ± 2.8 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 82.1 ± 1.5 | 14.0 ± 1.5 | 3.8 ± 0.8 | 1.0 ± 0.6 | 15.2 ± 1.7 | 83.8 ± 2.2 | 1.1 ± 0.6 | 14.3 ± 1.5 | 84.6 ± 1.9 |
| Perforant path, 50% kept | 80.9 ± 1.6 | 15.1 ± 1.6 | 3.9 ± 0.7 | 0.8 ± 0.4 | 12.9 ± 1.8 | 86.3 ± 2.1 | 0.8 ± 0.4 | 12.1 ± 1.9 | 87.1 ± 1.9 |
| Perforant path, 25% kept | 79.5 ± 2.0 | 16.2 ± 1.9 | 4.3 ± 0.8 | 0.5 ± 0.4 | 11.0 ± 1.3 | 88.5 ± 1.6 | 0.6 ± 0.3 | 10.9 ± 1.6 | 88.5 ± 1.7 |
| CA1, 57% of cells removed | 82.9 ± 1.4 | 13.6 ± 1.2 | 3.5 ± 0.5 | 1.2 ± 0.6 | 18.2 ± 1.9 | 80.5 ± 2.4 | 1.3 ± 0.8 | 16.4 ± 2.8 | 82.2 ± 2.8 |
| No CA1 | 82.9 ± 1.4 | 13.6 ± 1.2 | 3.5 ± 0.5 | 1.2 ± 0.6 | 18.2 ± 1.9 | 80.5 ± 2.4 | 1.3 ± 0.8 | 16.4 ± 2.8 | 82.2 ± 2.8 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 1.5 ± 1.4 | 0.9 ± 0.9 | 1.2 ± 0.9 | 0.8 ± 0.8 | 1.8 ± 1.5 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 1.3 ± 1.4 | 0.5 ± 0.6 | 1.1 ± 0.9 | 1.2 ± 1.2 | 1.1 ± 1.1 |
| Perforant path, 50% kept | 1.0 ± 1.1 | 0.5 ± 0.5 | 1.0 ± 0.8 | 0.6 ± 0.8 | 1.1 ± 1.2 |
| Perforant path, 25% kept | 0.7 ± 0.8 | 0.1 ± 0.3 | 0.9 ± 0.7 | 0.6 ± 0.7 | 0.5 ± 1.0 |
| CA1, 57% of cells removed | 1.5 ± 1.4 | 0.9 ± 0.9 | 1.2 ± 0.9 | 0.8 ± 0.8 | 1.8 ± 1.5 |
| No CA1 | 1.5 ± 1.4 | 0.9 ± 0.9 | 1.2 ± 0.9 | 0.8 ± 0.8 | 1.8 ± 1.5 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 20.6 ± 3.7 | 17.2 ± 4.1 | 16.9 ± 3.3 | 17.6 ± 4.1 | 18.9 ± 3.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 17.0 ± 3.4 | 14.8 ± 4.2 | 14.4 ± 3.5 | 14.1 ± 3.7 | 15.7 ± 2.9 |
| Perforant path, 50% kept | 15.0 ± 4.3 | 12.6 ± 3.2 | 11.2 ± 4.5 | 12.5 ± 3.4 | 13.1 ± 2.5 |
| Perforant path, 25% kept | 13.0 ± 4.3 | 10.2 ± 1.9 | 9.6 ± 3.3 | 10.1 ± 2.7 | 11.9 ± 3.2 |
| CA1, 57% of cells removed | 20.6 ± 3.7 | 17.2 ± 4.1 | 16.9 ± 3.3 | 17.6 ± 4.1 | 18.9 ± 3.0 |
| No CA1 | 20.6 ± 3.7 | 17.2 ± 4.1 | 16.9 ± 3.3 | 17.6 ± 4.1 | 18.9 ± 3.0 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.189 ± 0.240 | 0.646 ± 0.098 | 0.002 ± 0.217 | 2.239 ± 0.148 | 3.186 ± 0.151 | 0.645 ± 0.085 | 2.729 ± 0.125 | -0.437 ± 0.063 | 0.065 ± 0.065 | 0.895 ± 0.092 | 2.664 ± 0.112 | -0.470 ± 0.051 | 0.979 ± 0.004 | 0.511 ± 0.015 | 0.978 ± 0.004 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.516 ± 0.011 | 0.497 ± 0.008 | 0.519 ± 0.015 |
| Perforant path, 75% kept | 3.212 ± 0.209 | 0.686 ± 0.100 | -0.034 ± 0.238 | 2.309 ± 0.168 | 3.246 ± 0.241 | 0.703 ± 0.101 | 2.782 ± 0.124 | -0.373 ± 0.056 | 0.032 ± 0.042 | 1.002 ± 0.079 | 2.750 ± 0.119 | -0.389 ± 0.064 | 0.980 ± 0.005 | 0.510 ± 0.015 | 0.979 ± 0.004 |
| Perforant path, 50% kept | 3.299 ± 0.305 | 0.776 ± 0.121 | 0.027 ± 0.351 | 2.412 ± 0.163 | 3.272 ± 0.232 | 0.762 ± 0.096 | 2.883 ± 0.130 | -0.310 ± 0.054 | 0.037 ± 0.063 | 1.113 ± 0.084 | 2.846 ± 0.100 | -0.329 ± 0.068 | 0.981 ± 0.004 | 0.508 ± 0.016 | 0.981 ± 0.004 |
| Perforant path, 25% kept | 3.311 ± 0.204 | 0.833 ± 0.086 | -0.066 ± 0.282 | 2.521 ± 0.172 | 3.377 ± 0.280 | 0.866 ± 0.130 | 2.911 ± 0.140 | -0.253 ± 0.044 | 0.002 ± 0.049 | 1.201 ± 0.077 | 2.908 ± 0.124 | -0.254 ± 0.051 | 0.982 ± 0.004 | 0.507 ± 0.017 | 0.982 ± 0.003 |
| CA1, 57% of cells removed | 3.189 ± 0.240 | 0.646 ± 0.098 | 0.002 ± 0.217 | 2.239 ± 0.148 | 3.186 ± 0.151 | 0.645 ± 0.085 | 2.729 ± 0.125 | -0.437 ± 0.063 | 0.065 ± 0.065 | 0.895 ± 0.092 | 2.664 ± 0.112 | -0.470 ± 0.051 | 0.979 ± 0.004 | 0.511 ± 0.015 | 0.978 ± 0.004 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### cand_p0.09, R2 (final-state support), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.032 ± 0.025 | 0.816 ± 0.019 | 0.056 ± 0.008 | 0.196 ± 0.032 | 0.124 ± 0.026 | -0.005 ± 0.026 | -0.066 ± 0.026 | -0.091 ± 0.028 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.024 ± 0.015 | 0.810 ± 0.017 | 0.049 ± 0.005 | 0.197 ± 0.022 | 0.110 ± 0.021 | -0.023 ± 0.021 | -0.074 ± 0.018 | -0.091 ± 0.013 |
| Perforant path, 50% kept | 0.022 ± 0.019 | 0.801 ± 0.018 | 0.043 ± 0.005 | 0.203 ± 0.025 | 0.093 ± 0.022 | -0.030 ± 0.021 | -0.071 ± 0.021 | -0.086 ± 0.022 |
| Perforant path, 25% kept | 0.011 ± 0.013 | 0.789 ± 0.020 | 0.039 ± 0.005 | 0.197 ± 0.021 | 0.064 ± 0.016 | -0.042 ± 0.015 | -0.077 ± 0.013 | -0.088 ± 0.018 |
| CA1, 57% of cells removed | 0.032 ± 0.025 | 0.816 ± 0.019 | 0.056 ± 0.008 | 0.196 ± 0.032 | 0.124 ± 0.026 | -0.005 ± 0.026 | -0.066 ± 0.026 | -0.091 ± 0.028 |
| No CA1 | 0.032 ± 0.025 | 0.816 ± 0.019 | 0.056 ± 0.008 | 0.196 ± 0.032 | 0.124 ± 0.026 | -0.005 ± 0.026 | -0.066 ± 0.026 | -0.091 ± 0.028 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 82.9 ± 1.4 | 13.6 ± 1.2 | 3.5 ± 0.5 | 5.6 ± 0.8 | 19.6 ± 1.2 | 74.8 ± 1.8 | 1.3 ± 0.8 | 16.4 ± 2.8 | 82.2 ± 2.8 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 82.1 ± 1.5 | 14.0 ± 1.5 | 3.8 ± 0.8 | 4.9 ± 0.5 | 16.7 ± 1.4 | 78.4 ± 1.7 | 1.1 ± 0.6 | 14.3 ± 1.5 | 84.6 ± 1.9 |
| Perforant path, 50% kept | 80.9 ± 1.6 | 15.1 ± 1.6 | 3.9 ± 0.7 | 4.3 ± 0.5 | 14.3 ± 1.4 | 81.4 ± 1.5 | 0.8 ± 0.4 | 12.1 ± 1.9 | 87.1 ± 1.9 |
| Perforant path, 25% kept | 79.5 ± 2.0 | 16.2 ± 1.9 | 4.3 ± 0.8 | 3.9 ± 0.5 | 11.9 ± 1.0 | 84.1 ± 1.3 | 0.6 ± 0.3 | 10.9 ± 1.6 | 88.5 ± 1.7 |
| CA1, 57% of cells removed | 82.9 ± 1.4 | 13.6 ± 1.2 | 3.5 ± 0.5 | 5.6 ± 0.8 | 19.6 ± 1.2 | 74.8 ± 1.8 | 1.3 ± 0.8 | 16.4 ± 2.8 | 82.2 ± 2.8 |
| No CA1 | 82.9 ± 1.4 | 13.6 ± 1.2 | 3.5 ± 0.5 | 5.6 ± 0.8 | 19.6 ± 1.2 | 74.8 ± 1.8 | 1.3 ± 0.8 | 16.4 ± 2.8 | 82.2 ± 2.8 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 22.8 ± 2.2 | 4.0 ± 1.4 | 0.7 ± 0.4 | 0.3 ± 0.4 | 0.1 ± 0.2 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 21.1 ± 2.1 | 3.0 ± 0.7 | 0.4 ± 0.2 | 0.1 ± 0.2 | 0.0 ± 0.1 |
| Perforant path, 50% kept | 18.9 ± 2.3 | 2.3 ± 0.5 | 0.3 ± 0.2 | 0.1 ± 0.2 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 17.4 ± 2.3 | 1.9 ± 0.6 | 0.2 ± 0.2 | 0.1 ± 0.1 | 0.0 ± 0.0 |
| CA1, 57% of cells removed | 22.8 ± 2.2 | 4.0 ± 1.4 | 0.7 ± 0.4 | 0.3 ± 0.4 | 0.1 ± 0.2 |
| No CA1 | 22.8 ± 2.2 | 4.0 ± 1.4 | 0.7 ± 0.4 | 0.3 ± 0.4 | 0.1 ± 0.2 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 36.1 ± 1.7 | 28.9 ± 1.4 | 15.9 ± 1.7 | 9.8 ± 2.1 | 7.3 ± 1.1 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 34.0 ± 1.9 | 25.3 ± 1.8 | 12.0 ± 2.2 | 6.9 ± 1.8 | 5.2 ± 0.9 |
| Perforant path, 50% kept | 32.4 ± 2.7 | 21.4 ± 1.8 | 9.1 ± 1.5 | 5.0 ± 1.7 | 3.5 ± 1.1 |
| Perforant path, 25% kept | 30.6 ± 2.3 | 17.3 ± 1.7 | 6.7 ± 1.4 | 3.2 ± 1.0 | 2.0 ± 0.7 |
| CA1, 57% of cells removed | 36.1 ± 1.7 | 28.9 ± 1.4 | 15.9 ± 1.7 | 9.8 ± 2.1 | 7.3 ± 1.1 |
| No CA1 | 36.1 ± 1.7 | 28.9 ± 1.4 | 15.9 ± 1.7 | 9.8 ± 2.1 | 7.3 ± 1.1 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.189 ± 0.240 | 0.646 ± 0.098 | 0.648 ± 0.189 | 1.916 ± 0.125 | 2.540 ± 0.085 | 0.322 ± 0.045 | 2.729 ± 0.125 | -0.437 ± 0.063 | 0.258 ± 0.084 | 0.798 ± 0.075 | 2.471 ± 0.094 | -0.566 ± 0.039 | 0.979 ± 0.004 | 0.533 ± 0.013 | 0.960 ± 0.004 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.516 ± 0.011 | 0.814 ± 0.021 | 0.202 ± 0.023 |
| Perforant path, 75% kept | 3.212 ± 0.209 | 0.686 ± 0.100 | 0.640 ± 0.192 | 1.972 ± 0.106 | 2.572 ± 0.076 | 0.366 ± 0.039 | 2.782 ± 0.124 | -0.373 ± 0.056 | 0.232 ± 0.074 | 0.902 ± 0.057 | 2.550 ± 0.106 | -0.489 ± 0.053 | 0.980 ± 0.005 | 0.518 ± 0.013 | 0.963 ± 0.004 |
| Perforant path, 50% kept | 3.299 ± 0.305 | 0.776 ± 0.121 | 0.709 ± 0.271 | 2.071 ± 0.140 | 2.590 ± 0.088 | 0.421 ± 0.036 | 2.883 ± 0.130 | -0.310 ± 0.054 | 0.237 ± 0.087 | 1.013 ± 0.062 | 2.645 ± 0.100 | -0.429 ± 0.048 | 0.981 ± 0.004 | 0.505 ± 0.011 | 0.966 ± 0.003 |
| Perforant path, 25% kept | 3.311 ± 0.204 | 0.833 ± 0.086 | 0.726 ± 0.173 | 2.125 ± 0.099 | 2.585 ± 0.088 | 0.470 ± 0.047 | 2.911 ± 0.140 | -0.253 ± 0.044 | 0.201 ± 0.070 | 1.102 ± 0.061 | 2.710 ± 0.097 | -0.354 ± 0.050 | 0.982 ± 0.004 | 0.492 ± 0.011 | 0.968 ± 0.003 |
| CA1, 57% of cells removed | 3.189 ± 0.240 | 0.646 ± 0.098 | 0.648 ± 0.189 | 1.916 ± 0.125 | 2.540 ± 0.085 | 0.322 ± 0.045 | 2.729 ± 0.125 | -0.437 ± 0.063 | 0.258 ± 0.084 | 0.798 ± 0.075 | 2.471 ± 0.094 | -0.566 ± 0.039 | 0.979 ± 0.004 | 0.533 ± 0.013 | 0.960 ± 0.004 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### cand_p0.09, R3 (starting-state familiarity), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.014 ± 0.019 | 0.789 ± 0.045 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | -0.000 ± 0.001 | 1.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.008 ± 0.028 | 0.715 ± 0.048 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | -0.002 ± 0.028 | 0.608 ± 0.050 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.018 ± 0.013 | 0.421 ± 0.043 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.014 ± 0.019 | 0.789 ± 0.045 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.014 ± 0.019 | 0.789 ± 0.045 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 79.9 ± 4.3 | 0.0 ± 0.0 | 20.1 ± 4.3 | 78.9 ± 4.5 | 0.0 ± 0.0 | 21.1 ± 4.5 | 78.5 ± 4.4 | 0.0 ± 0.0 | 21.5 ± 4.4 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 100.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.1 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 71.9 ± 4.9 | 0.0 ± 0.0 | 28.1 ± 4.9 | 71.5 ± 4.8 | 0.0 ± 0.0 | 28.5 ± 4.8 | 71.1 ± 3.8 | 0.0 ± 0.0 | 28.9 ± 3.8 |
| Perforant path, 50% kept | 60.1 ± 5.5 | 0.0 ± 0.0 | 39.9 ± 5.5 | 60.8 ± 5.0 | 0.0 ± 0.0 | 39.2 ± 5.0 | 60.3 ± 5.6 | 0.0 ± 0.0 | 39.7 ± 5.6 |
| Perforant path, 25% kept | 44.4 ± 4.9 | 0.0 ± 0.0 | 55.6 ± 4.9 | 42.1 ± 4.3 | 0.0 ± 0.0 | 57.9 ± 4.3 | 42.6 ± 5.7 | 0.0 ± 0.0 | 57.4 ± 5.7 |
| CA1, 57% of cells removed | 79.9 ± 4.3 | 0.0 ± 0.0 | 20.1 ± 4.3 | 78.9 ± 4.5 | 0.0 ± 0.0 | 21.1 ± 4.5 | 78.5 ± 4.4 | 0.0 ± 0.0 | 21.5 ± 4.4 |
| No CA1 | 79.9 ± 4.3 | 0.0 ± 0.0 | 20.1 ± 4.3 | 78.9 ± 4.5 | 0.0 ± 0.0 | 21.1 ± 4.5 | 78.5 ± 4.4 | 0.0 ± 0.0 | 21.5 ± 4.4 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 76.6 ± 6.9 | 77.8 ± 4.8 | 79.9 ± 5.7 | 80.4 ± 6.9 | 79.4 ± 5.8 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 70.7 ± 6.6 | 69.2 ± 4.4 | 73.9 ± 7.2 | 71.5 ± 5.9 | 72.3 ± 6.7 |
| Perforant path, 50% kept | 59.2 ± 8.6 | 60.1 ± 4.8 | 60.9 ± 7.1 | 60.7 ± 5.8 | 63.2 ± 7.0 |
| Perforant path, 25% kept | 41.3 ± 6.1 | 42.7 ± 6.5 | 43.7 ± 4.6 | 41.5 ± 3.5 | 41.5 ± 10.1 |
| CA1, 57% of cells removed | 76.6 ± 6.9 | 77.8 ± 4.8 | 79.9 ± 5.7 | 80.4 ± 6.9 | 79.4 ± 5.8 |
| No CA1 | 76.6 ± 6.9 | 77.8 ± 4.8 | 79.9 ± 5.7 | 80.4 ± 6.9 | 79.4 ± 5.8 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| CA1, 57% of cells removed | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 0.049 ± 0.064 | -0.820 ± 0.150 | 0.014 ± 0.067 | -0.802 ± 0.152 | 0.035 ± 0.100 | -0.827 ± 0.148 | 0.049 ± 0.064 | -0.820 ± 0.150 | 0.014 ± 0.067 | -0.802 ± 0.152 | 0.035 ± 0.100 | -0.827 ± 0.148 | 0.521 ± 0.015 | 0.500 ± 0.020 | 0.521 ± 0.017 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | -0.034 ± 0.108 | -3.081 ± 0.054 | 0.000 ± 0.000 | -3.098 ± 0.000 | -0.034 ± 0.108 | -3.081 ± 0.054 | -0.034 ± 0.108 | -3.081 ± 0.054 | 0.000 ± 0.000 | -3.098 ± 0.000 | -0.034 ± 0.108 | -3.081 ± 0.054 | 0.483 ± 0.024 | 0.499 ± 0.020 | 0.486 ± 0.017 |
| Perforant path, 75% kept | 0.025 ± 0.085 | -0.572 ± 0.123 | 0.014 ± 0.101 | -0.566 ± 0.118 | 0.011 ± 0.089 | -0.579 ± 0.139 | 0.025 ± 0.085 | -0.572 ± 0.123 | 0.014 ± 0.101 | -0.566 ± 0.118 | 0.011 ± 0.089 | -0.579 ± 0.139 | 0.517 ± 0.012 | 0.505 ± 0.019 | 0.513 ± 0.018 |
| Perforant path, 50% kept | -0.004 ± 0.071 | -0.261 ± 0.142 | 0.014 ± 0.072 | -0.270 ± 0.137 | -0.018 ± 0.079 | -0.268 ± 0.135 | -0.004 ± 0.071 | -0.261 ± 0.142 | 0.014 ± 0.072 | -0.270 ± 0.137 | -0.018 ± 0.079 | -0.268 ± 0.135 | 0.506 ± 0.013 | 0.501 ± 0.015 | 0.504 ± 0.017 |
| Perforant path, 25% kept | 0.047 ± 0.034 | 0.165 ± 0.133 | -0.010 ± 0.073 | 0.194 ± 0.122 | 0.057 ± 0.055 | 0.170 ± 0.113 | 0.047 ± 0.034 | 0.165 ± 0.133 | -0.010 ± 0.073 | 0.194 ± 0.122 | 0.057 ± 0.055 | 0.170 ± 0.113 | 0.507 ± 0.012 | 0.497 ± 0.019 | 0.510 ± 0.012 |
| CA1, 57% of cells removed | 0.049 ± 0.064 | -0.820 ± 0.150 | 0.014 ± 0.067 | -0.802 ± 0.152 | 0.035 ± 0.100 | -0.827 ± 0.148 | 0.049 ± 0.064 | -0.820 ± 0.150 | 0.014 ± 0.067 | -0.802 ± 0.152 | 0.035 ± 0.100 | -0.827 ± 0.148 | 0.521 ± 0.015 | 0.500 ± 0.020 | 0.521 ± 0.017 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### cand_p0.09, R3 (starting-state familiarity), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.014 ± 0.019 | 0.918 ± 0.035 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | -0.000 ± 0.001 | 1.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.008 ± 0.028 | 0.860 ± 0.034 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | -0.002 ± 0.028 | 0.724 ± 0.069 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.018 ± 0.013 | 0.519 ± 0.068 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.014 ± 0.019 | 0.918 ± 0.035 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.014 ± 0.019 | 0.918 ± 0.035 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 79.9 ± 4.3 | 0.0 ± 0.0 | 20.1 ± 4.3 | 91.8 ± 3.5 | 0.0 ± 0.0 | 8.2 ± 3.5 | 78.5 ± 4.4 | 0.0 ± 0.0 | 21.5 ± 4.4 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 100.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.1 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 71.9 ± 4.9 | 0.0 ± 0.0 | 28.1 ± 4.9 | 86.0 ± 3.4 | 0.0 ± 0.0 | 14.0 ± 3.4 | 71.1 ± 3.8 | 0.0 ± 0.0 | 28.9 ± 3.8 |
| Perforant path, 50% kept | 60.1 ± 5.5 | 0.0 ± 0.0 | 39.9 ± 5.5 | 72.4 ± 6.9 | 0.0 ± 0.0 | 27.6 ± 6.9 | 60.3 ± 5.6 | 0.0 ± 0.0 | 39.7 ± 5.6 |
| Perforant path, 25% kept | 44.4 ± 4.9 | 0.0 ± 0.0 | 55.6 ± 4.9 | 51.9 ± 6.8 | 0.0 ± 0.0 | 48.1 ± 6.8 | 42.6 ± 5.7 | 0.0 ± 0.0 | 57.4 ± 5.7 |
| CA1, 57% of cells removed | 79.9 ± 4.3 | 0.0 ± 0.0 | 20.1 ± 4.3 | 91.8 ± 3.5 | 0.0 ± 0.0 | 8.2 ± 3.5 | 78.5 ± 4.4 | 0.0 ± 0.0 | 21.5 ± 4.4 |
| No CA1 | 79.9 ± 4.3 | 0.0 ± 0.0 | 20.1 ± 4.3 | 91.8 ± 3.5 | 0.0 ± 0.0 | 8.2 ± 3.5 | 78.5 ± 4.4 | 0.0 ± 0.0 | 21.5 ± 4.4 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 92.4 ± 3.3 | 92.1 ± 3.6 | 91.6 ± 4.2 | 91.3 ± 3.6 | 91.5 ± 3.4 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 87.5 ± 3.4 | 85.8 ± 3.2 | 86.0 ± 3.7 | 86.2 ± 3.6 | 84.8 ± 3.8 |
| Perforant path, 50% kept | 74.0 ± 6.8 | 73.5 ± 6.4 | 71.8 ± 7.3 | 71.4 ± 7.1 | 71.5 ± 7.5 |
| Perforant path, 25% kept | 52.4 ± 7.2 | 52.2 ± 6.6 | 51.8 ± 6.6 | 51.2 ± 7.2 | 51.8 ± 7.6 |
| CA1, 57% of cells removed | 92.4 ± 3.3 | 92.1 ± 3.6 | 91.6 ± 4.2 | 91.3 ± 3.6 | 91.5 ± 3.4 |
| No CA1 | 92.4 ± 3.3 | 92.1 ± 3.6 | 91.6 ± 4.2 | 91.3 ± 3.6 | 91.5 ± 3.4 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| CA1, 57% of cells removed | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 0.049 ± 0.064 | -0.820 ± 0.150 | 0.631 ± 0.129 | -1.111 ± 0.196 | -0.582 ± 0.162 | -1.135 ± 0.190 | 0.049 ± 0.064 | -0.820 ± 0.150 | 0.631 ± 0.129 | -1.111 ± 0.196 | -0.582 ± 0.162 | -1.135 ± 0.190 | 0.521 ± 0.015 | 0.603 ± 0.022 | 0.421 ± 0.020 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | -0.034 ± 0.108 | -3.081 ± 0.054 | 0.449 ± 0.000 | -3.322 ± 0.000 | -0.483 ± 0.108 | -3.305 ± 0.054 | -0.034 ± 0.108 | -3.081 ± 0.054 | 0.449 ± 0.000 | -3.322 ± 0.000 | -0.483 ± 0.108 | -3.305 ± 0.054 | 0.483 ± 0.024 | 0.441 ± 0.041 | 0.540 ± 0.034 |
| Perforant path, 75% kept | 0.025 ± 0.085 | -0.572 ± 0.123 | 0.534 ± 0.127 | -0.827 ± 0.122 | -0.509 ± 0.136 | -0.839 ± 0.138 | 0.025 ± 0.085 | -0.572 ± 0.123 | 0.534 ± 0.127 | -0.827 ± 0.122 | -0.509 ± 0.136 | -0.839 ± 0.138 | 0.517 ± 0.012 | 0.594 ± 0.029 | 0.427 ± 0.032 |
| Perforant path, 50% kept | -0.004 ± 0.071 | -0.261 ± 0.142 | 0.345 ± 0.112 | -0.436 ± 0.175 | -0.349 ± 0.118 | -0.434 ± 0.173 | -0.004 ± 0.071 | -0.261 ± 0.142 | 0.345 ± 0.112 | -0.436 ± 0.175 | -0.349 ± 0.118 | -0.434 ± 0.173 | 0.506 ± 0.013 | 0.571 ± 0.026 | 0.436 ± 0.028 |
| Perforant path, 25% kept | 0.047 ± 0.034 | 0.165 ± 0.133 | 0.237 ± 0.082 | 0.070 ± 0.153 | -0.190 ± 0.080 | 0.047 ± 0.144 | 0.047 ± 0.034 | 0.165 ± 0.133 | 0.237 ± 0.082 | 0.070 ± 0.153 | -0.190 ± 0.080 | 0.047 ± 0.144 | 0.507 ± 0.012 | 0.554 ± 0.021 | 0.455 ± 0.019 |
| CA1, 57% of cells removed | 0.049 ± 0.064 | -0.820 ± 0.150 | 0.631 ± 0.129 | -1.111 ± 0.196 | -0.582 ± 0.162 | -1.135 ± 0.190 | 0.049 ± 0.064 | -0.820 ± 0.150 | 0.631 ± 0.129 | -1.111 ± 0.196 | -0.582 ± 0.162 | -1.135 ± 0.190 | 0.521 ± 0.015 | 0.603 ± 0.022 | 0.421 ± 0.020 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### cand_p0.09, R3s (self-support of the starting state), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.014 ± 0.011 | 0.802 ± 0.022 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | -0.001 ± 0.001 | 0.999 ± 0.001 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.019 ± 0.030 | 0.643 ± 0.035 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.010 ± 0.022 | 0.401 ± 0.028 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.008 ± 0.013 | 0.153 ± 0.024 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.014 ± 0.011 | 0.802 ± 0.022 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.014 ± 0.011 | 0.802 ± 0.022 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 81.2 ± 2.6 | 0.0 ± 0.0 | 18.8 ± 2.6 | 80.2 ± 2.2 | 0.0 ± 0.0 | 19.8 ± 2.2 | 79.8 ± 2.1 | 0.0 ± 0.0 | 20.2 ± 2.1 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 99.9 ± 0.1 | 0.0 ± 0.0 | 0.1 ± 0.1 | 99.9 ± 0.1 | 0.0 ± 0.0 | 0.1 ± 0.1 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 65.9 ± 4.5 | 0.0 ± 0.0 | 34.1 ± 4.5 | 64.3 ± 3.5 | 0.0 ± 0.0 | 35.7 ± 3.5 | 64.0 ± 3.4 | 0.0 ± 0.0 | 36.0 ± 3.4 |
| Perforant path, 50% kept | 40.9 ± 3.4 | 0.0 ± 0.0 | 59.1 ± 3.4 | 40.1 ± 2.8 | 0.0 ± 0.0 | 59.9 ± 2.8 | 39.9 ± 3.2 | 0.0 ± 0.0 | 60.1 ± 3.2 |
| Perforant path, 25% kept | 16.1 ± 2.1 | 0.0 ± 0.0 | 83.9 ± 2.1 | 15.3 ± 2.4 | 0.0 ± 0.0 | 84.7 ± 2.4 | 15.3 ± 2.9 | 0.0 ± 0.0 | 84.7 ± 2.9 |
| CA1, 57% of cells removed | 81.2 ± 2.6 | 0.0 ± 0.0 | 18.8 ± 2.6 | 80.2 ± 2.2 | 0.0 ± 0.0 | 19.8 ± 2.2 | 79.8 ± 2.1 | 0.0 ± 0.0 | 20.2 ± 2.1 |
| No CA1 | 81.2 ± 2.6 | 0.0 ± 0.0 | 18.8 ± 2.6 | 80.2 ± 2.2 | 0.0 ± 0.0 | 19.8 ± 2.2 | 79.8 ± 2.1 | 0.0 ± 0.0 | 20.2 ± 2.1 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 75.9 ± 5.1 | 78.4 ± 4.5 | 83.4 ± 2.8 | 82.2 ± 4.7 | 80.6 ± 4.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 99.8 ± 0.5 | 100.0 ± 0.0 | 100.0 ± 0.0 | 99.9 ± 0.3 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 61.1 ± 6.0 | 62.7 ± 5.8 | 66.6 ± 4.9 | 64.4 ± 4.8 | 65.9 ± 6.8 |
| Perforant path, 50% kept | 39.6 ± 6.7 | 40.3 ± 4.2 | 39.3 ± 4.8 | 38.8 ± 2.5 | 42.6 ± 3.4 |
| Perforant path, 25% kept | 13.5 ± 3.1 | 16.4 ± 2.8 | 15.8 ± 4.5 | 16.1 ± 2.9 | 14.3 ± 5.1 |
| CA1, 57% of cells removed | 75.9 ± 5.1 | 78.4 ± 4.5 | 83.4 ± 2.8 | 82.2 ± 4.7 | 80.6 ± 4.0 |
| No CA1 | 75.9 ± 5.1 | 78.4 ± 4.5 | 83.4 ± 2.8 | 82.2 ± 4.7 | 80.6 ± 4.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| CA1, 57% of cells removed | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 0.053 ± 0.044 | -0.863 ± 0.086 | 0.013 ± 0.065 | -0.843 ± 0.072 | 0.040 ± 0.065 | -0.869 ± 0.087 | 0.053 ± 0.044 | -0.863 ± 0.086 | 0.013 ± 0.065 | -0.843 ± 0.072 | 0.040 ± 0.065 | -0.869 ± 0.087 | 0.521 ± 0.016 | 0.500 ± 0.012 | 0.521 ± 0.020 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | -0.085 ± 0.185 | -3.055 ± 0.092 | -0.102 ± 0.165 | -3.047 ± 0.083 | 0.017 ± 0.284 | -3.004 ± 0.102 | -0.085 ± 0.185 | -3.055 ± 0.092 | -0.102 ± 0.165 | -3.047 ± 0.083 | 0.017 ± 0.284 | -3.004 ± 0.102 | 0.509 ± 0.021 | 0.510 ± 0.016 | 0.498 ± 0.028 |
| Perforant path, 75% kept | 0.052 ± 0.082 | -0.384 ± 0.100 | 0.008 ± 0.083 | -0.362 ± 0.084 | 0.044 ± 0.069 | -0.388 ± 0.104 | 0.052 ± 0.082 | -0.384 ± 0.100 | 0.008 ± 0.083 | -0.362 ± 0.084 | 0.044 ± 0.069 | -0.388 ± 0.104 | 0.517 ± 0.013 | 0.504 ± 0.020 | 0.513 ± 0.021 |
| Perforant path, 50% kept | 0.026 ± 0.056 | 0.244 ± 0.081 | 0.007 ± 0.047 | 0.254 ± 0.075 | 0.019 ± 0.045 | 0.241 ± 0.078 | 0.026 ± 0.056 | 0.244 ± 0.081 | 0.007 ± 0.047 | 0.254 ± 0.075 | 0.019 ± 0.045 | 0.241 ± 0.078 | 0.507 ± 0.012 | 0.503 ± 0.011 | 0.504 ± 0.012 |
| Perforant path, 25% kept | 0.036 ± 0.056 | 1.008 ± 0.100 | -0.001 ± 0.121 | 1.027 ± 0.095 | 0.037 ± 0.094 | 1.008 ± 0.083 | 0.036 ± 0.056 | 1.008 ± 0.100 | -0.001 ± 0.121 | 1.027 ± 0.095 | 0.037 ± 0.094 | 1.008 ± 0.083 | 0.506 ± 0.019 | 0.498 ± 0.022 | 0.508 ± 0.016 |
| CA1, 57% of cells removed | 0.053 ± 0.044 | -0.863 ± 0.086 | 0.013 ± 0.065 | -0.843 ± 0.072 | 0.040 ± 0.065 | -0.869 ± 0.087 | 0.053 ± 0.044 | -0.863 ± 0.086 | 0.013 ± 0.065 | -0.843 ± 0.072 | 0.040 ± 0.065 | -0.869 ± 0.087 | 0.521 ± 0.016 | 0.500 ± 0.012 | 0.521 ± 0.020 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### cand_p0.09, R3s (self-support of the starting state), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.014 ± 0.011 | 0.982 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | -0.001 ± 0.001 | 1.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.019 ± 0.030 | 0.932 ± 0.011 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.010 ± 0.022 | 0.740 ± 0.044 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.008 ± 0.013 | 0.329 ± 0.048 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.014 ± 0.011 | 0.982 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.014 ± 0.011 | 0.982 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 81.2 ± 2.6 | 0.0 ± 0.0 | 18.8 ± 2.6 | 98.2 ± 0.4 | 0.0 ± 0.0 | 1.8 ± 0.4 | 79.8 ± 2.1 | 0.0 ± 0.0 | 20.2 ± 2.1 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 99.9 ± 0.1 | 0.0 ± 0.0 | 0.1 ± 0.1 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 65.9 ± 4.5 | 0.0 ± 0.0 | 34.1 ± 4.5 | 93.2 ± 1.1 | 0.0 ± 0.0 | 6.8 ± 1.1 | 64.0 ± 3.4 | 0.0 ± 0.0 | 36.0 ± 3.4 |
| Perforant path, 50% kept | 40.9 ± 3.4 | 0.0 ± 0.0 | 59.1 ± 3.4 | 74.0 ± 4.4 | 0.0 ± 0.0 | 26.0 ± 4.4 | 39.9 ± 3.2 | 0.0 ± 0.0 | 60.1 ± 3.2 |
| Perforant path, 25% kept | 16.1 ± 2.1 | 0.0 ± 0.0 | 83.9 ± 2.1 | 32.9 ± 4.8 | 0.0 ± 0.0 | 67.1 ± 4.8 | 15.3 ± 2.9 | 0.0 ± 0.0 | 84.7 ± 2.9 |
| CA1, 57% of cells removed | 81.2 ± 2.6 | 0.0 ± 0.0 | 18.8 ± 2.6 | 98.2 ± 0.4 | 0.0 ± 0.0 | 1.8 ± 0.4 | 79.8 ± 2.1 | 0.0 ± 0.0 | 20.2 ± 2.1 |
| No CA1 | 81.2 ± 2.6 | 0.0 ± 0.0 | 18.8 ± 2.6 | 98.2 ± 0.4 | 0.0 ± 0.0 | 1.8 ± 0.4 | 79.8 ± 2.1 | 0.0 ± 0.0 | 20.2 ± 2.1 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 98.4 ± 0.6 | 98.6 ± 0.4 | 98.2 ± 0.8 | 98.1 ± 0.6 | 97.9 ± 0.8 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 94.3 ± 1.3 | 93.3 ± 1.4 | 93.1 ± 1.3 | 93.2 ± 1.8 | 92.1 ± 2.0 |
| Perforant path, 50% kept | 75.7 ± 4.4 | 75.2 ± 3.7 | 72.5 ± 5.0 | 72.9 ± 5.2 | 73.6 ± 4.4 |
| Perforant path, 25% kept | 33.8 ± 5.7 | 33.3 ± 5.5 | 33.3 ± 4.5 | 31.8 ± 4.6 | 32.1 ± 5.4 |
| CA1, 57% of cells removed | 98.4 ± 0.6 | 98.6 ± 0.4 | 98.2 ± 0.8 | 98.1 ± 0.6 | 97.9 ± 0.8 |
| No CA1 | 98.4 ± 0.6 | 98.6 ± 0.4 | 98.2 ± 0.8 | 98.1 ± 0.6 | 97.9 ± 0.8 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| CA1, 57% of cells removed | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 0.053 ± 0.044 | -0.863 ± 0.086 | 1.273 ± 0.107 | -1.472 ± 0.073 | -1.220 ± 0.124 | -1.499 ± 0.082 | 0.053 ± 0.044 | -0.863 ± 0.086 | 1.273 ± 0.107 | -1.472 ± 0.073 | -1.220 ± 0.124 | -1.499 ± 0.082 | 0.521 ± 0.016 | 0.821 ± 0.011 | 0.201 ± 0.017 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | -0.085 ± 0.185 | -3.055 ± 0.092 | 0.449 ± 0.000 | -3.322 ± 0.000 | -0.534 ± 0.185 | -3.279 ± 0.092 | -0.085 ± 0.185 | -3.055 ± 0.092 | 0.449 ± 0.000 | -3.322 ± 0.000 | -0.534 ± 0.185 | -3.279 ± 0.092 | 0.509 ± 0.021 | 0.846 ± 0.017 | 0.160 ± 0.020 |
| Perforant path, 75% kept | 0.052 ± 0.082 | -0.384 ± 0.100 | 1.136 ± 0.095 | -0.926 ± 0.079 | -1.084 ± 0.111 | -0.952 ± 0.093 | 0.052 ± 0.082 | -0.384 ± 0.100 | 1.136 ± 0.095 | -0.926 ± 0.079 | -1.084 ± 0.111 | -0.952 ± 0.093 | 0.517 ± 0.013 | 0.788 ± 0.013 | 0.231 ± 0.019 |
| Perforant path, 50% kept | 0.026 ± 0.056 | 0.244 ± 0.081 | 0.905 ± 0.113 | -0.195 ± 0.097 | -0.880 ± 0.097 | -0.208 ± 0.104 | 0.026 ± 0.056 | 0.244 ± 0.081 | 0.905 ± 0.113 | -0.195 ± 0.097 | -0.880 ± 0.097 | -0.208 ± 0.104 | 0.507 ± 0.012 | 0.739 ± 0.021 | 0.271 ± 0.023 |
| Perforant path, 25% kept | 0.036 ± 0.056 | 1.008 ± 0.100 | 0.579 ± 0.070 | 0.737 ± 0.122 | -0.542 ± 0.082 | 0.718 ± 0.104 | 0.036 ± 0.056 | 1.008 ± 0.100 | 0.579 ± 0.070 | 0.737 ± 0.122 | -0.542 ± 0.082 | 0.718 ± 0.104 | 0.506 ± 0.019 | 0.668 ± 0.015 | 0.338 ± 0.020 |
| CA1, 57% of cells removed | 0.053 ± 0.044 | -0.863 ± 0.086 | 1.273 ± 0.107 | -1.472 ± 0.073 | -1.220 ± 0.124 | -1.499 ± 0.082 | 0.053 ± 0.044 | -0.863 ± 0.086 | 1.273 ± 0.107 | -1.472 ± 0.073 | -1.220 ± 0.124 | -1.499 ± 0.082 | 0.521 ± 0.016 | 0.821 ± 0.011 | 0.201 ± 0.017 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### cand_p0.09, each arm with its own thresholds, R1 (CA1 comparator), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.337 ± 0.029 | 0.754 ± 0.021 | 0.015 ± 0.002 | 0.547 ± 0.028 | 0.502 ± 0.034 | 0.338 ± 0.035 | 0.214 ± 0.032 | 0.083 ± 0.034 |
| No CA3 recurrent connections | 0.326 ± 0.028 | 0.755 ± 0.025 | 0.017 ± 0.003 | 0.535 ± 0.027 | 0.487 ± 0.028 | 0.323 ± 0.037 | 0.205 ± 0.033 | 0.081 ± 0.031 |
| No CA3 (EC to CA1 only) | 0.536 ± 0.018 | 0.739 ± 0.016 | 0.026 ± 0.003 | 0.614 ± 0.019 | 0.721 ± 0.019 | 0.644 ± 0.020 | 0.478 ± 0.030 | 0.224 ± 0.022 |
| No DG | 0.000 ± 0.000 | 0.145 ± 0.033 | 0.830 ± 0.016 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.339 ± 0.029 | 0.759 ± 0.026 | 0.017 ± 0.003 | 0.540 ± 0.026 | 0.502 ± 0.029 | 0.346 ± 0.033 | 0.220 ± 0.034 | 0.084 ± 0.035 |
| Perforant path, 50% kept | 0.338 ± 0.029 | 0.760 ± 0.024 | 0.018 ± 0.003 | 0.535 ± 0.035 | 0.508 ± 0.033 | 0.344 ± 0.030 | 0.216 ± 0.033 | 0.085 ± 0.030 |
| Perforant path, 25% kept | 0.340 ± 0.028 | 0.751 ± 0.025 | 0.018 ± 0.002 | 0.534 ± 0.030 | 0.512 ± 0.027 | 0.352 ± 0.034 | 0.219 ± 0.031 | 0.084 ± 0.032 |
| CA1, 57% of cells removed | 0.309 ± 0.026 | 0.782 ± 0.018 | 0.028 ± 0.003 | 0.475 ± 0.016 | 0.473 ± 0.025 | 0.319 ± 0.034 | 0.198 ± 0.033 | 0.079 ± 0.031 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### cand_p0.09, each arm with its own thresholds, R2 (final-state support), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.032 ± 0.025 | 0.816 ± 0.019 | 0.056 ± 0.008 | 0.196 ± 0.032 | 0.124 ± 0.026 | -0.005 ± 0.026 | -0.066 ± 0.026 | -0.091 ± 0.028 |
| No DG | 0.000 ± 0.000 | 0.008 ± 0.012 | 0.975 ± 0.005 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.020 ± 0.017 | 0.817 ± 0.016 | 0.052 ± 0.006 | 0.191 ± 0.026 | 0.112 ± 0.023 | -0.023 ± 0.023 | -0.079 ± 0.021 | -0.101 ± 0.018 |
| Perforant path, 50% kept | 0.014 ± 0.017 | 0.819 ± 0.019 | 0.049 ± 0.006 | 0.194 ± 0.030 | 0.106 ± 0.024 | -0.034 ± 0.021 | -0.088 ± 0.020 | -0.110 ± 0.017 |
| Perforant path, 25% kept | -0.000 ± 0.016 | 0.817 ± 0.021 | 0.046 ± 0.006 | 0.193 ± 0.026 | 0.082 ± 0.027 | -0.053 ± 0.017 | -0.100 ± 0.025 | -0.122 ± 0.017 |
| CA1, 57% of cells removed | 0.032 ± 0.025 | 0.816 ± 0.019 | 0.056 ± 0.008 | 0.196 ± 0.032 | 0.124 ± 0.026 | -0.005 ± 0.026 | -0.066 ± 0.026 | -0.091 ± 0.028 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### cand_p0.09, each arm with its own thresholds, R3 (starting-state familiarity), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.000 ± 0.000 | 0.014 ± 0.019 | 0.918 ± 0.035 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | -0.016 ± 0.015 | 0.950 ± 0.016 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.011 ± 0.029 | 0.919 ± 0.022 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.007 ± 0.018 | 0.908 ± 0.029 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.006 ± 0.014 | 0.930 ± 0.015 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.014 ± 0.019 | 0.918 ± 0.035 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### cand_p0.09, each arm with its own thresholds, R3s (self-support of the starting state), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.000 ± 0.000 | 0.014 ± 0.011 | 0.982 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.009 ± 0.018 | 0.992 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.012 ± 0.023 | 0.975 ± 0.006 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.001 ± 0.019 | 0.964 ± 0.010 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.006 ± 0.015 | 0.938 ± 0.016 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.014 ± 0.011 | 0.982 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### cand_p0.09, older adults' criteria, R1 (CA1 comparator), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 76.7 ± 2.2 | 23.3 ± 2.2 | 0.0 ± 0.1 | 1.6 ± 0.2 | 66.9 ± 1.7 | 31.5 ± 1.6 | 0.0 ± 0.0 | 35.2 ± 2.0 | 64.8 ± 2.0 |
| Perforant path, 75% kept | 77.6 ± 2.4 | 22.4 ± 2.4 | 0.0 ± 0.1 | 1.8 ± 0.3 | 66.9 ± 1.7 | 31.2 ± 1.6 | 0.0 ± 0.0 | 35.4 ± 2.3 | 64.6 ± 2.3 |
| Perforant path, 50% kept | 77.3 ± 2.4 | 22.7 ± 2.4 | 0.0 ± 0.1 | 1.9 ± 0.3 | 67.3 ± 1.7 | 30.9 ± 1.6 | 0.0 ± 0.0 | 35.4 ± 2.2 | 64.6 ± 2.2 |
| Perforant path, 25% kept | 76.7 ± 2.4 | 23.2 ± 2.5 | 0.0 ± 0.1 | 2.0 ± 0.2 | 67.3 ± 1.4 | 30.7 ± 1.3 | 0.0 ± 0.0 | 35.3 ± 2.2 | 64.7 ± 2.2 |

### cand_p0.09, older adults' criteria, R2 (final-state support), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 83.8 ± 1.5 | 14.1 ± 1.5 | 2.1 ± 0.4 | 6.0 ± 0.8 | 27.7 ± 1.6 | 66.2 ± 2.1 | 1.4 ± 0.9 | 25.4 ± 2.9 | 73.1 ± 3.0 |
| Perforant path, 75% kept | 83.8 ± 1.3 | 14.0 ± 1.4 | 2.1 ± 0.7 | 5.5 ± 0.6 | 26.2 ± 1.5 | 68.3 ± 1.8 | 1.3 ± 0.6 | 25.8 ± 2.8 | 72.9 ± 3.0 |
| Perforant path, 50% kept | 84.0 ± 1.7 | 14.1 ± 1.8 | 1.9 ± 0.6 | 5.2 ± 0.7 | 24.7 ± 2.0 | 70.2 ± 2.2 | 1.2 ± 0.5 | 24.6 ± 2.7 | 74.2 ± 2.8 |
| Perforant path, 25% kept | 83.7 ± 1.8 | 14.6 ± 1.9 | 1.7 ± 0.6 | 4.9 ± 0.6 | 23.7 ± 1.9 | 71.4 ± 2.0 | 1.1 ± 0.4 | 25.5 ± 2.5 | 73.4 ± 2.8 |

### cand_p0.09, older adults' criteria, R3 (starting-state familiarity), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 81.2 ± 4.3 | 0.0 ± 0.0 | 18.8 ± 4.3 | 92.3 ± 3.3 | 0.0 ± 0.0 | 7.7 ± 3.3 | 79.5 ± 4.1 | 0.0 ± 0.0 | 20.5 ± 4.1 |
| Perforant path, 75% kept | 80.7 ± 3.9 | 0.0 ± 0.0 | 19.3 ± 3.9 | 92.3 ± 2.1 | 0.0 ± 0.0 | 7.7 ± 2.1 | 79.6 ± 2.8 | 0.0 ± 0.0 | 20.4 ± 2.8 |
| Perforant path, 50% kept | 79.8 ± 3.5 | 0.0 ± 0.0 | 20.2 ± 3.5 | 91.1 ± 2.9 | 0.0 ± 0.0 | 8.9 ± 2.9 | 79.0 ± 3.6 | 0.0 ± 0.0 | 21.0 ± 3.6 |
| Perforant path, 25% kept | 81.8 ± 2.5 | 0.0 ± 0.0 | 18.2 ± 2.5 | 94.3 ± 1.3 | 0.0 ± 0.0 | 5.7 ± 1.3 | 81.3 ± 2.8 | 0.0 ± 0.0 | 18.7 ± 2.8 |

### cand_p0.09, older adults' criteria, R3s (self-support of the starting state), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 82.4 ± 2.5 | 0.0 ± 0.0 | 17.6 ± 2.5 | 98.4 ± 0.4 | 0.0 ± 0.0 | 1.6 ± 0.4 | 81.0 ± 2.2 | 0.0 ± 0.0 | 19.0 ± 2.2 |
| Perforant path, 75% kept | 82.3 ± 3.6 | 0.0 ± 0.0 | 17.7 ± 3.6 | 97.8 ± 0.5 | 0.0 ± 0.0 | 2.2 ± 0.5 | 81.4 ± 2.4 | 0.0 ± 0.0 | 18.6 ± 2.4 |
| Perforant path, 50% kept | 81.8 ± 2.0 | 0.0 ± 0.0 | 18.2 ± 2.0 | 96.7 ± 0.9 | 0.0 ± 0.0 | 3.3 ± 0.9 | 82.2 ± 2.1 | 0.0 ± 0.0 | 17.8 ± 2.1 |
| Perforant path, 25% kept | 81.9 ± 2.4 | 0.0 ± 0.0 | 18.1 ± 2.4 | 94.9 ± 1.3 | 0.0 ± 0.0 | 5.1 ± 1.3 | 81.4 ± 2.8 | 0.0 ± 0.0 | 18.6 ± 2.8 |

## evaluation candidate, plateau share 0.3 (twenty-third amendment)

### cand_p0.30, R1 (CA1 comparator), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.034 ± 0.030 | 0.753 ± 0.025 | 0.000 ± 0.000 | 0.217 ± 0.053 | 0.103 ± 0.053 | 0.019 ± 0.052 | -0.039 ± 0.051 | -0.115 ± 0.036 |
| No CA3 recurrent connections | 0.035 ± 0.029 | 0.699 ± 0.026 | 0.000 ± 0.000 | 0.212 ± 0.056 | 0.107 ± 0.053 | 0.028 ± 0.044 | -0.038 ± 0.044 | -0.119 ± 0.038 |
| No CA3 (EC to CA1 only) | 0.082 ± 0.019 | 0.938 ± 0.013 | 0.000 ± 0.001 | 0.333 ± 0.030 | 0.218 ± 0.031 | 0.100 ± 0.039 | -0.037 ± 0.043 | -0.176 ± 0.058 |
| No DG | 0.019 ± 0.029 | 0.001 ± 0.002 | 0.000 ± 0.000 | 0.120 ± 0.041 | 0.091 ± 0.049 | 0.011 ± 0.035 | -0.024 ± 0.041 | -0.096 ± 0.034 |
| Perforant path, 75% kept | 0.034 ± 0.033 | 0.756 ± 0.022 | 0.000 ± 0.000 | 0.218 ± 0.068 | 0.103 ± 0.052 | 0.023 ± 0.048 | -0.040 ± 0.048 | -0.118 ± 0.039 |
| Perforant path, 50% kept | 0.031 ± 0.034 | 0.757 ± 0.022 | 0.000 ± 0.000 | 0.212 ± 0.068 | 0.098 ± 0.055 | 0.020 ± 0.051 | -0.041 ± 0.051 | -0.118 ± 0.037 |
| Perforant path, 25% kept | 0.032 ± 0.034 | 0.760 ± 0.026 | 0.000 ± 0.000 | 0.213 ± 0.065 | 0.108 ± 0.058 | 0.022 ± 0.052 | -0.046 ± 0.041 | -0.121 ± 0.038 |
| CA1, 57% of cells removed | 0.034 ± 0.033 | 0.530 ± 0.023 | 0.000 ± 0.000 | 0.196 ± 0.058 | 0.108 ± 0.055 | 0.024 ± 0.041 | -0.033 ± 0.041 | -0.113 ± 0.038 |
| No CA1 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 75.3 ± 2.5 | 24.7 ± 2.5 | 0.0 ± 0.1 | 0.0 ± 0.0 | 28.1 ± 1.8 | 71.9 ± 1.8 | 0.0 ± 0.0 | 24.7 ± 1.5 | 75.3 ± 1.5 |
| No CA3 recurrent connections | 69.9 ± 2.6 | 30.1 ± 2.7 | 0.0 ± 0.1 | 0.0 ± 0.0 | 28.1 ± 1.6 | 71.9 ± 1.6 | 0.0 ± 0.0 | 24.7 ± 1.8 | 75.3 ± 1.8 |
| No CA3 (EC to CA1 only) | 93.8 ± 1.3 | 6.2 ± 1.3 | 0.0 ± 0.0 | 0.0 ± 0.1 | 70.9 ± 2.1 | 29.1 ± 2.1 | 0.0 ± 0.0 | 62.6 ± 2.0 | 37.4 ± 2.0 |
| No DG | 0.1 ± 0.2 | 55.6 ± 2.6 | 44.3 ± 2.6 | 0.0 ± 0.0 | 19.5 ± 1.4 | 80.5 ± 1.4 | 0.0 ± 0.0 | 17.6 ± 2.2 | 82.4 ± 2.2 |
| Perforant path, 75% kept | 75.6 ± 2.2 | 24.4 ± 2.2 | 0.0 ± 0.1 | 0.0 ± 0.0 | 28.3 ± 2.0 | 71.7 ± 2.0 | 0.0 ± 0.0 | 24.9 ± 1.8 | 75.1 ± 1.8 |
| Perforant path, 50% kept | 75.7 ± 2.2 | 24.3 ± 2.3 | 0.0 ± 0.1 | 0.0 ± 0.0 | 28.3 ± 1.9 | 71.7 ± 1.9 | 0.0 ± 0.0 | 25.2 ± 1.8 | 74.8 ± 1.8 |
| Perforant path, 25% kept | 76.0 ± 2.6 | 24.0 ± 2.6 | 0.0 ± 0.1 | 0.0 ± 0.0 | 28.3 ± 2.0 | 71.7 ± 2.0 | 0.0 ± 0.0 | 25.1 ± 1.7 | 74.9 ± 1.7 |
| CA1, 57% of cells removed | 53.0 ± 2.3 | 47.0 ± 2.4 | 0.1 ± 0.1 | 0.0 ± 0.0 | 26.6 ± 2.0 | 73.4 ± 2.0 | 0.0 ± 0.0 | 23.2 ± 1.6 | 76.8 ± 1.6 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.1 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| CA1, 57% of cells removed | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 46.4 ± 5.4 | 35.0 ± 4.4 | 26.6 ± 4.4 | 20.8 ± 4.4 | 13.2 ± 2.8 |
| No CA3 recurrent connections | 45.9 ± 5.9 | 35.3 ± 4.0 | 27.5 ± 3.1 | 20.8 ± 4.2 | 12.7 ± 2.9 |
| No CA3 (EC to CA1 only) | 96.0 ± 2.4 | 84.4 ± 3.1 | 72.6 ± 4.2 | 58.9 ± 4.6 | 45.0 ± 6.0 |
| No DG | 29.6 ± 3.7 | 26.6 ± 4.1 | 18.6 ± 2.9 | 15.2 ± 2.8 | 8.0 ± 1.9 |
| Perforant path, 75% kept | 46.7 ± 6.5 | 35.2 ± 4.0 | 27.2 ± 4.0 | 20.9 ± 4.2 | 13.1 ± 3.0 |
| Perforant path, 50% kept | 46.4 ± 6.4 | 35.0 ± 4.5 | 27.2 ± 4.1 | 21.1 ± 4.4 | 13.4 ± 3.0 |
| Perforant path, 25% kept | 46.4 ± 6.2 | 35.8 ± 4.5 | 27.3 ± 4.3 | 20.5 ± 3.6 | 13.0 ± 3.0 |
| CA1, 57% of cells removed | 42.8 ± 5.4 | 34.0 ± 4.1 | 25.6 ± 3.1 | 19.9 ± 3.5 | 11.9 ± 3.2 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.781 ± 0.079 | 1.207 ± 0.040 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.781 ± 0.079 | 1.207 ± 0.040 | 3.712 ± 0.127 | -1.173 ± 0.087 | 0.103 ± 0.091 | 0.631 ± 0.024 | 3.609 ± 0.179 | -1.225 ± 0.062 | 1.000 ± 0.000 | 0.527 ± 0.022 | 1.000 ± 0.000 |
| No CA3 recurrent connections | 3.619 ± 0.075 | 1.289 ± 0.038 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.619 ± 0.075 | 1.289 ± 0.038 | 3.747 ± 0.089 | -1.190 ± 0.074 | 0.106 ± 0.089 | 0.631 ± 0.026 | 3.642 ± 0.138 | -1.243 ± 0.047 | 1.000 ± 0.000 | 0.526 ± 0.023 | 0.999 ± 0.000 |
| No CA3 (EC to CA1 only) | 4.641 ± 0.106 | 0.777 ± 0.053 | 0.034 ± 0.108 | 3.081 ± 0.054 | 4.607 ± 0.166 | 0.760 ± 0.068 | 2.776 ± 0.053 | -1.710 ± 0.027 | 0.228 ± 0.054 | -0.437 ± 0.050 | 2.547 ± 0.061 | -1.824 ± 0.030 | 1.000 ± 0.000 | 0.570 ± 0.017 | 1.000 ± 0.000 |
| No DG | 0.205 ± 0.225 | 2.995 ± 0.113 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.205 ± 0.225 | 2.995 ± 0.113 | 1.077 ± 0.145 | 0.394 ± 0.021 | 0.073 ± 0.108 | 0.897 ± 0.044 | 1.005 ± 0.079 | 0.358 ± 0.042 | 0.730 ± 0.024 | 0.518 ± 0.022 | 0.719 ± 0.017 |
| Perforant path, 75% kept | 3.791 ± 0.068 | 1.202 ± 0.034 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.791 ± 0.068 | 1.202 ± 0.034 | 3.741 ± 0.100 | -1.193 ± 0.070 | 0.103 ± 0.102 | 0.625 ± 0.026 | 3.637 ± 0.149 | -1.245 ± 0.044 | 1.000 ± 0.000 | 0.527 ± 0.023 | 1.000 ± 0.000 |
| Perforant path, 50% kept | 3.795 ± 0.071 | 1.201 ± 0.036 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.795 ± 0.071 | 1.201 ± 0.036 | 3.731 ± 0.093 | -1.198 ± 0.072 | 0.094 ± 0.103 | 0.620 ± 0.022 | 3.637 ± 0.151 | -1.245 ± 0.041 | 1.000 ± 0.000 | 0.527 ± 0.022 | 1.000 ± 0.000 |
| Perforant path, 25% kept | 3.805 ± 0.084 | 1.195 ± 0.042 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.805 ± 0.084 | 1.195 ± 0.042 | 3.735 ± 0.099 | -1.196 ± 0.070 | 0.097 ± 0.103 | 0.623 ± 0.024 | 3.638 ± 0.147 | -1.245 ± 0.046 | 1.000 ± 0.000 | 0.527 ± 0.023 | 1.000 ± 0.000 |
| CA1, 57% of cells removed | 3.172 ± 0.059 | 1.512 ± 0.030 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.172 ± 0.059 | 1.512 ± 0.030 | 3.727 ± 0.148 | -1.132 ± 0.097 | 0.106 ± 0.104 | 0.679 ± 0.024 | 3.621 ± 0.207 | -1.185 ± 0.069 | 0.999 ± 0.000 | 0.525 ± 0.022 | 0.999 ± 0.000 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### cand_p0.30, R1 (CA1 comparator), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.336 ± 0.026 | 0.753 ± 0.025 | 0.014 ± 0.003 | 0.551 ± 0.027 | 0.498 ± 0.025 | 0.335 ± 0.029 | 0.211 ± 0.033 | 0.087 ± 0.030 |
| No CA3 recurrent connections | 0.327 ± 0.026 | 0.699 ± 0.026 | 0.012 ± 0.002 | 0.556 ± 0.027 | 0.483 ± 0.031 | 0.321 ± 0.030 | 0.200 ± 0.030 | 0.078 ± 0.027 |
| No CA3 (EC to CA1 only) | 0.237 ± 0.023 | 0.938 ± 0.013 | 0.085 ± 0.004 | -0.036 ± 0.028 | 0.325 ± 0.016 | 0.347 ± 0.021 | 0.330 ± 0.025 | 0.217 ± 0.033 |
| No DG | 0.089 ± 0.027 | 0.001 ± 0.002 | 0.000 ± 0.000 | 0.138 ± 0.031 | 0.112 ± 0.026 | 0.097 ± 0.034 | 0.082 ± 0.028 | 0.017 ± 0.025 |
| Perforant path, 75% kept | 0.336 ± 0.028 | 0.756 ± 0.022 | 0.016 ± 0.002 | 0.542 ± 0.026 | 0.503 ± 0.026 | 0.338 ± 0.033 | 0.214 ± 0.035 | 0.085 ± 0.030 |
| Perforant path, 50% kept | 0.337 ± 0.027 | 0.757 ± 0.022 | 0.016 ± 0.003 | 0.540 ± 0.026 | 0.505 ± 0.025 | 0.344 ± 0.030 | 0.213 ± 0.035 | 0.084 ± 0.030 |
| Perforant path, 25% kept | 0.340 ± 0.027 | 0.760 ± 0.026 | 0.018 ± 0.002 | 0.535 ± 0.028 | 0.511 ± 0.031 | 0.351 ± 0.030 | 0.217 ± 0.031 | 0.088 ± 0.028 |
| CA1, 57% of cells removed | 0.322 ± 0.023 | 0.530 ± 0.023 | 0.010 ± 0.002 | 0.567 ± 0.023 | 0.470 ± 0.029 | 0.308 ± 0.028 | 0.193 ± 0.024 | 0.074 ± 0.022 |
| No CA1 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 75.3 ± 2.5 | 24.7 ± 2.5 | 0.0 ± 0.1 | 1.4 ± 0.3 | 58.4 ± 1.7 | 40.3 ± 1.7 | 0.0 ± 0.0 | 24.7 ± 1.5 | 75.3 ± 1.5 |
| No CA3 recurrent connections | 69.9 ± 2.6 | 30.1 ± 2.7 | 0.0 ± 0.1 | 1.2 ± 0.2 | 57.4 ± 1.6 | 41.3 ± 1.6 | 0.0 ± 0.0 | 24.7 ± 1.8 | 75.3 ± 1.8 |
| No CA3 (EC to CA1 only) | 93.8 ± 1.3 | 6.2 ± 1.3 | 0.0 ± 0.0 | 8.5 ± 0.4 | 86.3 ± 0.8 | 5.2 ± 0.6 | 0.0 ± 0.0 | 62.6 ± 2.0 | 37.4 ± 2.0 |
| No DG | 0.1 ± 0.2 | 55.6 ± 2.6 | 44.3 ± 2.6 | 0.0 ± 0.0 | 26.5 ± 1.7 | 73.5 ± 1.7 | 0.0 ± 0.0 | 17.6 ± 2.2 | 82.4 ± 2.2 |
| Perforant path, 75% kept | 75.6 ± 2.2 | 24.4 ± 2.2 | 0.0 ± 0.1 | 1.6 ± 0.2 | 58.5 ± 1.8 | 39.9 ± 1.8 | 0.0 ± 0.0 | 24.9 ± 1.8 | 75.1 ± 1.8 |
| Perforant path, 50% kept | 75.7 ± 2.2 | 24.3 ± 2.3 | 0.0 ± 0.1 | 1.6 ± 0.3 | 58.9 ± 1.8 | 39.5 ± 1.8 | 0.0 ± 0.0 | 25.2 ± 1.8 | 74.8 ± 1.8 |
| Perforant path, 25% kept | 76.0 ± 2.6 | 24.0 ± 2.6 | 0.0 ± 0.1 | 1.8 ± 0.2 | 59.1 ± 1.8 | 39.1 ± 1.7 | 0.0 ± 0.0 | 25.1 ± 1.7 | 74.9 ± 1.7 |
| CA1, 57% of cells removed | 53.0 ± 2.3 | 47.0 ± 2.4 | 0.1 ± 0.1 | 1.0 ± 0.2 | 55.4 ± 1.2 | 43.6 ± 1.3 | 0.0 ± 0.0 | 23.2 ± 1.6 | 76.8 ± 1.6 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 6.9 ± 1.3 | 0.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 6.1 ± 1.0 | 0.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 39.5 ± 1.6 | 3.1 ± 0.7 | 0.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 7.7 ± 1.1 | 0.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 8.1 ± 1.3 | 0.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 8.9 ± 1.1 | 0.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| CA1, 57% of cells removed | 4.8 ± 1.2 | 0.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 79.8 ± 2.0 | 74.6 ± 2.0 | 58.2 ± 2.4 | 45.8 ± 2.3 | 33.4 ± 1.9 |
| No CA3 recurrent connections | 80.3 ± 1.7 | 72.9 ± 2.4 | 56.8 ± 2.3 | 44.7 ± 1.9 | 32.4 ± 1.9 |
| No CA3 (EC to CA1 only) | 59.0 ± 2.1 | 95.2 ± 0.8 | 97.3 ± 0.6 | 95.6 ± 0.8 | 84.4 ± 1.9 |
| No DG | 31.4 ± 2.1 | 28.7 ± 1.3 | 27.3 ± 2.1 | 25.7 ± 2.4 | 19.3 ± 1.7 |
| Perforant path, 75% kept | 79.1 ± 1.8 | 75.2 ± 2.0 | 58.7 ± 2.6 | 46.3 ± 2.4 | 33.4 ± 2.1 |
| Perforant path, 50% kept | 79.2 ± 1.7 | 75.7 ± 2.0 | 59.6 ± 2.3 | 46.5 ± 2.3 | 33.6 ± 2.3 |
| Perforant path, 25% kept | 78.5 ± 2.1 | 76.2 ± 2.4 | 60.1 ± 2.1 | 46.8 ± 2.0 | 33.9 ± 2.1 |
| CA1, 57% of cells removed | 79.9 ± 1.4 | 70.2 ± 2.0 | 54.0 ± 1.7 | 42.5 ± 1.4 | 30.6 ± 1.4 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.781 ± 0.079 | 1.207 ± 0.040 | 0.898 ± 0.076 | 2.649 ± 0.038 | 2.884 ± 0.081 | 0.758 ± 0.066 | 3.712 ± 0.127 | -1.173 ± 0.087 | 0.930 ± 0.072 | 0.218 ± 0.028 | 2.783 ± 0.134 | -1.638 ± 0.082 | 1.000 ± 0.000 | 0.742 ± 0.016 | 0.988 ± 0.002 |
| No CA3 recurrent connections | 3.619 ± 0.075 | 1.289 ± 0.038 | 0.852 ± 0.065 | 2.672 ± 0.032 | 2.766 ± 0.080 | 0.863 ± 0.058 | 3.747 ± 0.089 | -1.190 ± 0.074 | 0.903 ± 0.075 | 0.232 ± 0.032 | 2.845 ± 0.122 | -1.641 ± 0.055 | 1.000 ± 0.000 | 0.738 ± 0.015 | 0.986 ± 0.001 |
| No CA3 (EC to CA1 only) | 4.641 ± 0.106 | 0.777 ± 0.053 | 1.728 ± 0.022 | 2.234 ± 0.011 | 2.913 ± 0.100 | -0.087 ± 0.058 | 2.776 ± 0.053 | -1.710 ± 0.027 | 1.307 ± 0.094 | -0.976 ± 0.036 | 1.468 ± 0.065 | -2.364 ± 0.032 | 1.000 ± 0.000 | 0.865 ± 0.009 | 0.977 ± 0.003 |
| No DG | 0.205 ± 0.225 | 2.995 ± 0.113 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.654 ± 0.225 | 3.220 ± 0.113 | 1.077 ± 0.145 | 0.394 ± 0.021 | 0.304 ± 0.098 | 0.781 ± 0.050 | 0.773 ± 0.082 | 0.242 ± 0.042 | 0.730 ± 0.024 | 0.605 ± 0.021 | 0.667 ± 0.017 |
| Perforant path, 75% kept | 3.791 ± 0.068 | 1.202 ± 0.034 | 0.943 ± 0.054 | 2.626 ± 0.027 | 2.848 ± 0.082 | 0.731 ± 0.046 | 3.741 ± 0.100 | -1.193 ± 0.070 | 0.933 ± 0.078 | 0.211 ± 0.035 | 2.808 ± 0.126 | -1.660 ± 0.054 | 1.000 ± 0.000 | 0.746 ± 0.016 | 0.987 ± 0.002 |
| Perforant path, 50% kept | 3.795 ± 0.071 | 1.201 ± 0.036 | 0.958 ± 0.066 | 2.619 ± 0.033 | 2.836 ± 0.085 | 0.721 ± 0.054 | 3.731 ± 0.093 | -1.198 ± 0.072 | 0.934 ± 0.075 | 0.200 ± 0.035 | 2.796 ± 0.122 | -1.665 ± 0.056 | 1.000 ± 0.000 | 0.748 ± 0.016 | 0.986 ± 0.002 |
| Perforant path, 25% kept | 3.805 ± 0.084 | 1.195 ± 0.042 | 0.999 ± 0.051 | 2.598 ± 0.026 | 2.806 ± 0.090 | 0.696 ± 0.053 | 3.735 ± 0.099 | -1.196 ± 0.070 | 0.948 ± 0.075 | 0.197 ± 0.033 | 2.787 ± 0.121 | -1.670 ± 0.056 | 1.000 ± 0.000 | 0.749 ± 0.015 | 0.986 ± 0.002 |
| CA1, 57% of cells removed | 3.172 ± 0.059 | 1.512 ± 0.030 | 0.754 ± 0.102 | 2.721 ± 0.051 | 2.419 ± 0.095 | 1.135 ± 0.069 | 3.727 ± 0.148 | -1.132 ± 0.097 | 0.893 ± 0.070 | 0.285 ± 0.026 | 2.834 ± 0.156 | -1.578 ± 0.090 | 0.999 ± 0.000 | 0.733 ± 0.015 | 0.981 ± 0.002 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### cand_p0.30, R2 (final-state support), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.009 ± 0.020 | 0.807 ± 0.012 | 0.004 ± 0.004 | 0.030 ± 0.045 | -0.009 ± 0.043 | -0.003 ± 0.024 | 0.005 ± 0.038 | 0.022 ± 0.050 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.012 ± 0.016 | 0.793 ± 0.017 | 0.002 ± 0.003 | 0.032 ± 0.035 | -0.001 ± 0.041 | 0.005 ± 0.024 | -0.000 ± 0.026 | 0.027 ± 0.033 |
| Perforant path, 50% kept | 0.009 ± 0.014 | 0.779 ± 0.017 | 0.002 ± 0.003 | 0.031 ± 0.032 | -0.009 ± 0.023 | 0.003 ± 0.029 | 0.001 ± 0.030 | 0.023 ± 0.022 |
| Perforant path, 25% kept | 0.005 ± 0.012 | 0.761 ± 0.014 | 0.002 ± 0.002 | 0.024 ± 0.037 | -0.017 ± 0.017 | 0.001 ± 0.025 | -0.004 ± 0.017 | 0.023 ± 0.026 |
| CA1, 57% of cells removed | 0.009 ± 0.020 | 0.807 ± 0.012 | 0.004 ± 0.004 | 0.030 ± 0.045 | -0.009 ± 0.043 | -0.003 ± 0.024 | 0.005 ± 0.038 | 0.022 ± 0.050 |
| No CA1 | 0.009 ± 0.020 | 0.807 ± 0.012 | 0.004 ± 0.004 | 0.030 ± 0.045 | -0.009 ± 0.043 | -0.003 ± 0.024 | 0.005 ± 0.038 | 0.022 ± 0.050 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 81.2 ± 1.1 | 16.8 ± 1.1 | 2.0 ± 0.7 | 0.4 ± 0.4 | 18.5 ± 2.4 | 81.1 ± 2.5 | 0.5 ± 0.2 | 17.6 ± 2.7 | 81.9 ± 2.7 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 79.7 ± 1.5 | 18.2 ± 1.6 | 2.1 ± 0.8 | 0.2 ± 0.3 | 15.2 ± 2.7 | 84.6 ± 2.7 | 0.4 ± 0.2 | 14.0 ± 2.0 | 85.7 ± 1.9 |
| Perforant path, 50% kept | 78.2 ± 1.7 | 19.6 ± 1.4 | 2.2 ± 0.6 | 0.2 ± 0.3 | 11.8 ± 2.3 | 88.0 ± 2.3 | 0.2 ± 0.2 | 10.8 ± 1.7 | 88.9 ± 1.8 |
| Perforant path, 25% kept | 76.2 ± 1.3 | 21.4 ± 1.3 | 2.4 ± 0.6 | 0.2 ± 0.2 | 9.3 ± 1.8 | 90.5 ± 1.9 | 0.2 ± 0.2 | 8.8 ± 1.5 | 91.1 ± 1.5 |
| CA1, 57% of cells removed | 81.2 ± 1.1 | 16.8 ± 1.1 | 2.0 ± 0.7 | 0.4 ± 0.4 | 18.5 ± 2.4 | 81.1 ± 2.5 | 0.5 ± 0.2 | 17.6 ± 2.7 | 81.9 ± 2.7 |
| No CA1 | 81.2 ± 1.1 | 16.8 ± 1.1 | 2.0 ± 0.7 | 0.4 ± 0.4 | 18.5 ± 2.4 | 81.1 ± 2.5 | 0.5 ± 0.2 | 17.6 ± 2.7 | 81.9 ± 2.7 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 0.1 ± 0.4 | 0.5 ± 0.8 | 0.3 ± 0.6 | 0.6 ± 0.7 | 0.3 ± 0.6 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.1 ± 0.4 | 0.3 ± 0.6 | 0.2 ± 0.6 | 0.4 ± 0.5 | 0.2 ± 0.4 |
| Perforant path, 50% kept | 0.1 ± 0.4 | 0.2 ± 0.4 | 0.2 ± 0.6 | 0.3 ± 0.5 | 0.3 ± 0.8 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.1 ± 0.3 | 0.2 ± 0.6 | 0.3 ± 0.5 | 0.2 ± 0.4 |
| CA1, 57% of cells removed | 0.1 ± 0.4 | 0.5 ± 0.8 | 0.3 ± 0.6 | 0.6 ± 0.7 | 0.3 ± 0.6 |
| No CA1 | 0.1 ± 0.4 | 0.5 ± 0.8 | 0.3 ± 0.6 | 0.6 ± 0.7 | 0.3 ± 0.6 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 20.6 ± 5.8 | 16.7 ± 3.4 | 17.3 ± 4.4 | 18.1 ± 3.9 | 19.8 ± 3.9 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 17.1 ± 5.3 | 13.9 ± 3.9 | 14.5 ± 3.7 | 14.0 ± 3.4 | 16.7 ± 3.2 |
| Perforant path, 50% kept | 13.9 ± 4.6 | 9.9 ± 1.9 | 11.2 ± 3.6 | 10.9 ± 3.2 | 13.1 ± 2.6 |
| Perforant path, 25% kept | 11.2 ± 4.2 | 7.1 ± 1.7 | 8.9 ± 3.0 | 8.4 ± 2.3 | 11.1 ± 2.8 |
| CA1, 57% of cells removed | 20.6 ± 5.8 | 16.7 ± 3.4 | 17.3 ± 4.4 | 18.1 ± 3.9 | 19.8 ± 3.9 |
| No CA1 | 20.6 ± 5.8 | 16.7 ± 3.4 | 17.3 ± 4.4 | 18.1 ± 3.9 | 19.8 ± 3.9 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.423 ± 0.183 | 0.826 ± 0.076 | -0.182 ± 0.337 | 2.629 ± 0.182 | 3.605 ± 0.299 | 0.917 ± 0.163 | 2.978 ± 0.184 | -0.576 ± 0.090 | 0.030 ± 0.075 | 0.898 ± 0.093 | 2.948 ± 0.179 | -0.591 ± 0.089 | 0.987 ± 0.004 | 0.512 ± 0.015 | 0.987 ± 0.004 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.522 ± 0.017 | 0.498 ± 0.014 | 0.524 ± 0.014 |
| Perforant path, 75% kept | 3.476 ± 0.225 | 0.909 ± 0.078 | -0.145 ± 0.282 | 2.719 ± 0.170 | 3.621 ± 0.244 | 0.981 ± 0.135 | 3.095 ± 0.170 | -0.481 ± 0.094 | 0.046 ± 0.060 | 1.044 ± 0.098 | 3.049 ± 0.167 | -0.504 ± 0.109 | 0.988 ± 0.003 | 0.513 ± 0.016 | 0.988 ± 0.003 |
| Perforant path, 50% kept | 3.534 ± 0.231 | 0.989 ± 0.088 | -0.053 ± 0.355 | 2.782 ± 0.164 | 3.586 ± 0.279 | 1.015 ± 0.145 | 3.226 ± 0.146 | -0.389 ± 0.072 | 0.046 ± 0.067 | 1.201 ± 0.102 | 3.180 ± 0.145 | -0.412 ± 0.087 | 0.989 ± 0.003 | 0.510 ± 0.016 | 0.989 ± 0.003 |
| Perforant path, 25% kept | 3.571 ± 0.242 | 1.073 ± 0.098 | -0.022 ± 0.363 | 2.870 ± 0.144 | 3.594 ± 0.235 | 1.084 ± 0.131 | 3.320 ± 0.123 | -0.316 ± 0.084 | 0.028 ± 0.085 | 1.330 ± 0.093 | 3.292 ± 0.155 | -0.330 ± 0.085 | 0.990 ± 0.003 | 0.509 ± 0.018 | 0.990 ± 0.003 |
| CA1, 57% of cells removed | 3.423 ± 0.183 | 0.826 ± 0.076 | -0.182 ± 0.337 | 2.629 ± 0.182 | 3.605 ± 0.299 | 0.917 ± 0.163 | 2.978 ± 0.184 | -0.576 ± 0.090 | 0.030 ± 0.075 | 0.898 ± 0.093 | 2.948 ± 0.179 | -0.591 ± 0.089 | 0.987 ± 0.004 | 0.512 ± 0.015 | 0.987 ± 0.004 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### cand_p0.30, R2 (final-state support), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.061 ± 0.019 | 0.807 ± 0.012 | 0.039 ± 0.005 | 0.286 ± 0.026 | 0.179 ± 0.030 | 0.005 ± 0.021 | -0.066 ± 0.024 | -0.099 ± 0.027 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.053 ± 0.019 | 0.793 ± 0.017 | 0.033 ± 0.005 | 0.289 ± 0.024 | 0.154 ± 0.032 | -0.014 ± 0.023 | -0.070 ± 0.020 | -0.095 ± 0.022 |
| Perforant path, 50% kept | 0.047 ± 0.016 | 0.779 ± 0.017 | 0.027 ± 0.004 | 0.297 ± 0.019 | 0.115 ± 0.027 | -0.024 ± 0.023 | -0.069 ± 0.016 | -0.085 ± 0.019 |
| Perforant path, 25% kept | 0.036 ± 0.010 | 0.761 ± 0.014 | 0.024 ± 0.003 | 0.285 ± 0.017 | 0.073 ± 0.016 | -0.038 ± 0.014 | -0.065 ± 0.009 | -0.077 ± 0.013 |
| CA1, 57% of cells removed | 0.061 ± 0.019 | 0.807 ± 0.012 | 0.039 ± 0.005 | 0.286 ± 0.026 | 0.179 ± 0.030 | 0.005 ± 0.021 | -0.066 ± 0.024 | -0.099 ± 0.027 |
| No CA1 | 0.061 ± 0.019 | 0.807 ± 0.012 | 0.039 ± 0.005 | 0.286 ± 0.026 | 0.179 ± 0.030 | 0.005 ± 0.021 | -0.066 ± 0.024 | -0.099 ± 0.027 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 81.2 ± 1.1 | 16.8 ± 1.1 | 2.0 ± 0.7 | 3.9 ± 0.5 | 23.7 ± 1.6 | 72.4 ± 2.0 | 0.5 ± 0.2 | 17.6 ± 2.7 | 81.9 ± 2.7 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 79.7 ± 1.5 | 18.2 ± 1.6 | 2.1 ± 0.8 | 3.3 ± 0.5 | 19.2 ± 1.3 | 77.4 ± 1.8 | 0.4 ± 0.2 | 14.0 ± 2.0 | 85.7 ± 1.9 |
| Perforant path, 50% kept | 78.2 ± 1.7 | 19.6 ± 1.4 | 2.2 ± 0.6 | 2.7 ± 0.4 | 15.5 ± 1.2 | 81.8 ± 1.3 | 0.2 ± 0.2 | 10.8 ± 1.7 | 88.9 ± 1.8 |
| Perforant path, 25% kept | 76.2 ± 1.3 | 21.4 ± 1.3 | 2.4 ± 0.6 | 2.4 ± 0.3 | 12.3 ± 1.3 | 85.3 ± 1.3 | 0.2 ± 0.2 | 8.8 ± 1.5 | 91.1 ± 1.5 |
| CA1, 57% of cells removed | 81.2 ± 1.1 | 16.8 ± 1.1 | 2.0 ± 0.7 | 3.9 ± 0.5 | 23.7 ± 1.6 | 72.4 ± 2.0 | 0.5 ± 0.2 | 17.6 ± 2.7 | 81.9 ± 2.7 |
| No CA1 | 81.2 ± 1.1 | 16.8 ± 1.1 | 2.0 ± 0.7 | 3.9 ± 0.5 | 23.7 ± 1.6 | 72.4 ± 2.0 | 0.5 ± 0.2 | 17.6 ± 2.7 | 81.9 ± 2.7 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 17.9 ± 2.4 | 1.4 ± 0.6 | 0.1 ± 0.1 | 0.1 ± 0.1 | 0.0 ± 0.1 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 15.5 ± 2.4 | 0.9 ± 0.3 | 0.1 ± 0.1 | 0.0 ± 0.1 | 0.0 ± 0.1 |
| Perforant path, 50% kept | 12.9 ± 1.9 | 0.6 ± 0.3 | 0.0 ± 0.1 | 0.0 ± 0.1 | 0.0 ± 0.1 |
| Perforant path, 25% kept | 11.5 ± 1.8 | 0.4 ± 0.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.1 |
| CA1, 57% of cells removed | 17.9 ± 2.4 | 1.4 ± 0.6 | 0.1 ± 0.1 | 0.1 ± 0.1 | 0.0 ± 0.1 |
| No CA1 | 17.9 ± 2.4 | 1.4 ± 0.6 | 0.1 ± 0.1 | 0.1 ± 0.1 | 0.0 ± 0.1 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 46.2 ± 1.7 | 35.5 ± 3.4 | 18.1 ± 2.4 | 11.0 ± 2.4 | 7.7 ± 1.2 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 42.9 ± 1.4 | 29.3 ± 2.8 | 12.5 ± 2.5 | 7.0 ± 2.0 | 4.5 ± 0.9 |
| Perforant path, 50% kept | 40.5 ± 1.7 | 22.3 ± 2.2 | 8.4 ± 2.3 | 3.9 ± 1.5 | 2.3 ± 0.6 |
| Perforant path, 25% kept | 37.2 ± 1.9 | 16.1 ± 2.3 | 5.0 ± 1.7 | 2.3 ± 1.1 | 1.1 ± 0.4 |
| CA1, 57% of cells removed | 46.2 ± 1.7 | 35.5 ± 3.4 | 18.1 ± 2.4 | 11.0 ± 2.4 | 7.7 ± 1.2 |
| No CA1 | 46.2 ± 1.7 | 35.5 ± 3.4 | 18.1 ± 2.4 | 11.0 ± 2.4 | 7.7 ± 1.2 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.423 ± 0.183 | 0.826 ± 0.076 | 0.775 ± 0.144 | 2.151 ± 0.101 | 2.648 ± 0.079 | 0.439 ± 0.036 | 2.978 ± 0.184 | -0.576 ± 0.090 | 0.318 ± 0.074 | 0.754 ± 0.076 | 2.660 ± 0.166 | -0.735 ± 0.079 | 0.987 ± 0.004 | 0.556 ± 0.012 | 0.970 ± 0.004 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.522 ± 0.017 | 0.847 ± 0.019 | 0.176 ± 0.019 |
| Perforant path, 75% kept | 3.476 ± 0.225 | 0.909 ± 0.078 | 0.812 ± 0.177 | 2.241 ± 0.110 | 2.664 ± 0.091 | 0.503 ± 0.045 | 3.095 ± 0.170 | -0.481 ± 0.094 | 0.313 ± 0.078 | 0.910 ± 0.065 | 2.782 ± 0.177 | -0.637 ± 0.079 | 0.988 ± 0.003 | 0.537 ± 0.013 | 0.972 ± 0.004 |
| Perforant path, 50% kept | 3.534 ± 0.231 | 0.989 ± 0.088 | 0.831 ± 0.213 | 2.341 ± 0.100 | 2.703 ± 0.073 | 0.574 ± 0.046 | 3.226 ± 0.146 | -0.389 ± 0.072 | 0.316 ± 0.082 | 1.066 ± 0.065 | 2.910 ± 0.116 | -0.547 ± 0.062 | 0.989 ± 0.003 | 0.516 ± 0.013 | 0.975 ± 0.003 |
| Perforant path, 25% kept | 3.571 ± 0.242 | 1.073 ± 0.098 | 0.878 ± 0.208 | 2.420 ± 0.120 | 2.694 ± 0.068 | 0.634 ± 0.039 | 3.320 ± 0.123 | -0.316 ± 0.084 | 0.295 ± 0.068 | 1.197 ± 0.066 | 3.025 ± 0.106 | -0.463 ± 0.074 | 0.990 ± 0.003 | 0.496 ± 0.014 | 0.977 ± 0.003 |
| CA1, 57% of cells removed | 3.423 ± 0.183 | 0.826 ± 0.076 | 0.775 ± 0.144 | 2.151 ± 0.101 | 2.648 ± 0.079 | 0.439 ± 0.036 | 2.978 ± 0.184 | -0.576 ± 0.090 | 0.318 ± 0.074 | 0.754 ± 0.076 | 2.660 ± 0.166 | -0.735 ± 0.079 | 0.987 ± 0.004 | 0.556 ± 0.012 | 0.970 ± 0.004 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### cand_p0.30, R3 (starting-state familiarity), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.021 ± 0.019 | 0.795 ± 0.046 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.000 | 1.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.020 ± 0.036 | 0.687 ± 0.057 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.024 ± 0.019 | 0.584 ± 0.055 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.011 ± 0.027 | 0.428 ± 0.038 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.021 ± 0.019 | 0.795 ± 0.046 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.021 ± 0.019 | 0.795 ± 0.046 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 80.4 ± 3.4 | 0.0 ± 0.0 | 19.6 ± 3.4 | 79.5 ± 4.6 | 0.0 ± 0.0 | 20.5 ± 4.6 | 78.3 ± 5.0 | 0.0 ± 0.0 | 21.7 ± 5.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 69.7 ± 4.1 | 0.0 ± 0.0 | 30.3 ± 4.1 | 68.7 ± 5.7 | 0.0 ± 0.0 | 31.3 ± 5.7 | 67.7 ± 4.5 | 0.0 ± 0.0 | 32.3 ± 4.5 |
| Perforant path, 50% kept | 59.2 ± 5.4 | 0.0 ± 0.0 | 40.8 ± 5.4 | 58.4 ± 5.5 | 0.0 ± 0.0 | 41.6 ± 5.5 | 56.9 ± 5.5 | 0.0 ± 0.0 | 43.1 ± 5.5 |
| Perforant path, 25% kept | 43.5 ± 4.6 | 0.0 ± 0.0 | 56.5 ± 4.6 | 42.8 ± 3.8 | 0.0 ± 0.0 | 57.2 ± 3.8 | 42.4 ± 4.0 | 0.0 ± 0.0 | 57.6 ± 4.0 |
| CA1, 57% of cells removed | 80.4 ± 3.4 | 0.0 ± 0.0 | 19.6 ± 3.4 | 79.5 ± 4.6 | 0.0 ± 0.0 | 20.5 ± 4.6 | 78.3 ± 5.0 | 0.0 ± 0.0 | 21.7 ± 5.0 |
| No CA1 | 80.4 ± 3.4 | 0.0 ± 0.0 | 19.6 ± 3.4 | 79.5 ± 4.6 | 0.0 ± 0.0 | 20.5 ± 4.6 | 78.3 ± 5.0 | 0.0 ± 0.0 | 21.7 ± 5.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 75.6 ± 5.6 | 78.5 ± 6.5 | 80.3 ± 5.0 | 80.7 ± 5.0 | 82.2 ± 6.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 65.4 ± 5.9 | 68.0 ± 6.9 | 67.4 ± 8.9 | 70.9 ± 6.8 | 71.3 ± 7.1 |
| Perforant path, 50% kept | 57.5 ± 6.1 | 58.4 ± 6.9 | 55.4 ± 6.7 | 58.4 ± 8.1 | 62.6 ± 5.9 |
| Perforant path, 25% kept | 39.4 ± 5.4 | 42.9 ± 6.1 | 42.2 ± 5.9 | 44.0 ± 5.1 | 44.9 ± 4.8 |
| CA1, 57% of cells removed | 75.6 ± 5.6 | 78.5 ± 6.5 | 80.3 ± 5.0 | 80.7 ± 5.0 | 82.2 ± 6.0 |
| No CA1 | 75.6 ± 5.6 | 78.5 ± 6.5 | 80.3 ± 5.0 | 80.7 ± 5.0 | 82.2 ± 6.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| CA1, 57% of cells removed | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 0.069 ± 0.061 | -0.824 ± 0.142 | 0.041 ± 0.093 | -0.810 ± 0.159 | 0.028 ± 0.089 | -0.845 ± 0.136 | 0.069 ± 0.061 | -0.824 ± 0.142 | 0.041 ± 0.093 | -0.810 ± 0.159 | 0.028 ± 0.089 | -0.845 ± 0.136 | 0.520 ± 0.015 | 0.506 ± 0.014 | 0.514 ± 0.016 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.000 ± 0.000 | -3.098 ± 0.000 | 0.000 ± 0.000 | -3.098 ± 0.000 | 0.000 ± 0.000 | -3.098 ± 0.000 | 0.000 ± 0.000 | -3.098 ± 0.000 | 0.000 ± 0.000 | -3.098 ± 0.000 | 0.000 ± 0.000 | -3.098 ± 0.000 | 0.465 ± 0.020 | 0.500 ± 0.015 | 0.464 ± 0.015 |
| Perforant path, 75% kept | 0.056 ± 0.100 | -0.490 ± 0.112 | 0.029 ± 0.093 | -0.477 ± 0.139 | 0.026 ± 0.085 | -0.504 ± 0.136 | 0.056 ± 0.100 | -0.490 ± 0.112 | 0.029 ± 0.093 | -0.477 ± 0.139 | 0.026 ± 0.085 | -0.504 ± 0.136 | 0.517 ± 0.024 | 0.505 ± 0.023 | 0.512 ± 0.018 |
| Perforant path, 50% kept | 0.062 ± 0.048 | -0.205 ± 0.140 | 0.040 ± 0.031 | -0.194 ± 0.141 | 0.022 ± 0.068 | -0.225 ± 0.137 | 0.062 ± 0.048 | -0.205 ± 0.140 | 0.040 ± 0.031 | -0.194 ± 0.141 | 0.022 ± 0.068 | -0.225 ± 0.137 | 0.510 ± 0.015 | 0.507 ± 0.009 | 0.503 ± 0.015 |
| Perforant path, 25% kept | 0.028 ± 0.069 | 0.178 ± 0.104 | 0.011 ± 0.043 | 0.187 ± 0.097 | 0.017 ± 0.098 | 0.173 ± 0.095 | 0.028 ± 0.069 | 0.178 ± 0.104 | 0.011 ± 0.043 | 0.187 ± 0.097 | 0.017 ± 0.098 | 0.173 ± 0.095 | 0.502 ± 0.021 | 0.498 ± 0.015 | 0.505 ± 0.020 |
| CA1, 57% of cells removed | 0.069 ± 0.061 | -0.824 ± 0.142 | 0.041 ± 0.093 | -0.810 ± 0.159 | 0.028 ± 0.089 | -0.845 ± 0.136 | 0.069 ± 0.061 | -0.824 ± 0.142 | 0.041 ± 0.093 | -0.810 ± 0.159 | 0.028 ± 0.089 | -0.845 ± 0.136 | 0.520 ± 0.015 | 0.506 ± 0.014 | 0.514 ± 0.016 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### cand_p0.30, R3 (starting-state familiarity), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.021 ± 0.019 | 0.961 ± 0.019 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.000 | 1.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.020 ± 0.036 | 0.906 ± 0.028 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.024 ± 0.019 | 0.789 ± 0.043 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.011 ± 0.027 | 0.553 ± 0.056 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.021 ± 0.019 | 0.961 ± 0.019 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.021 ± 0.019 | 0.961 ± 0.019 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 80.4 ± 3.4 | 0.0 ± 0.0 | 19.6 ± 3.4 | 96.1 ± 1.9 | 0.0 ± 0.0 | 3.9 ± 1.9 | 78.3 ± 5.0 | 0.0 ± 0.0 | 21.7 ± 5.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 69.7 ± 4.1 | 0.0 ± 0.0 | 30.3 ± 4.1 | 90.6 ± 2.8 | 0.0 ± 0.0 | 9.4 ± 2.8 | 67.7 ± 4.5 | 0.0 ± 0.0 | 32.3 ± 4.5 |
| Perforant path, 50% kept | 59.2 ± 5.4 | 0.0 ± 0.0 | 40.8 ± 5.4 | 78.9 ± 4.3 | 0.0 ± 0.0 | 21.1 ± 4.3 | 56.9 ± 5.5 | 0.0 ± 0.0 | 43.1 ± 5.5 |
| Perforant path, 25% kept | 43.5 ± 4.6 | 0.0 ± 0.0 | 56.5 ± 4.6 | 55.3 ± 5.6 | 0.0 ± 0.0 | 44.7 ± 5.6 | 42.4 ± 4.0 | 0.0 ± 0.0 | 57.6 ± 4.0 |
| CA1, 57% of cells removed | 80.4 ± 3.4 | 0.0 ± 0.0 | 19.6 ± 3.4 | 96.1 ± 1.9 | 0.0 ± 0.0 | 3.9 ± 1.9 | 78.3 ± 5.0 | 0.0 ± 0.0 | 21.7 ± 5.0 |
| No CA1 | 80.4 ± 3.4 | 0.0 ± 0.0 | 19.6 ± 3.4 | 96.1 ± 1.9 | 0.0 ± 0.0 | 3.9 ± 1.9 | 78.3 ± 5.0 | 0.0 ± 0.0 | 21.7 ± 5.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 96.8 ± 2.1 | 96.1 ± 1.9 | 96.3 ± 1.7 | 95.8 ± 1.8 | 95.3 ± 2.3 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 92.0 ± 2.4 | 91.2 ± 2.5 | 90.1 ± 3.4 | 90.4 ± 3.3 | 89.4 ± 3.7 |
| Perforant path, 50% kept | 81.0 ± 4.0 | 79.8 ± 4.0 | 77.9 ± 4.1 | 78.5 ± 4.7 | 77.3 ± 5.4 |
| Perforant path, 25% kept | 56.6 ± 6.0 | 55.0 ± 5.4 | 54.2 ± 5.8 | 55.5 ± 6.0 | 55.4 ± 7.0 |
| CA1, 57% of cells removed | 96.8 ± 2.1 | 96.1 ± 1.9 | 96.3 ± 1.7 | 95.8 ± 1.8 | 95.3 ± 2.3 |
| No CA1 | 96.8 ± 2.1 | 96.1 ± 1.9 | 96.3 ± 1.7 | 95.8 ± 1.8 | 95.3 ± 2.3 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| CA1, 57% of cells removed | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 0.069 ± 0.061 | -0.824 ± 0.142 | 0.996 ± 0.105 | -1.288 ± 0.174 | -0.927 ± 0.114 | -1.323 ± 0.151 | 0.069 ± 0.061 | -0.824 ± 0.142 | 0.996 ± 0.105 | -1.288 ± 0.174 | -0.927 ± 0.114 | -1.323 ± 0.151 | 0.520 ± 0.015 | 0.695 ± 0.024 | 0.326 ± 0.028 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.000 ± 0.000 | -3.098 ± 0.000 | 0.449 ± 0.000 | -3.322 ± 0.000 | -0.449 ± 0.000 | -3.322 ± 0.000 | 0.000 ± 0.000 | -3.098 ± 0.000 | 0.449 ± 0.000 | -3.322 ± 0.000 | -0.449 ± 0.000 | -3.322 ± 0.000 | 0.465 ± 0.020 | 0.512 ± 0.036 | 0.449 ± 0.024 |
| Perforant path, 75% kept | 0.056 ± 0.100 | -0.490 ± 0.112 | 0.875 ± 0.121 | -0.899 ± 0.150 | -0.819 ± 0.124 | -0.927 ± 0.146 | 0.056 ± 0.100 | -0.490 ± 0.112 | 0.875 ± 0.121 | -0.899 ± 0.150 | -0.819 ± 0.124 | -0.927 ± 0.146 | 0.517 ± 0.024 | 0.681 ± 0.019 | 0.338 ± 0.026 |
| Perforant path, 50% kept | 0.062 ± 0.048 | -0.205 ± 0.140 | 0.637 ± 0.080 | -0.493 ± 0.142 | -0.576 ± 0.084 | -0.524 ± 0.141 | 0.062 ± 0.048 | -0.205 ± 0.140 | 0.637 ± 0.080 | -0.493 ± 0.142 | -0.576 ± 0.084 | -0.524 ± 0.141 | 0.510 ± 0.015 | 0.646 ± 0.023 | 0.364 ± 0.020 |
| Perforant path, 25% kept | 0.028 ± 0.069 | 0.178 ± 0.104 | 0.328 ± 0.120 | 0.028 ± 0.109 | -0.300 ± 0.125 | 0.014 ± 0.114 | 0.028 ± 0.069 | 0.178 ± 0.104 | 0.328 ± 0.120 | 0.028 ± 0.109 | -0.300 ± 0.125 | 0.014 ± 0.114 | 0.502 ± 0.021 | 0.598 ± 0.029 | 0.406 ± 0.030 |
| CA1, 57% of cells removed | 0.069 ± 0.061 | -0.824 ± 0.142 | 0.996 ± 0.105 | -1.288 ± 0.174 | -0.927 ± 0.114 | -1.323 ± 0.151 | 0.069 ± 0.061 | -0.824 ± 0.142 | 0.996 ± 0.105 | -1.288 ± 0.174 | -0.927 ± 0.114 | -1.323 ± 0.151 | 0.520 ± 0.015 | 0.695 ± 0.024 | 0.326 ± 0.028 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### cand_p0.30, R3s (self-support of the starting state), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.030 ± 0.027 | 0.812 ± 0.024 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.001 | 0.999 ± 0.001 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.026 ± 0.034 | 0.609 ± 0.036 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.017 ± 0.036 | 0.328 ± 0.051 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.005 ± 0.009 | 0.070 ± 0.016 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.030 ± 0.027 | 0.812 ± 0.024 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.030 ± 0.027 | 0.812 ± 0.024 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 82.5 ± 1.9 | 0.0 ± 0.0 | 17.5 ± 1.9 | 81.2 ± 2.4 | 0.0 ± 0.0 | 18.8 ± 2.4 | 79.5 ± 2.3 | 0.0 ± 0.0 | 20.5 ± 2.3 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 99.9 ± 0.1 | 0.0 ± 0.0 | 0.1 ± 0.1 | 99.9 ± 0.1 | 0.0 ± 0.0 | 0.1 ± 0.1 | 99.9 ± 0.1 | 0.0 ± 0.0 | 0.1 ± 0.1 |
| Perforant path, 75% kept | 63.1 ± 3.4 | 0.0 ± 0.0 | 36.9 ± 3.4 | 60.9 ± 3.6 | 0.0 ± 0.0 | 39.1 ± 3.6 | 60.5 ± 2.4 | 0.0 ± 0.0 | 39.5 ± 2.4 |
| Perforant path, 50% kept | 34.0 ± 4.7 | 0.0 ± 0.0 | 66.0 ± 4.7 | 32.8 ± 5.1 | 0.0 ± 0.0 | 67.2 ± 5.1 | 32.3 ± 4.8 | 0.0 ± 0.0 | 67.7 ± 4.8 |
| Perforant path, 25% kept | 7.7 ± 1.7 | 0.0 ± 0.0 | 92.3 ± 1.7 | 7.0 ± 1.6 | 0.0 ± 0.0 | 93.0 ± 1.6 | 7.2 ± 1.5 | 0.0 ± 0.0 | 92.8 ± 1.5 |
| CA1, 57% of cells removed | 82.5 ± 1.9 | 0.0 ± 0.0 | 17.5 ± 1.9 | 81.2 ± 2.4 | 0.0 ± 0.0 | 18.8 ± 2.4 | 79.5 ± 2.3 | 0.0 ± 0.0 | 20.5 ± 2.3 |
| No CA1 | 82.5 ± 1.9 | 0.0 ± 0.0 | 17.5 ± 1.9 | 81.2 ± 2.4 | 0.0 ± 0.0 | 18.8 ± 2.4 | 79.5 ± 2.3 | 0.0 ± 0.0 | 20.5 ± 2.3 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 74.0 ± 4.9 | 81.5 ± 4.1 | 83.0 ± 2.6 | 82.8 ± 1.5 | 83.3 ± 5.1 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 99.7 ± 0.6 | 99.9 ± 0.3 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 54.1 ± 6.2 | 59.0 ± 6.2 | 61.7 ± 3.4 | 62.5 ± 3.8 | 66.2 ± 6.2 |
| Perforant path, 50% kept | 29.5 ± 5.7 | 30.4 ± 4.9 | 32.2 ± 6.5 | 34.6 ± 9.0 | 36.8 ± 5.9 |
| Perforant path, 25% kept | 5.1 ± 2.2 | 7.3 ± 2.9 | 7.7 ± 3.0 | 7.8 ± 2.7 | 6.6 ± 2.1 |
| CA1, 57% of cells removed | 74.0 ± 4.9 | 81.5 ± 4.1 | 83.0 ± 2.6 | 82.8 ± 1.5 | 83.3 ± 5.1 |
| No CA1 | 74.0 ± 4.9 | 81.5 ± 4.1 | 83.0 ± 2.6 | 82.8 ± 1.5 | 83.3 ± 5.1 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| CA1, 57% of cells removed | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 0.109 ± 0.102 | -0.880 ± 0.059 | 0.060 ± 0.079 | -0.855 ± 0.075 | 0.049 ± 0.103 | -0.910 ± 0.063 | 0.109 ± 0.102 | -0.880 ± 0.059 | 0.060 ± 0.079 | -0.855 ± 0.075 | 0.049 ± 0.103 | -0.910 ± 0.063 | 0.539 ± 0.018 | 0.509 ± 0.015 | 0.530 ± 0.018 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.034 ± 0.252 | -2.978 ± 0.115 | 0.000 ± 0.228 | -2.961 ± 0.135 | 0.034 ± 0.252 | -2.978 ± 0.115 | 0.034 ± 0.252 | -2.978 ± 0.115 | 0.000 ± 0.228 | -2.961 ± 0.135 | 0.034 ± 0.252 | -2.978 ± 0.115 | 0.530 ± 0.013 | 0.508 ± 0.020 | 0.522 ± 0.023 |
| Perforant path, 75% kept | 0.069 ± 0.090 | -0.301 ± 0.063 | 0.010 ± 0.064 | -0.272 ± 0.072 | 0.059 ± 0.084 | -0.306 ± 0.082 | 0.069 ± 0.090 | -0.301 ± 0.063 | 0.010 ± 0.064 | -0.272 ± 0.072 | 0.059 ± 0.084 | -0.306 ± 0.082 | 0.525 ± 0.021 | 0.503 ± 0.015 | 0.522 ± 0.021 |
| Perforant path, 50% kept | 0.048 ± 0.103 | 0.437 ± 0.121 | 0.011 ± 0.075 | 0.455 ± 0.134 | 0.037 ± 0.085 | 0.431 ± 0.127 | 0.048 ± 0.103 | 0.437 ± 0.121 | 0.011 ± 0.075 | 0.455 ± 0.134 | 0.037 ± 0.085 | 0.431 ± 0.127 | 0.513 ± 0.022 | 0.503 ± 0.014 | 0.510 ± 0.020 |
| Perforant path, 25% kept | 0.036 ± 0.053 | 1.446 ± 0.111 | -0.014 ± 0.104 | 1.471 ± 0.101 | 0.050 ± 0.075 | 1.453 ± 0.111 | 0.036 ± 0.053 | 1.446 ± 0.111 | -0.014 ± 0.104 | 1.471 ± 0.101 | 0.050 ± 0.075 | 1.453 ± 0.111 | 0.505 ± 0.023 | 0.495 ± 0.021 | 0.509 ± 0.019 |
| CA1, 57% of cells removed | 0.109 ± 0.102 | -0.880 ± 0.059 | 0.060 ± 0.079 | -0.855 ± 0.075 | 0.049 ± 0.103 | -0.910 ± 0.063 | 0.109 ± 0.102 | -0.880 ± 0.059 | 0.060 ± 0.079 | -0.855 ± 0.075 | 0.049 ± 0.103 | -0.910 ± 0.063 | 0.539 ± 0.018 | 0.509 ± 0.015 | 0.530 ± 0.018 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### cand_p0.30, R3s (self-support of the starting state), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.030 ± 0.027 | 0.991 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.001 | 1.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.026 ± 0.034 | 0.949 ± 0.011 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.017 ± 0.036 | 0.765 ± 0.035 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.005 ± 0.009 | 0.252 ± 0.043 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.030 ± 0.027 | 0.991 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.030 ± 0.027 | 0.991 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 82.5 ± 1.9 | 0.0 ± 0.0 | 17.5 ± 1.9 | 99.1 ± 0.4 | 0.0 ± 0.0 | 0.9 ± 0.4 | 79.5 ± 2.3 | 0.0 ± 0.0 | 20.5 ± 2.3 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| No DG | 99.9 ± 0.1 | 0.0 ± 0.0 | 0.1 ± 0.1 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 99.9 ± 0.1 | 0.0 ± 0.0 | 0.1 ± 0.1 |
| Perforant path, 75% kept | 63.1 ± 3.4 | 0.0 ± 0.0 | 36.9 ± 3.4 | 94.9 ± 1.1 | 0.0 ± 0.0 | 5.1 ± 1.1 | 60.5 ± 2.4 | 0.0 ± 0.0 | 39.5 ± 2.4 |
| Perforant path, 50% kept | 34.0 ± 4.7 | 0.0 ± 0.0 | 66.0 ± 4.7 | 76.5 ± 3.5 | 0.0 ± 0.0 | 23.5 ± 3.5 | 32.3 ± 4.8 | 0.0 ± 0.0 | 67.7 ± 4.8 |
| Perforant path, 25% kept | 7.7 ± 1.7 | 0.0 ± 0.0 | 92.3 ± 1.7 | 25.2 ± 4.3 | 0.0 ± 0.0 | 74.8 ± 4.3 | 7.2 ± 1.5 | 0.0 ± 0.0 | 92.8 ± 1.5 |
| CA1, 57% of cells removed | 82.5 ± 1.9 | 0.0 ± 0.0 | 17.5 ± 1.9 | 99.1 ± 0.4 | 0.0 ± 0.0 | 0.9 ± 0.4 | 79.5 ± 2.3 | 0.0 ± 0.0 | 20.5 ± 2.3 |
| No CA1 | 82.5 ± 1.9 | 0.0 ± 0.0 | 17.5 ± 1.9 | 99.1 ± 0.4 | 0.0 ± 0.0 | 0.9 ± 0.4 | 79.5 ± 2.3 | 0.0 ± 0.0 | 20.5 ± 2.3 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 99.4 ± 0.4 | 99.2 ± 0.4 | 98.8 ± 0.5 | 99.0 ± 0.6 | 98.9 ± 0.7 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| Perforant path, 75% kept | 95.8 ± 0.9 | 95.1 ± 1.3 | 95.1 ± 0.9 | 94.3 ± 1.6 | 94.3 ± 1.5 |
| Perforant path, 50% kept | 79.7 ± 4.1 | 77.9 ± 3.4 | 74.3 ± 3.6 | 75.8 ± 3.7 | 74.7 ± 4.0 |
| Perforant path, 25% kept | 26.9 ± 4.4 | 25.5 ± 4.6 | 24.3 ± 4.0 | 25.4 ± 5.2 | 23.9 ± 5.3 |
| CA1, 57% of cells removed | 99.4 ± 0.4 | 99.2 ± 0.4 | 98.8 ± 0.5 | 99.0 ± 0.6 | 98.9 ± 0.7 |
| No CA1 | 99.4 ± 0.4 | 99.2 ± 0.4 | 98.8 ± 0.5 | 99.0 ± 0.6 | 98.9 ± 0.7 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| CA1, 57% of cells removed | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 0.109 ± 0.102 | -0.880 ± 0.059 | 1.548 ± 0.152 | -1.599 ± 0.120 | -1.439 ± 0.167 | -1.654 ± 0.113 | 0.109 ± 0.102 | -0.880 ± 0.059 | 1.548 ± 0.152 | -1.599 ± 0.120 | -1.439 ± 0.167 | -1.654 ± 0.113 | 0.539 ± 0.018 | 0.872 ± 0.015 | 0.160 ± 0.014 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.000 ± 0.000 | 3.098 ± 0.000 | -0.449 ± 0.000 | 3.322 ± 0.000 | 0.449 ± 0.000 | 3.322 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.034 ± 0.252 | -2.978 ± 0.115 | 0.585 ± 0.176 | -3.254 ± 0.088 | -0.551 ± 0.165 | -3.271 ± 0.083 | 0.034 ± 0.252 | -2.978 ± 0.115 | 0.585 ± 0.176 | -3.254 ± 0.088 | -0.551 ± 0.165 | -3.271 ± 0.083 | 0.530 ± 0.013 | 0.869 ± 0.017 | 0.153 ± 0.018 |
| Perforant path, 75% kept | 0.069 ± 0.090 | -0.301 ± 0.063 | 1.377 ± 0.081 | -0.956 ± 0.079 | -1.309 ± 0.116 | -0.990 ± 0.083 | 0.069 ± 0.090 | -0.301 ± 0.063 | 1.377 ± 0.081 | -0.956 ± 0.079 | -1.309 ± 0.116 | -0.990 ± 0.083 | 0.525 ± 0.021 | 0.845 ± 0.014 | 0.182 ± 0.016 |
| Perforant path, 50% kept | 0.048 ± 0.103 | 0.437 ± 0.121 | 1.188 ± 0.101 | -0.133 ± 0.118 | -1.140 ± 0.066 | -0.157 ± 0.118 | 0.048 ± 0.103 | 0.437 ± 0.121 | 1.188 ± 0.101 | -0.133 ± 0.118 | -1.140 ± 0.066 | -0.157 ± 0.118 | 0.513 ± 0.022 | 0.796 ± 0.014 | 0.217 ± 0.015 |
| Perforant path, 25% kept | 0.036 ± 0.053 | 1.446 ± 0.111 | 0.791 ± 0.131 | 1.068 ± 0.104 | -0.755 ± 0.090 | 1.050 ± 0.117 | 0.036 ± 0.053 | 1.446 ± 0.111 | 0.791 ± 0.131 | 1.068 ± 0.104 | -0.755 ± 0.090 | 1.050 ± 0.117 | 0.505 ± 0.023 | 0.713 ± 0.021 | 0.293 ± 0.016 |
| CA1, 57% of cells removed | 0.109 ± 0.102 | -0.880 ± 0.059 | 1.548 ± 0.152 | -1.599 ± 0.120 | -1.439 ± 0.167 | -1.654 ± 0.113 | 0.109 ± 0.102 | -0.880 ± 0.059 | 1.548 ± 0.152 | -1.599 ± 0.120 | -1.439 ± 0.167 | -1.654 ± 0.113 | 0.539 ± 0.018 | 0.872 ± 0.015 | 0.160 ± 0.014 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### cand_p0.30, each arm with its own thresholds, R1 (CA1 comparator), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.336 ± 0.026 | 0.753 ± 0.025 | 0.014 ± 0.003 | 0.551 ± 0.027 | 0.498 ± 0.025 | 0.335 ± 0.029 | 0.211 ± 0.033 | 0.087 ± 0.030 |
| No CA3 recurrent connections | 0.326 ± 0.027 | 0.751 ± 0.027 | 0.015 ± 0.003 | 0.541 ± 0.027 | 0.482 ± 0.032 | 0.323 ± 0.031 | 0.202 ± 0.030 | 0.079 ± 0.029 |
| No CA3 (EC to CA1 only) | 0.536 ± 0.018 | 0.738 ± 0.017 | 0.026 ± 0.003 | 0.615 ± 0.019 | 0.721 ± 0.019 | 0.643 ± 0.020 | 0.476 ± 0.030 | 0.223 ± 0.021 |
| No DG | 0.000 ± 0.000 | 0.176 ± 0.034 | 0.794 ± 0.016 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.336 ± 0.028 | 0.756 ± 0.022 | 0.015 ± 0.002 | 0.542 ± 0.026 | 0.503 ± 0.026 | 0.338 ± 0.033 | 0.214 ± 0.035 | 0.085 ± 0.030 |
| Perforant path, 50% kept | 0.337 ± 0.027 | 0.755 ± 0.022 | 0.016 ± 0.003 | 0.540 ± 0.026 | 0.505 ± 0.025 | 0.343 ± 0.030 | 0.213 ± 0.036 | 0.083 ± 0.030 |
| Perforant path, 25% kept | 0.341 ± 0.028 | 0.752 ± 0.025 | 0.017 ± 0.002 | 0.534 ± 0.029 | 0.509 ± 0.031 | 0.354 ± 0.030 | 0.219 ± 0.034 | 0.091 ± 0.029 |
| CA1, 57% of cells removed | 0.308 ± 0.025 | 0.789 ± 0.019 | 0.026 ± 0.004 | 0.480 ± 0.020 | 0.467 ± 0.025 | 0.315 ± 0.034 | 0.197 ± 0.028 | 0.082 ± 0.028 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### cand_p0.30, each arm with its own thresholds, R2 (final-state support), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.061 ± 0.019 | 0.807 ± 0.012 | 0.039 ± 0.005 | 0.286 ± 0.026 | 0.179 ± 0.030 | 0.005 ± 0.021 | -0.066 ± 0.024 | -0.099 ± 0.027 |
| No DG | 0.000 ± 0.000 | 0.009 ± 0.015 | 0.979 ± 0.005 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.050 ± 0.023 | 0.804 ± 0.015 | 0.037 ± 0.005 | 0.285 ± 0.031 | 0.165 ± 0.032 | -0.014 ± 0.023 | -0.075 ± 0.022 | -0.110 ± 0.031 |
| Perforant path, 50% kept | 0.030 ± 0.022 | 0.816 ± 0.014 | 0.034 ± 0.004 | 0.278 ± 0.027 | 0.130 ± 0.034 | -0.036 ± 0.026 | -0.097 ± 0.019 | -0.124 ± 0.025 |
| Perforant path, 25% kept | 0.018 ± 0.019 | 0.823 ± 0.013 | 0.034 ± 0.003 | 0.268 ± 0.028 | 0.111 ± 0.027 | -0.052 ± 0.021 | -0.107 ± 0.019 | -0.132 ± 0.018 |
| CA1, 57% of cells removed | 0.061 ± 0.019 | 0.807 ± 0.012 | 0.039 ± 0.005 | 0.286 ± 0.026 | 0.179 ± 0.030 | 0.005 ± 0.021 | -0.066 ± 0.024 | -0.099 ± 0.027 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### cand_p0.30, each arm with its own thresholds, R3 (starting-state familiarity), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.000 ± 0.000 | 0.021 ± 0.019 | 0.961 ± 0.019 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | -0.026 ± 0.015 | 0.963 ± 0.012 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.014 ± 0.034 | 0.952 ± 0.013 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.012 ± 0.027 | 0.929 ± 0.019 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | -0.003 ± 0.037 | 0.924 ± 0.011 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.021 ± 0.019 | 0.961 ± 0.019 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### cand_p0.30, each arm with its own thresholds, R3s (self-support of the starting state), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.000 ± 0.000 | 0.030 ± 0.027 | 0.991 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.019 ± 0.013 | 0.991 ± 0.002 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.004 ± 0.030 | 0.986 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | -0.003 ± 0.020 | 0.980 ± 0.005 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.003 ± 0.025 | 0.948 ± 0.010 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.030 ± 0.027 | 0.991 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### cand_p0.30, older adults' criteria, R1 (CA1 comparator), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 76.6 ± 2.4 | 23.4 ± 2.4 | 0.0 ± 0.1 | 1.5 ± 0.3 | 67.1 ± 1.8 | 31.4 ± 1.7 | 0.0 ± 0.0 | 35.5 ± 2.1 | 64.5 ± 2.1 |
| Perforant path, 75% kept | 76.7 ± 2.2 | 23.3 ± 2.3 | 0.0 ± 0.1 | 1.6 ± 0.2 | 67.4 ± 1.7 | 31.0 ± 1.7 | 0.0 ± 0.0 | 35.4 ± 2.1 | 64.6 ± 2.1 |
| Perforant path, 50% kept | 76.8 ± 2.4 | 23.2 ± 2.4 | 0.0 ± 0.0 | 1.7 ± 0.3 | 67.4 ± 1.6 | 30.9 ± 1.5 | 0.0 ± 0.0 | 35.3 ± 1.9 | 64.7 ± 1.9 |
| Perforant path, 25% kept | 76.7 ± 2.3 | 23.3 ± 2.4 | 0.0 ± 0.1 | 1.8 ± 0.2 | 67.9 ± 1.6 | 30.3 ± 1.5 | 0.0 ± 0.0 | 35.7 ± 2.3 | 64.3 ± 2.3 |

### cand_p0.30, older adults' criteria, R2 (final-state support), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 82.6 ± 1.2 | 16.2 ± 1.3 | 1.2 ± 0.6 | 4.2 ± 0.6 | 31.7 ± 2.0 | 64.1 ± 2.4 | 0.6 ± 0.3 | 26.2 ± 2.8 | 73.3 ± 2.8 |
| Perforant path, 75% kept | 82.1 ± 1.4 | 16.8 ± 1.3 | 1.1 ± 0.5 | 3.9 ± 0.5 | 29.5 ± 1.7 | 66.6 ± 2.1 | 0.5 ± 0.2 | 25.1 ± 3.2 | 74.4 ± 3.2 |
| Perforant path, 50% kept | 83.1 ± 1.2 | 15.9 ± 1.3 | 1.0 ± 0.4 | 3.8 ± 0.4 | 27.8 ± 1.9 | 68.4 ± 2.2 | 0.5 ± 0.3 | 26.2 ± 3.2 | 73.3 ± 3.2 |
| Perforant path, 25% kept | 83.6 ± 1.5 | 15.5 ± 1.4 | 0.8 ± 0.4 | 3.6 ± 0.4 | 25.6 ± 1.8 | 70.8 ± 2.0 | 0.5 ± 0.2 | 26.3 ± 2.9 | 73.2 ± 2.9 |

### cand_p0.30, older adults' criteria, R3 (starting-state familiarity), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 81.4 ± 3.4 | 0.0 ± 0.0 | 18.6 ± 3.4 | 96.6 ± 1.6 | 0.0 ± 0.0 | 3.4 ± 1.6 | 79.5 ± 4.9 | 0.0 ± 0.0 | 20.5 ± 4.9 |
| Perforant path, 75% kept | 79.1 ± 3.9 | 0.0 ± 0.0 | 20.9 ± 3.9 | 95.5 ± 1.3 | 0.0 ± 0.0 | 4.5 ± 1.3 | 77.8 ± 3.9 | 0.0 ± 0.0 | 22.2 ± 3.9 |
| Perforant path, 50% kept | 79.4 ± 3.3 | 0.0 ± 0.0 | 20.6 ± 3.3 | 93.8 ± 1.6 | 0.0 ± 0.0 | 6.2 ± 1.6 | 78.2 ± 4.0 | 0.0 ± 0.0 | 21.8 ± 4.0 |
| Perforant path, 25% kept | 79.5 ± 3.5 | 0.0 ± 0.0 | 20.5 ± 3.5 | 93.1 ± 1.0 | 0.0 ± 0.0 | 6.9 ± 1.0 | 79.9 ± 3.4 | 0.0 ± 0.0 | 20.1 ± 3.4 |

### cand_p0.30, older adults' criteria, R3s (self-support of the starting state), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 83.3 ± 1.9 | 0.0 ± 0.0 | 16.7 ± 1.9 | 99.1 ± 0.4 | 0.0 ± 0.0 | 0.9 ± 0.4 | 80.4 ± 2.2 | 0.0 ± 0.0 | 19.6 ± 2.2 |
| Perforant path, 75% kept | 82.6 ± 2.6 | 0.0 ± 0.0 | 17.4 ± 2.6 | 98.7 ± 0.4 | 0.0 ± 0.0 | 1.3 ± 0.4 | 82.4 ± 1.7 | 0.0 ± 0.0 | 17.6 ± 1.7 |
| Perforant path, 50% kept | 83.1 ± 2.2 | 0.0 ± 0.0 | 16.9 ± 2.2 | 98.1 ± 0.5 | 0.0 ± 0.0 | 1.9 ± 0.5 | 83.2 ± 2.8 | 0.0 ± 0.0 | 16.8 ± 2.8 |
| Perforant path, 25% kept | 80.6 ± 3.7 | 0.0 ± 0.0 | 19.4 ± 3.7 | 95.2 ± 1.0 | 0.0 ± 0.0 | 4.8 ± 1.0 | 80.3 ± 3.1 | 0.0 ± 0.0 | 19.7 ± 3.1 |

## no-CA3-learning control (twenty-fifth amendment)

### cand_ctl, R1 (CA1 comparator), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.037 ± 0.035 | 0.753 ± 0.029 | 0.000 ± 0.000 | 0.214 ± 0.063 | 0.102 ± 0.053 | 0.031 ± 0.054 | -0.035 ± 0.046 | -0.113 ± 0.041 |
| No CA3 recurrent connections | 0.033 ± 0.034 | 0.763 ± 0.024 | 0.000 ± 0.000 | 0.208 ± 0.060 | 0.101 ± 0.054 | 0.027 ± 0.051 | -0.039 ± 0.045 | -0.114 ± 0.036 |
| No CA3 (EC to CA1 only) | 0.083 ± 0.020 | 0.947 ± 0.010 | 0.000 ± 0.001 | 0.329 ± 0.029 | 0.218 ± 0.033 | 0.099 ± 0.041 | -0.032 ± 0.043 | -0.175 ± 0.056 |
| No DG | 0.007 ± 0.016 | 0.001 ± 0.002 | 0.000 ± 0.000 | 0.036 ± 0.024 | 0.029 ± 0.023 | 0.001 ± 0.023 | 0.001 ± 0.026 | -0.032 ± 0.022 |
| Perforant path, 75% kept | 0.035 ± 0.030 | 0.756 ± 0.023 | 0.000 ± 0.000 | 0.215 ± 0.058 | 0.105 ± 0.051 | 0.030 ± 0.050 | -0.041 ± 0.037 | -0.114 ± 0.038 |
| Perforant path, 50% kept | 0.035 ± 0.037 | 0.761 ± 0.021 | 0.000 ± 0.000 | 0.215 ± 0.063 | 0.101 ± 0.057 | 0.028 ± 0.055 | -0.042 ± 0.042 | -0.113 ± 0.042 |
| Perforant path, 25% kept | 0.033 ± 0.036 | 0.760 ± 0.023 | 0.000 ± 0.000 | 0.208 ± 0.064 | 0.105 ± 0.051 | 0.022 ± 0.053 | -0.042 ± 0.038 | -0.114 ± 0.045 |
| CA1, 57% of cells removed | 0.035 ± 0.034 | 0.525 ± 0.022 | 0.000 ± 0.000 | 0.205 ± 0.066 | 0.096 ± 0.059 | 0.029 ± 0.053 | -0.029 ± 0.044 | -0.113 ± 0.038 |
| No CA1 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 75.3 ± 2.9 | 24.6 ± 2.9 | 0.0 ± 0.1 | 0.0 ± 0.0 | 28.7 ± 2.1 | 71.3 ± 2.1 | 0.0 ± 0.0 | 25.1 ± 2.0 | 74.9 ± 2.0 |
| No CA3 recurrent connections | 76.3 ± 2.4 | 23.6 ± 2.4 | 0.1 ± 0.1 | 0.0 ± 0.0 | 27.8 ± 1.8 | 72.2 ± 1.8 | 0.0 ± 0.0 | 24.5 ± 2.1 | 75.5 ± 2.1 |
| No CA3 (EC to CA1 only) | 94.7 ± 1.0 | 5.3 ± 1.0 | 0.0 ± 0.0 | 0.0 ± 0.1 | 71.4 ± 1.9 | 28.6 ± 1.9 | 0.0 ± 0.0 | 63.1 ± 2.1 | 36.9 ± 2.1 |
| No DG | 0.1 ± 0.2 | 20.8 ± 3.3 | 79.0 ± 3.3 | 0.0 ± 0.0 | 7.4 ± 1.4 | 92.6 ± 1.4 | 0.0 ± 0.0 | 6.7 ± 1.1 | 93.3 ± 1.1 |
| Perforant path, 75% kept | 75.6 ± 2.3 | 24.4 ± 2.3 | 0.0 ± 0.1 | 0.0 ± 0.0 | 28.6 ± 1.6 | 71.4 ± 1.6 | 0.0 ± 0.0 | 25.1 ± 2.0 | 74.9 ± 2.0 |
| Perforant path, 50% kept | 76.1 ± 2.1 | 23.9 ± 2.1 | 0.0 ± 0.1 | 0.0 ± 0.0 | 28.6 ± 2.0 | 71.4 ± 2.0 | 0.0 ± 0.0 | 25.1 ± 2.3 | 74.9 ± 2.3 |
| Perforant path, 25% kept | 76.0 ± 2.3 | 23.9 ± 2.3 | 0.0 ± 0.1 | 0.0 ± 0.0 | 28.4 ± 1.9 | 71.6 ± 1.9 | 0.0 ± 0.0 | 25.1 ± 2.3 | 74.9 ± 2.3 |
| CA1, 57% of cells removed | 52.5 ± 2.2 | 47.4 ± 2.2 | 0.1 ± 0.1 | 0.0 ± 0.0 | 27.1 ± 1.9 | 72.9 ± 1.9 | 0.0 ± 0.0 | 23.6 ± 2.1 | 76.4 ± 2.1 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 0.1 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| CA1, 57% of cells removed | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 46.5 ± 6.2 | 35.3 ± 4.5 | 28.2 ± 4.1 | 21.6 ± 4.0 | 13.7 ± 2.8 |
| No CA3 recurrent connections | 45.3 ± 6.1 | 34.6 ± 3.8 | 27.2 ± 3.5 | 20.5 ± 4.0 | 13.1 ± 2.5 |
| No CA3 (EC to CA1 only) | 96.0 ± 2.4 | 84.9 ± 3.1 | 72.9 ± 4.4 | 59.9 ± 4.5 | 45.6 ± 5.4 |
| No DG | 10.3 ± 2.6 | 9.7 ± 2.0 | 6.9 ± 2.3 | 6.8 ± 2.5 | 3.5 ± 1.8 |
| Perforant path, 75% kept | 46.6 ± 5.9 | 35.6 ± 3.9 | 28.0 ± 3.7 | 20.9 ± 3.5 | 13.6 ± 2.9 |
| Perforant path, 50% kept | 46.6 ± 5.9 | 35.2 ± 4.5 | 27.9 ± 3.9 | 20.9 ± 3.7 | 13.8 ± 2.8 |
| Perforant path, 25% kept | 46.0 ± 6.1 | 35.6 ± 3.9 | 27.3 ± 3.6 | 20.9 ± 3.0 | 13.7 ± 3.2 |
| CA1, 57% of cells removed | 44.1 ± 6.6 | 33.2 ± 4.4 | 26.5 ± 3.9 | 20.7 ± 4.3 | 12.3 ± 2.9 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.783 ± 0.093 | 1.206 ± 0.046 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.783 ± 0.093 | 1.206 ± 0.046 | 3.702 ± 0.107 | -1.179 ± 0.097 | 0.111 ± 0.105 | 0.617 ± 0.031 | 3.590 ± 0.187 | -1.234 ± 0.059 | 1.000 ± 0.000 | 0.527 ± 0.022 | 1.000 ± 0.000 |
| No CA3 recurrent connections | 3.814 ± 0.078 | 1.191 ± 0.039 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.814 ± 0.078 | 1.191 ± 0.039 | 3.618 ± 0.181 | -1.118 ± 0.101 | 0.103 ± 0.106 | 0.639 ± 0.030 | 3.515 ± 0.224 | -1.170 ± 0.072 | 0.999 ± 0.000 | 0.527 ± 0.022 | 0.999 ± 0.000 |
| No CA3 (EC to CA1 only) | 4.713 ± 0.089 | 0.741 ± 0.045 | 0.034 ± 0.108 | 3.081 ± 0.054 | 4.679 ± 0.158 | 0.724 ± 0.060 | 2.764 ± 0.056 | -1.716 ± 0.028 | 0.230 ± 0.056 | -0.449 ± 0.049 | 2.534 ± 0.057 | -1.831 ± 0.029 | 1.000 ± 0.000 | 0.570 ± 0.017 | 1.000 ± 0.000 |
| No DG | 0.205 ± 0.225 | 2.995 ± 0.113 | 0.000 ± 0.000 | 3.098 ± 0.000 | 0.205 ± 0.225 | 2.995 ± 0.113 | 0.685 ± 0.115 | 1.153 ± 0.083 | 0.047 ± 0.120 | 1.472 ± 0.073 | 0.639 ± 0.142 | 1.129 ± 0.083 | 0.539 ± 0.025 | 0.504 ± 0.019 | 0.537 ± 0.017 |
| Perforant path, 75% kept | 3.790 ± 0.073 | 1.203 ± 0.036 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.790 ± 0.073 | 1.203 ± 0.036 | 3.735 ± 0.098 | -1.196 ± 0.073 | 0.108 ± 0.091 | 0.618 ± 0.031 | 3.628 ± 0.135 | -1.250 ± 0.050 | 1.000 ± 0.000 | 0.527 ± 0.023 | 1.000 ± 0.000 |
| Perforant path, 50% kept | 3.807 ± 0.068 | 1.194 ± 0.034 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.807 ± 0.068 | 1.194 ± 0.034 | 3.701 ± 0.169 | -1.179 ± 0.076 | 0.105 ± 0.112 | 0.619 ± 0.034 | 3.596 ± 0.174 | -1.232 ± 0.068 | 1.000 ± 0.000 | 0.527 ± 0.023 | 1.000 ± 0.000 |
| Perforant path, 25% kept | 3.805 ± 0.073 | 1.195 ± 0.037 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.805 ± 0.073 | 1.195 ± 0.037 | 3.735 ± 0.097 | -1.196 ± 0.078 | 0.100 ± 0.111 | 0.621 ± 0.032 | 3.634 ± 0.142 | -1.247 ± 0.048 | 1.000 ± 0.000 | 0.527 ± 0.023 | 1.000 ± 0.000 |
| CA1, 57% of cells removed | 3.161 ± 0.054 | 1.518 ± 0.027 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.161 ± 0.054 | 1.518 ± 0.027 | 3.714 ± 0.182 | -1.138 ± 0.088 | 0.108 ± 0.108 | 0.664 ± 0.034 | 3.606 ± 0.176 | -1.193 ± 0.087 | 1.000 ± 0.000 | 0.524 ± 0.022 | 0.999 ± 0.000 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### cand_ctl, R1 (CA1 comparator), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.339 ± 0.025 | 0.753 ± 0.029 | 0.018 ± 0.002 | 0.535 ± 0.024 | 0.513 ± 0.027 | 0.346 ± 0.026 | 0.216 ± 0.030 | 0.085 ± 0.032 |
| No CA3 recurrent connections | 0.320 ± 0.032 | 0.763 ± 0.024 | 0.020 ± 0.002 | 0.515 ± 0.031 | 0.483 ± 0.034 | 0.322 ± 0.036 | 0.201 ± 0.034 | 0.079 ± 0.033 |
| No CA3 (EC to CA1 only) | 0.226 ± 0.024 | 0.947 ± 0.010 | 0.093 ± 0.004 | -0.068 ± 0.031 | 0.312 ± 0.016 | 0.343 ± 0.022 | 0.327 ± 0.026 | 0.216 ± 0.032 |
| No DG | 0.104 ± 0.024 | 0.001 ± 0.002 | 0.000 ± 0.000 | 0.162 ± 0.028 | 0.124 ± 0.034 | 0.103 ± 0.036 | 0.087 ± 0.023 | 0.048 ± 0.010 |
| Perforant path, 75% kept | 0.337 ± 0.030 | 0.756 ± 0.023 | 0.019 ± 0.003 | 0.530 ± 0.026 | 0.512 ± 0.029 | 0.345 ± 0.037 | 0.216 ± 0.035 | 0.083 ± 0.034 |
| Perforant path, 50% kept | 0.340 ± 0.032 | 0.761 ± 0.021 | 0.019 ± 0.003 | 0.528 ± 0.032 | 0.513 ± 0.031 | 0.348 ± 0.038 | 0.221 ± 0.034 | 0.088 ± 0.036 |
| Perforant path, 25% kept | 0.338 ± 0.027 | 0.760 ± 0.023 | 0.019 ± 0.003 | 0.526 ± 0.027 | 0.512 ± 0.030 | 0.350 ± 0.030 | 0.218 ± 0.030 | 0.087 ± 0.032 |
| CA1, 57% of cells removed | 0.330 ± 0.030 | 0.525 ± 0.022 | 0.011 ± 0.001 | 0.563 ± 0.024 | 0.490 ± 0.034 | 0.316 ± 0.036 | 0.203 ± 0.035 | 0.076 ± 0.030 |
| No CA1 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 75.3 ± 2.9 | 24.6 ± 2.9 | 0.0 ± 0.1 | 1.8 ± 0.2 | 59.0 ± 1.9 | 39.3 ± 1.8 | 0.0 ± 0.0 | 25.1 ± 2.0 | 74.9 ± 2.0 |
| No CA3 recurrent connections | 76.3 ± 2.4 | 23.6 ± 2.4 | 0.1 ± 0.1 | 2.0 ± 0.2 | 56.5 ± 1.8 | 41.5 ± 1.8 | 0.0 ± 0.0 | 24.5 ± 2.1 | 75.5 ± 2.1 |
| No CA3 (EC to CA1 only) | 94.7 ± 1.0 | 5.3 ± 1.0 | 0.0 ± 0.0 | 9.3 ± 0.4 | 85.7 ± 0.8 | 5.1 ± 0.6 | 0.0 ± 0.0 | 63.1 ± 2.1 | 36.9 ± 2.1 |
| No DG | 0.1 ± 0.2 | 20.8 ± 3.3 | 79.0 ± 3.3 | 0.0 ± 0.0 | 17.2 ± 2.1 | 82.8 ± 2.1 | 0.0 ± 0.0 | 6.7 ± 1.1 | 93.3 ± 1.1 |
| Perforant path, 75% kept | 75.6 ± 2.3 | 24.4 ± 2.3 | 0.0 ± 0.1 | 1.9 ± 0.3 | 58.8 ± 1.8 | 39.3 ± 1.8 | 0.0 ± 0.0 | 25.1 ± 2.0 | 74.9 ± 2.0 |
| Perforant path, 50% kept | 76.1 ± 2.1 | 23.9 ± 2.1 | 0.0 ± 0.1 | 1.9 ± 0.3 | 59.1 ± 1.8 | 39.1 ± 1.6 | 0.0 ± 0.0 | 25.1 ± 2.3 | 74.9 ± 2.3 |
| Perforant path, 25% kept | 76.0 ± 2.3 | 23.9 ± 2.3 | 0.0 ± 0.1 | 1.9 ± 0.3 | 59.0 ± 1.6 | 39.1 ± 1.6 | 0.0 ± 0.0 | 25.1 ± 2.3 | 74.9 ± 2.3 |
| CA1, 57% of cells removed | 52.5 ± 2.2 | 47.4 ± 2.2 | 0.1 ± 0.1 | 1.1 ± 0.1 | 56.6 ± 1.7 | 42.3 ± 1.7 | 0.0 ± 0.0 | 23.6 ± 2.1 | 76.4 ± 2.1 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 8.9 ± 1.2 | 0.1 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 recurrent connections | 10.1 ± 1.1 | 0.1 ± 0.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA3 (EC to CA1 only) | 42.2 ± 1.8 | 4.1 ± 0.9 | 0.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No DG | 0.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 75% kept | 9.4 ± 1.4 | 0.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 50% kept | 9.4 ± 1.3 | 0.0 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Perforant path, 25% kept | 9.5 ± 1.4 | 0.1 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| CA1, 57% of cells removed | 5.5 ± 0.7 | 0.1 ± 0.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 78.6 ± 1.7 | 76.3 ± 2.2 | 59.6 ± 2.2 | 46.7 ± 2.2 | 33.6 ± 2.7 |
| No CA3 recurrent connections | 75.9 ± 1.6 | 72.8 ± 2.3 | 56.7 ± 2.4 | 44.5 ± 2.0 | 32.4 ± 2.2 |
| No CA3 (EC to CA1 only) | 56.3 ± 2.1 | 94.3 ± 1.0 | 97.4 ± 0.6 | 95.7 ± 0.8 | 84.7 ± 1.8 |
| No DG | 22.9 ± 2.4 | 19.1 ± 3.1 | 17.0 ± 3.0 | 15.4 ± 2.1 | 11.5 ± 1.2 |
| Perforant path, 75% kept | 78.1 ± 1.5 | 76.3 ± 2.1 | 59.5 ± 2.6 | 46.7 ± 2.5 | 33.4 ± 2.3 |
| Perforant path, 50% kept | 77.9 ± 1.8 | 76.4 ± 2.0 | 59.9 ± 2.4 | 47.1 ± 2.2 | 33.9 ± 2.5 |
| Perforant path, 25% kept | 77.7 ± 1.7 | 76.3 ± 2.2 | 60.2 ± 2.2 | 46.9 ± 1.6 | 33.8 ± 2.5 |
| CA1, 57% of cells removed | 80.0 ± 1.2 | 72.6 ± 2.1 | 55.2 ± 2.5 | 43.9 ± 2.2 | 31.2 ± 2.2 |
| No CA1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 3.783 ± 0.093 | 1.206 ± 0.046 | 0.999 ± 0.054 | 2.598 ± 0.027 | 2.784 ± 0.098 | 0.707 ± 0.058 | 3.702 ± 0.107 | -1.179 ± 0.097 | 0.945 ± 0.071 | 0.200 ± 0.042 | 2.757 ± 0.132 | -1.651 ± 0.084 | 1.000 ± 0.000 | 0.747 ± 0.015 | 0.985 ± 0.001 |
| No CA3 recurrent connections | 3.814 ± 0.078 | 1.191 ± 0.039 | 1.053 ± 0.050 | 2.571 ± 0.025 | 2.761 ± 0.069 | 0.665 ± 0.056 | 3.618 ± 0.181 | -1.118 ± 0.101 | 0.906 ± 0.091 | 0.238 ± 0.034 | 2.712 ± 0.182 | -1.571 ± 0.094 | 0.999 ± 0.000 | 0.739 ± 0.015 | 0.983 ± 0.002 |
| No CA3 (EC to CA1 only) | 4.713 ± 0.089 | 0.741 ± 0.045 | 1.773 ± 0.025 | 2.211 ± 0.012 | 2.940 ± 0.082 | -0.145 ± 0.051 | 2.764 ± 0.056 | -1.716 ± 0.028 | 1.305 ± 0.097 | -0.987 ± 0.035 | 1.459 ± 0.063 | -2.369 ± 0.032 | 1.000 ± 0.000 | 0.865 ± 0.009 | 0.977 ± 0.003 |
| No DG | 0.205 ± 0.225 | 2.995 ± 0.113 | -0.388 ± 0.127 | 3.292 ± 0.063 | 0.594 ± 0.307 | 3.190 ± 0.099 | 0.685 ± 0.115 | 1.153 ± 0.083 | 0.546 ± 0.125 | 1.223 ± 0.056 | 0.140 ± 0.083 | 0.880 ± 0.091 | 0.539 ± 0.025 | 0.687 ± 0.026 | 0.386 ± 0.025 |
| Perforant path, 75% kept | 3.790 ± 0.073 | 1.203 ± 0.036 | 1.020 ± 0.057 | 2.588 ± 0.028 | 2.770 ± 0.088 | 0.693 ± 0.048 | 3.735 ± 0.098 | -1.196 ± 0.073 | 0.943 ± 0.085 | 0.200 ± 0.034 | 2.792 ± 0.126 | -1.668 ± 0.054 | 1.000 ± 0.000 | 0.747 ± 0.015 | 0.985 ± 0.002 |
| Perforant path, 50% kept | 3.807 ± 0.068 | 1.194 ± 0.034 | 1.018 ± 0.058 | 2.589 ± 0.029 | 2.788 ± 0.090 | 0.685 ± 0.044 | 3.701 ± 0.169 | -1.179 ± 0.076 | 0.949 ± 0.089 | 0.197 ± 0.037 | 2.752 ± 0.142 | -1.654 ± 0.079 | 1.000 ± 0.000 | 0.747 ± 0.016 | 0.985 ± 0.002 |
| Perforant path, 25% kept | 3.805 ± 0.073 | 1.195 ± 0.037 | 1.029 ± 0.061 | 2.583 ± 0.030 | 2.776 ± 0.086 | 0.681 ± 0.051 | 3.735 ± 0.097 | -1.196 ± 0.078 | 0.947 ± 0.081 | 0.197 ± 0.043 | 2.787 ± 0.121 | -1.670 ± 0.055 | 1.000 ± 0.000 | 0.748 ± 0.015 | 0.985 ± 0.002 |
| CA1, 57% of cells removed | 3.161 ± 0.054 | 1.518 ± 0.027 | 0.821 ± 0.049 | 2.687 ± 0.025 | 2.339 ± 0.075 | 1.107 ± 0.036 | 3.714 ± 0.182 | -1.138 ± 0.088 | 0.913 ± 0.089 | 0.262 ± 0.036 | 2.801 ± 0.158 | -1.595 ± 0.091 | 1.000 ± 0.000 | 0.737 ± 0.016 | 0.978 ± 0.003 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### cand_ctl, R2 (final-state support), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA3 recurrent connections | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA3 (EC to CA1 only) | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No DG | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 75% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 50% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 25% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| CA1, 57% of cells removed | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA1 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA3 recurrent connections | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA3 (EC to CA1 only) | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No DG | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 75% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 50% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 25% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| CA1, 57% of cells removed | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA1 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA3 recurrent connections | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA3 (EC to CA1 only) | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No DG | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 75% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 50% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 25% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| CA1, 57% of cells removed | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA1 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### cand_ctl, R2 (final-state support), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA3 recurrent connections | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA3 (EC to CA1 only) | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No DG | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 75% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 50% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 25% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| CA1, 57% of cells removed | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA1 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA3 recurrent connections | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA3 (EC to CA1 only) | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No DG | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 75% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 50% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 25% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| CA1, 57% of cells removed | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA1 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA3 recurrent connections | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA3 (EC to CA1 only) | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No DG | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 75% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 50% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 25% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| CA1, 57% of cells removed | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA1 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### cand_ctl, R3 (starting-state familiarity), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA3 recurrent connections | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA3 (EC to CA1 only) | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No DG | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 75% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 50% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 25% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| CA1, 57% of cells removed | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA1 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA3 recurrent connections | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA3 (EC to CA1 only) | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No DG | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 75% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 50% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 25% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| CA1, 57% of cells removed | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA1 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA3 recurrent connections | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA3 (EC to CA1 only) | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No DG | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 75% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 50% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 25% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| CA1, 57% of cells removed | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA1 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### cand_ctl, R3 (starting-state familiarity), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA3 recurrent connections | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA3 (EC to CA1 only) | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No DG | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 75% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 50% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 25% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| CA1, 57% of cells removed | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA1 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA3 recurrent connections | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA3 (EC to CA1 only) | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No DG | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 75% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 50% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 25% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| CA1, 57% of cells removed | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA1 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA3 recurrent connections | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA3 (EC to CA1 only) | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No DG | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 75% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 50% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 25% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| CA1, 57% of cells removed | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA1 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### cand_ctl, R3s (self-support of the starting state), other-drawer lures, bins L1 to L5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI L1 | LDI L2 | LDI L3 | LDI L4 | LDI L5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.208 ± 0.030 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.818 ± 0.014 | 0.444 ± 0.052 | -0.044 ± 0.038 | -0.049 ± 0.027 | -0.055 ± 0.035 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA3 recurrent connections | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA3 (EC to CA1 only) | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No DG | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 75% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 50% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 25% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| CA1, 57% of cells removed | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA1 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 39.0 ± 2.1 | 61.0 ± 2.1 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA3 recurrent connections | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA3 (EC to CA1 only) | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No DG | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 75% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 50% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 25% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| CA1, 57% of cells removed | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA1 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Intact | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA3 recurrent connections | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA3 (EC to CA1 only) | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No DG | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 75% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 50% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 25% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| CA1, 57% of cells removed | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA1 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Vision code alone (baseline) | 100.0 ± 0.0 | 62.6 ± 4.6 | 13.8 ± 3.8 | 13.3 ± 2.2 | 12.7 ± 3.3 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | 0.000 ± 0.000 | 3.098 ± 0.000 | 3.937 ± 0.031 | 1.130 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 0.628 ± 0.090 | 0.592 ± 0.031 | 3.376 ± 0.055 | -1.410 ± 0.028 | 1.000 ± 0.000 | 0.653 ± 0.017 | 1.000 ± 0.000 |

### cand_ctl, R3s (self-support of the starting state), closer lures, levels C1 to C5, fixed thresholds

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 0.360 | 0.786 | 0.403 | not in text | not in text | not in text | not in text | not in text |
| Intact | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No CA1 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |
| No hippocampus | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Response rates:

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA3 recurrent connections | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA3 (EC to CA1 only) | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No DG | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 75% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 50% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Perforant path, 25% kept | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| CA1, 57% of cells removed | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| No CA1 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 | 81.2 ± 0.0 | 3.4 ± 0.0 | 15.4 ± 0.0 |
| Vision code alone (baseline) | 80.0 ± 0.9 | 20.0 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 93.7 ± 0.7 | 6.3 ± 0.7 | 0.0 ± 0.0 | 18.2 ± 1.4 | 81.8 ± 1.4 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 |

p(old | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA3 recurrent connections | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA3 (EC to CA1 only) | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No DG | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 75% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 50% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Perforant path, 25% kept | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| CA1, 57% of cells removed | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| No CA1 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 | 81.2 ± 0.0 |
| Vision code alone (baseline) | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

p(similar | lure) by level:

| Arm | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Intact | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA3 recurrent connections | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA3 (EC to CA1 only) | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No DG | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 75% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 50% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Perforant path, 25% kept | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| CA1, 57% of cells removed | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| No CA1 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 | 3.4 ± 0.0 |
| Vision code alone (baseline) | 97.4 ± 0.6 | 96.8 ± 0.6 | 95.4 ± 0.6 | 94.3 ± 1.1 | 84.7 ± 1.8 |
| No hippocampus | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

Signal detection (log-linear rates; AUC from the continuous signal):

| Arm | old repeat-foil dprime | old repeat-foil c | old lure-foil dprime | old lure-foil c | old repeat-lure dprime | old repeat-lure c | old_or_similar repeat-foil dprime | old_or_similar repeat-foil c | old_or_similar lure-foil dprime | old_or_similar lure-foil c | old_or_similar repeat-lure dprime | old_or_similar repeat-lure c | auc repeat-foil | auc lure-foil | auc repeat-lure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Young adults (Stark and colleagues 2013) | 2.828 | 0.529 | 1.698 | 1.094 | 1.131 | -0.320 | 2.540 | -0.199 | 2.241 | -0.049 | 0.298 | -1.319 | n/a | n/a | n/a |
| Intact | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 recurrent connections | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No CA3 (EC to CA1 only) | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| No DG | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | -0.883 ± 0.000 | 0.002 ± 0.000 | -0.884 ± 0.000 | -0.002 ± 0.000 | -0.884 ± 0.000 | 0.000 ± 0.000 | -1.016 ± 0.000 | 0.002 ± 0.000 | -1.017 ± 0.000 | -0.002 ± 0.000 | -1.017 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 | 0.500 ± 0.000 |
| Vision code alone (baseline) | 3.937 ± 0.031 | 1.130 ± 0.016 | -0.449 ± 0.000 | 3.322 ± 0.000 | 4.385 ± 0.031 | 1.354 ± 0.016 | 4.004 ± 0.054 | -1.096 ± 0.027 | 2.437 ± 0.083 | -0.312 ± 0.037 | 1.567 ± 0.057 | -2.314 ± 0.028 | 1.000 ± 0.000 | 0.961 ± 0.005 | 1.000 ± 0.000 |

### cand_ctl, each arm with its own thresholds, R1 (CA1 comparator), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.339 ± 0.025 | 0.753 ± 0.029 | 0.018 ± 0.002 | 0.535 ± 0.024 | 0.513 ± 0.027 | 0.346 ± 0.026 | 0.216 ± 0.030 | 0.085 ± 0.032 |
| No CA3 recurrent connections | 0.319 ± 0.032 | 0.761 ± 0.024 | 0.020 ± 0.002 | 0.507 ± 0.030 | 0.481 ± 0.034 | 0.324 ± 0.036 | 0.205 ± 0.036 | 0.078 ± 0.033 |
| No CA3 (EC to CA1 only) | 0.535 ± 0.018 | 0.741 ± 0.016 | 0.026 ± 0.003 | 0.613 ± 0.016 | 0.721 ± 0.019 | 0.644 ± 0.020 | 0.477 ± 0.030 | 0.222 ± 0.022 |
| No DG | 0.000 ± 0.000 | 0.002 ± 0.012 | 0.918 ± 0.012 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.337 ± 0.030 | 0.757 ± 0.022 | 0.019 ± 0.003 | 0.528 ± 0.026 | 0.512 ± 0.029 | 0.344 ± 0.037 | 0.217 ± 0.035 | 0.083 ± 0.034 |
| Perforant path, 50% kept | 0.339 ± 0.033 | 0.772 ± 0.021 | 0.020 ± 0.003 | 0.524 ± 0.034 | 0.513 ± 0.031 | 0.349 ± 0.039 | 0.221 ± 0.035 | 0.088 ± 0.036 |
| Perforant path, 25% kept | 0.339 ± 0.027 | 0.762 ± 0.023 | 0.019 ± 0.003 | 0.524 ± 0.026 | 0.511 ± 0.030 | 0.353 ± 0.030 | 0.222 ± 0.030 | 0.087 ± 0.032 |
| CA1, 57% of cells removed | 0.305 ± 0.029 | 0.787 ± 0.019 | 0.032 ± 0.003 | 0.450 ± 0.026 | 0.482 ± 0.033 | 0.314 ± 0.032 | 0.204 ± 0.036 | 0.074 ± 0.034 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### cand_ctl, each arm with its own thresholds, R2 (final-state support), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### cand_ctl, each arm with its own thresholds, R3 (starting-state familiarity), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### cand_ctl, each arm with its own thresholds, R3s (self-support of the starting state), closer lures (secondary)

| Arm | LDI | REC | p(old \| lure) | LDI C1 | LDI C2 | LDI C3 | LDI C4 | LDI C5 |
|---|---|---|---|---|---|---|---|---|
| Intact | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| No DG | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 75% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 50% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Perforant path, 25% kept | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| CA1, 57% of cells removed | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.812 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Vision code alone (baseline) | 0.755 ± 0.017 | 0.800 ± 0.009 | 0.000 ± 0.000 | 0.792 ± 0.014 | 0.786 ± 0.014 | 0.771 ± 0.016 | 0.761 ± 0.021 | 0.665 ± 0.025 |

### cand_ctl, older adults' criteria, R1 (CA1 comparator), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 76.9 ± 2.6 | 23.0 ± 2.6 | 0.0 ± 0.1 | 1.9 ± 0.3 | 67.1 ± 1.7 | 30.9 ± 1.6 | 0.0 ± 0.0 | 35.6 ± 2.2 | 64.4 ± 2.2 |
| Perforant path, 75% kept | 77.0 ± 2.3 | 23.0 ± 2.4 | 0.0 ± 0.1 | 2.0 ± 0.3 | 67.3 ± 1.6 | 30.8 ± 1.5 | 0.0 ± 0.0 | 35.8 ± 2.5 | 64.2 ± 2.5 |
| Perforant path, 50% kept | 78.7 ± 2.1 | 21.3 ± 2.2 | 0.0 ± 0.1 | 2.1 ± 0.3 | 67.3 ± 1.7 | 30.6 ± 1.6 | 0.0 ± 0.0 | 35.8 ± 2.1 | 64.2 ± 2.1 |
| Perforant path, 25% kept | 77.8 ± 2.0 | 22.1 ± 2.1 | 0.0 ± 0.1 | 2.1 ± 0.3 | 67.4 ± 1.6 | 30.5 ± 1.5 | 0.0 ± 0.0 | 35.6 ± 2.4 | 64.4 ± 2.4 |

### cand_ctl, older adults' criteria, R2 (final-state support), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 |
| Perforant path, 75% kept | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 |
| Perforant path, 50% kept | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 |
| Perforant path, 25% kept | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 |

### cand_ctl, older adults' criteria, R3 (starting-state familiarity), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 |
| Perforant path, 75% kept | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 |
| Perforant path, 50% kept | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 |
| Perforant path, 25% kept | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 |

### cand_ctl, older adults' criteria, R3s (self-support of the starting state), closer lures

| Arm | old to repeat | similar to repeat | new to repeat | old to lure | similar to lure | new to lure | old to foil | similar to foil | new to foil |
|---|---|---|---|---|---|---|---|---|---|
| Young adults, 20 to 39 | 81.2 | 11.7 | 4.1 | 40.3 | 47.6 | 8.3 | 2.6 | 11.6 | 82.0 |
| Adults 60 to 74 | 82.2 | 7.6 | 5.3 | 54.6 | 23.6 | 12.3 | 4.8 | 12.3 | 73.4 |
| Intact | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 |
| Perforant path, 75% kept | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 |
| Perforant path, 50% kept | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 |
| Perforant path, 25% kept | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 | 82.2 ± 0.0 | 4.7 ± 0.0 | 13.1 ± 0.0 |

## CA3 learning on lures: each candidate against the no-CA3-learning control

R1, young-adult criteria, intact model, evaluation seeds 300 to 309; per-seed differences (candidate minus control). It matters if the mean is larger in size than the sd over seeds (twenty-fifth amendment); closer lures decide, other-drawer lures are reported.

| candidate | lures | measure | candidate | control | mean difference | sd | matters |
|---|---|---|---|---|---|---|---|
| cand_p0.09 | closer | LDI | 0.337 | 0.339 | -0.002 | 0.010 | no |
| cand_p0.09 | closer | p(old | lure) | 0.015 | 0.018 | -0.003 | 0.001 | yes |
| cand_p0.09 | other-drawer | LDI | 0.036 | 0.037 | -0.001 | 0.015 | no |
| cand_p0.09 | other-drawer | p(old | lure) | 0.000 | 0.000 | +0.000 | 0.000 | no |
| cand_p0.30 | closer | LDI | 0.336 | 0.339 | -0.003 | 0.011 | no |
| cand_p0.30 | closer | p(old | lure) | 0.014 | 0.018 | -0.004 | 0.001 | yes |
| cand_p0.30 | other-drawer | LDI | 0.034 | 0.037 | -0.003 | 0.013 | no |
| cand_p0.30 | other-drawer | p(old | lure) | 0.000 | 0.000 | +0.000 | 0.000 | no |

## Every prediction, each arm scored in turn in the table script's prediction slot

| prediction | cand_p0.09 | cand_p0.30 | cand_ctl |
|---|---|---|---|
| H1 | falsified | falsified | falsified |
| H2 | falsified | falsified | falsified |
| H3 | supported | supported | supported |
| H4 | supported | supported | supported |
| H5 | falsified | falsified | falsified |
| 6 | held | held | held |
| 7 | held | held | held |
| 8 | failed | failed | failed |
| 9 | failed | failed | failed |
| 10 | failed | failed | failed |
| 11 | held | held | held |
| 12 | held | held | held |
| 13 | not run | not run | not run |
| 14 | failed | failed | failed |

Numbers behind each outcome are in `results/e10_candidates_scores.json` (predictions_by_arm).
