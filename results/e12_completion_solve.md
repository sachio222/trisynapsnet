# CA3 completion against people's false "old" answers to lures

Built by `scripts/e12_completion_solve.py` from the scored evaluation files (seeds 300 to 309, closer lures C1 to C5, intact hippocampus, no familiarity module); no model run. R1 is the cosine between the code CA1 returns and the cue's code. An answer is "old" above the old threshold and "new" below the new threshold, both set on background lists to people's p(old | repeat) 0.812 and p(new | foil) 0.820. Completion is the symmetric overlap of a lure's final CA3 state with its studied drawing's stored pattern.

| | E10 cand_p0.30 | E12 picture_lo |
|---|---|---|
| R1 old / new thresholds | 0.914 / 0.640 | 0.752 / 0.608 |
| R1 mean, repeats | 0.930 ± 0.002 | 0.800 ± 0.007 |
| R1 mean, closer lures | 0.668 ± 0.004 | 0.580 ± 0.003 |
| R1 sd, closer lures | 0.109 ± 0.002 | 0.083 ± 0.003 |
| R1 mean, foils | 0.573 ± 0.004 | 0.550 ± 0.005 |
| p(old \| lure) | 0.014 ± 0.003 | 0.004 ± 0.002 |
| p(new \| lure) | 0.403 ± 0.017 | 0.602 ± 0.019 |
| old threshold above the lure mean, in lure sd | 2.25 ± 0.05 | 2.08 ± 0.06 |
| shift of the lure distribution for p(old \| lure) 0.40, in lure sd | 2.06 ± 0.05 | 1.75 ± 0.07 |
| threshold that gives p(old \| lure) 0.40 | 0.689 ± 0.003 | 0.608 ± 0.004 |
| ... its p(old \| repeat) | 0.999 ± 0.001 | 0.990 ± 0.005 |
| ... its p(old \| foil) | 0.088 ± 0.020 | 0.291 ± 0.025 |
| CA3 completion, median repeat | 0.547 ± 0.003 | 0.510 ± 0.003 |
| CA3 completion, mean lure | 0.183 ± 0.002 | 0.149 ± 0.002 |
| lures completed at least as well as the 18.8th-percentile repeat | 0.017 ± 0.003 | 0.000 ± 0.000 |
| lures completed by half or more | 0.016 ± 0.003 | 0.000 ± 0.000 |
| completion by level C1 to C5 | 0.314, 0.216, 0.158, 0.125, 0.103 | 0.155, 0.152, 0.148, 0.146, 0.145 |

**Decision rule against signal.** Lowering E10's old threshold to 0.689 would call 40% of lures old. It would also call 8.8% of foils old (people 2.6%) and 99.9% of repeats (people 81.2%). So a level change goes part of the way and overshoots on foils and repeats. People's pair of rates, 0.40 for lures and 0.026 for foils, means lure and foil answers sit z(0.40) − z(0.026) = 1.69 sd apart at the old criterion. E10's R1 puts lures 0.87 lure sd above foils. The rest of the gap is in the signal: lures do not return the studied drawing's code. Only 1.7% of E10's lures complete in CA3 as well as the 18.8th-percentile repeat (C1 completion averages 0.31, against a median repeat of 0.55). E12's layer II code lowers lure completion further (C1 0.15).

## Recorded CA3 completion for a changed input

Arc catFISH in rats, in the model's overlap score (Vazdarjanova and Guzowski 2004, full text; `e12_sources.json`, group ca3_completion):

| Epoch pair | CA3 | CA1 |
|---|---|---|
| same box twice (A/A) | 0.81 ± 0.03 | 0.76 ± 0.10 |
| altered box (A/A′: objects swapped, rearranged, or the box moved to a new room) | about 0.60, by eye | about 0.47, by eye |
| different room and box (A/B) | 0.02 ± 0.06 | 0.18 ± 0.08 |

So CA3 keeps about 0.60 / 0.81 = 0.74 of its same-input overlap after a moderate change. CA1 keeps about 0.62 of its own. Lee and colleagues 2004 and Neunuebel and Knierim 2014 point the same way: CA3 stays coherent with the original arrangement at cue mismatches where CA1 or DG do not (their correlation values are in figures only).

In E10 a C1 lure's CA3 state overlaps the studied pattern by 0.31, against a median repeat of 0.55, so CA3 keeps 0.57 of a repeat's completion. Recorded CA3 keeps about 0.74. With 2% of CA3 active, the symmetric overlap is close to the overlap score, so the two are on about the same scale. The input changes are not matched: an altered box and a distorted drawing are not the same size of change, and no source gives the entorhinal overlap of A/A′. So the comparison says only this: recorded CA3 completes a moderately changed input more fully than the model completes its most similar lure. The candidate cause is the completion signal, and its size is close to the gap found above (lures 0.87 sd above foils, people's rates imply 1.69). By the cheapest-check rule the next step is arithmetic on a CA3 completion parameter with a source-stated basis. None is in hand yet, so nothing is run.

