# E39 arithmetic: the lists never needed CA3, because a repeat is an exact copy of the studied code

No model was run. `scripts/e39_arms.py` works on E37's saved lists (`results/e39_arms.json`). The hippocampal signal is the cosine of a test picture's entorhinal code with the code CA1 returns for it. A lure's keep is the share of its source's entorhinal code that it keeps beyond an unrelated picture.

## 1. Every route into CA1 returns the same signal

In the model, intact CA1 at recall is driven by CA3 alone. With CA3 removed, CA1 is driven by its direct entorhinal layer III input alone: the cells that input drives hardest fire, and their stored return synapses give back an entorhinal code. Signal medians, unrelated entorhinal overlap 0.07, both keep conditions pooled:

| Arm | Repeats | Foils | Lures, keep under 0.2 to keep over 0.5 | Repeats above lures (AUC) | Lures above foils (AUC) |
|---|---|---|---|---|---|
| Intact | 0.98 | 0.18 | 0.19 to 0.50 | 1.000 | 0.879 |
| No CA3 | 0.99 | 0.19 | 0.20 to 0.50 | 1.000 | 0.909 |
| No DG | 0.98 | 0.17 | 0.18 to 0.58 | 1.000 | 0.933 |
| No recurrent synapses | 0.98 | 0.17 | 0.18 to 0.48 | 1.000 | 0.852 |
| 57% of CA1 removed | 0.97 | 0.18 | 0.19 to 0.47 | 1.000 | 0.867 |

AUC is the chance that a random item of the first kind has a higher signal than a random item of the second. At overlap 0.19 the picture is the same, except that the arm without CA3 separates lures from foils better than the intact model (0.793 against 0.668).

So on these lists the signal is the similarity of the input, passed through whichever route is left. No part of the circuit adds to it, and that is why removing CA3 or the dentate gyrus costs nothing.

## 2. Why: the input makes the task easy

A repeat is shown as the studied entorhinal code itself, so it returns at 0.98 by any route, and the most similar lure keeps too little to come near it (highest lure signal 0.82). Two codes are told apart perfectly before the hippocampus does anything.

Recorded neurons do not repeat themselves exactly. In the IT recordings behind the lure values (`results/e25.md`), a lure keeps 0.10 to 0.16 of its source's active units on single trials, and that is 0.29 to 0.41 of what a repeat keeps, so a repeat keeps about 0.34 to 0.39, estimated from Poisson count noise (an upper bound if counts vary more than Poisson). In CA3 and CA1, the same box visited twice reactivates 0.81 and 0.76 of the cells (Vazdarjanova and Guzowski 2004). No value for entorhinal cells is in hand.

## 3. What a noisy repeat does to each route (prediction, before the probe)

Direct route. CA1's entorhinal layer III input reaches each cell through a fixed random projection, and the most driven 0.5% to 2% fire. For two Gaussian drives with correlation ρ, the share of the same cells firing beyond chance is:

| Drive correlation | 0.15 | 0.36 | 0.6 | 0.8 | 0.95 |
|---|---|---|---|---|---|
| Same cells, 0.5% active | 0.01 | 0.05 | 0.15 | 0.33 | 0.64 |
| Same cells, 2% active | 0.02 | 0.09 | 0.22 | 0.41 | 0.69 |

A repeat that keeps 0.36 of its code would bring back 5% to 9% of its CA1 cells by the direct route, and one that keeps 0.8 about 33% to 41%. The direct route thins out what it is given.

Route through CA3. Recurrent synapses can rebuild a stored pattern from part of it (pattern completion), so a noisy repeat can still bring back its whole CA3 pattern, and CA1 then returns the stored code. The signal for a repeat then equals the similarity of the noisy test code to the stored one, and a lure's stays near its own keep.

Predictions for `scripts/e39_probe.py` (repeat keep r of 1.0, 0.8, 0.6 and 0.36 at overlap 0.07, lure keep 0.41 of a repeat's):

1. r = 1.0 gives back E37: every arm separates repeats from lures with AUC 1.000.
2. As r falls, the arm without CA3 loses the separation of repeats from lures and from foils faster than the intact model. At r = 0.36 its AUC for repeats above foils is below the intact model's by at least 0.05.
3. If prediction 2 fails, CA3 in this model does not complete from a noisy cue, and the fault is in CA3's recall (the entorhinal cue or the recurrent synapses), not in the input alone.

## Status

| Part | Status |
|---|---|
| Repeat as an exact copy (E34 to E38) | Assumed, and wrong against every recording in hand |
| Repeat keep 0.34 to 0.39 | Estimated from IT single units on single trials under Poisson noise. An entorhinal population over a 2 s viewing would be less noisy, so this is a low end |
| Repeat keep about 0.8 | Recorded in CA3 and CA1 (reactivated cells), not in entorhinal cortex |
| Direct entorhinal drive firing CA1 without CA3 | Assumed as modelled. Recordings on it are being collected in `docs/sources/ca1_direct_route.md` |

## 4. Probe result (2026-11-25, after the prediction above)

`scripts/e39_probe.py`, overlap 0.07, lure keep 0.41 of a repeat's, three lists per level (`results/e39_probe_u0.07_T0.41.json`). Overlap of a test item's CA3 pattern with its stored pattern, and each arm's AUC:

| Repeat keeps | Input overlap, repeat / lure | CA3 overlap, repeat / lure | Repeats above lures: intact | No CA3 | No DG | No recurrent |
|---|---|---|---|---|---|---|
| 1.0 | 1.00 / 0.45 | 0.52 / 0.17 | 1.000 | 1.000 | 1.000 | 1.000 |
| 0.8 | 0.81 / 0.38 | 0.41 / 0.12 | 1.000 | 1.000 | 1.000 | 1.000 |
| 0.6 | 0.63 / 0.30 | 0.29 / 0.08 | 1.000 | 1.000 | 1.000 | 1.000 |
| 0.36 | 0.41 / 0.21 | 0.14 / 0.05 | 0.937 | 0.954 | 0.988 | 0.902 |

Signal medians at 0.36: intact repeat 0.26, lure 0.18, foil 0.18; no CA3 0.29, 0.20, 0.19; no DG 0.34, 0.18, 0.17.

- Prediction 1 held.
- Prediction 2 failed. At every level the arm without CA3 does as well as the intact model or better, and the arm without the dentate gyrus does best.
- So prediction 3 applies: CA3 in this model does not complete. An exact repeat brings back 0.52 of its stored CA3 pattern, about half of what the input carries, and a noisy repeat proportionally less (0.41, 0.29, 0.14). Recurrent synapses add little (0.937 against 0.902 without them at 0.36). Recorded CA3 reactivates 0.81 of its cells when the same box is visited twice (Vazdarjanova and Guzowski 2004).
- The direct route does not thin out the signal as the Gaussian arithmetic in section 3 said it would. That arithmetic is for CA1 cells; the signal is read after CA1's return synapses, which recover the stored code from few cells.

Three faults now stand, in the order found: a repeat shown as an exact copy; CA3 that loses half of a repeat's pattern instead of completing it; and a direct entorhinal input that fires CA1 without CA3 as sharply as CA3 does, against slice and silencing recordings (`docs/sources/ca1_direct_route.md`).
