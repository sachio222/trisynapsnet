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

## 5. Why CA3 brings back half of an exact repeat (arithmetic, no protocol run)

`scripts/e39_ca3.py`, `scripts/e39_ca3_w.py`, `scripts/e39_ca3_q.py`: one list of E37's model, with the inputs CA3 receives at the start of recall captured, and a static stand-in for the dynamics (the 68 most driven cells fire, the recurrent input is recomputed, five rounds). The stand-in gives 0.51 of a repeat's stored pattern and 0.19 of a lure's source pattern; the model gives 0.52 and 0.17.

What each input gives the stored cells of an exact repeat, in sd of the other cells' input:

| Input at recall | Advantage of stored cells | Stored cells recalled with this input alone |
|---|---|---|
| Entorhinal (perforant), potentiated × 3 | 2.41 sd | 0.33 |
| Dentate (mossy), at 0.2 of its study strength | 2.56 sd | with entorhinal: 0.59 |
| Recurrent, from the cells the entorhinal input starts | 0.50 sd | all three: 0.51 |
| Recurrent, if the whole stored pattern were firing | 0.99 sd among all cells, 2.17 sd among thorny cells | |

Recalling 0.81 of 68 cells out of 3,400 needs an advantage of about 2.9 sd.

- **The recurrent input lowers recall.** Adding it takes 0.59 to 0.51, and multiplying it makes recall fall further (0.43 at × 2, 0.33 at × 4, thorny cells only). From a partial cue, the cells that fire wrongly recruit their own partners.
- **Reason: 37% of a stored pattern's own connected pairs are potentiated.** The study rule gives a stored cell a plateau with probability 0.30, and a plateau cell potentiates all its active inputs; other stored cells potentiate 7.85% of theirs. The recorded share of CA3 cells with a plateau in one experience is 0.05 to 0.09 (E10 protocol, change 27), so 0.30 is already above the recordings.
- **Solving for the share.** With further within-pattern pairs potentiated at random and everything else unchanged, an exact repeat recalls 0.57, 0.68, 0.80 and 0.91 of its pattern at shares 0.50, 0.65, 0.80 and 1.00. Lures stay near their input: 0.14 to 0.40 by keep at share 1.00, none completed. So a share of about 0.8 would make CA3 complete repeats and leave lures apart.

Set beside recordings:

| Quantity | Needed | Recorded | Verdict |
|---|---|---|---|
| Share of a pattern's recurrent pairs potentiated in one viewing | about 0.8, for a repeat to recall 0.81 | follows from the plateau share, 0.05 to 0.09 per experience (Li and colleagues 2024; Balind and colleagues 2026; Dong and colleagues 2021), which gives about 0.12 to 0.16 | Outside, by about five times |
| CA3 cells reactivated by a repeat | used as the target: 0.81 | 0.81 ± 0.03 is the overlap of the cells active at any time in two 6-minute explorations of one box (Vazdarjanova and Guzowski 2004) | Wrong unit for one 2 s picture. Six minutes hold many passes through each place, so both the potentiated share and the cells counted are sums over many events. No recording in hand gives CA3 reactivation for a picture seen once |

So the arithmetic does not show that CA3 must complete a once-seen picture. It shows that with recorded one-shot plasticity it cannot, in this model, and that the 0.81 I set as the target belongs to repeated experience.

What the behaviour adds. A person with dentate gyrus damage and an intact CA1 called lures "old" about five times as often as "similar" (Baker and colleagues 2016, `docs/sources/ca1_direct_route.md`). For lures to be taken for repeats when the dentate gyrus is missing, something downstream must turn a lure's input into the stored item's output, which is completion, and the dentate gyrus must be what stops it. A model whose CA3 completes nothing has nothing for the dentate gyrus to stop, which is why removing it costs nothing here. That argues for completion after one viewing by some route. It does not say the route is recurrent potentiation of 0.8 of the pairs.

Open, in order:
1. A recorded value for hippocampal reactivation of a once-seen item (single units in people or monkeys, repeat against first viewing), to replace the 0.81.
2. Which mechanism could give completion after one viewing at the recorded plateau share: more than one retrieval cycle per 2 s viewing (theta cycles within a viewing each give a chance of a plateau), replay between study and test, or a rule other than plateaus at recurrent synapses (pairing without a plateau potentiates CA3 to CA3 synapses in slices; Mishra and colleagues 2016).
3. The static stand-in is not the model's dynamics; any value taken from it needs a model probe before a protocol.

## 6. The readout, not CA3's strength, decides whether the dentate gyrus matters (arithmetic on E38's lists)

Sources since section 5 (`docs/sources/one_shot_completion.md`): after one 2 s viewing, human CA3/DG responds to a similar lure almost as to a new picture (bias score 0.15, where 0 is like a first showing and 1 like a repeat), while CA1 and the cortex around it respond to it 0.59 to 0.83 of the way toward a repeat (Bakker and colleagues 2008; Lacy and colleagues 2011). Only 9% of CA3 place fields form on the first lap of a new track (Dong and colleagues 2021), and every recorded way of potentiating CA3 to CA3 synapses needs 15 to 300 pairings or minutes of experience. So recorded biology does not ask CA3 to complete a once-seen picture, and the weak completion in section 5 is not counted as a fault.

The no-CA3 arm. The model's own intact CA1 follows the recording that entorhinal layer III input alone does not fire a CA1 pyramidal cell (Takahashi and Magee 2009), while the no-CA3 arm fires exactly the cells that input picks. The arm contradicts the model's own rule. The recordings on removing CA3 are mixed (half of CA1 fields suppressed acutely, Davoudi and Foster 2019; fields kept for weeks and recognition spared, Nakashiba and colleagues 2009, Brun and colleagues 2002 abstract), and none tested lures, so the arm is not used to judge the circuit until it is rebuilt from them.

The readout. The hippocampal signal R1 is the match between the code CA1 returns and the test picture. A lure's best possible R1 is its own similarity to its source, reached when CA1 returns the source perfectly, so R1 can never make a lure look like a repeat, whatever the circuit does. Yet a person with dentate gyrus damage called lures "old" about five times as often as "similar" (Baker and colleagues 2016), and human CA1 treats lures much like repeats. A readout of how much of a stored CA3 pattern comes back (`scripts/e39_readout.py`, `results/e39_readout.json`), with the "old" level set where 0.812 of repeats reach it:

| Condition, arm | Repeat's CA3 overlap with its stored pattern | Lure's with its source's | Lures reaching the repeat level |
|---|---|---|---|
| Overlap 0.07, intact | 0.51 | 0.27 | 0.043 |
| Overlap 0.07, no DG | 0.59 | 0.43 | 0.198 |
| Overlap 0.19, intact | 0.43 | 0.20 | 0.039 |
| Overlap 0.19, no DG | 0.36 | 0.21 | 0.239 |
| Overlap 0.07, no recurrent synapses | 0.58 | 0.30 | 0.024 |

Under this readout removing the dentate gyrus makes the hippocampus call 4.6 to 6.1 times as many lures old, the direction and rough size of the patient's error, with no value changed. Under R1 it changes nothing. This is arithmetic on logged overlaps, not a decision rule run on the lists, and the threshold here comes from evaluation repeats; a protocol would set it from background lists.
