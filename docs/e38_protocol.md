# E38 protocol: lure keep at the graded recorded ends, and the "old" criterion set on the whole decision rule

Written 2026-11-25, after E37's results (`results/e37.md`), the arithmetic on E37's saved lists (`results/e38_solve.md`) and the prediction from those lists (`scripts/e38_predict.py`, `results/e38_predict.json`), and before any list named below is run.

## Question

E37 matched people's lure answers in one of four input conditions: unrelated entorhinal overlap 0.07 with mean lure keep 0.41. A lure's keep is the share of its source's entorhinal code that it keeps beyond an unrelated picture. E34 to E37 ran keep at 0.29 and 0.41, the two ends of one reading of inferior temporal (IT) recordings: the share of units active at half their peak, on single trials of about 3 spikes, which discards most of the graded similarity (`results/e25.md`). The same units read as graded responses keep 0.59 to 0.68 over all lure pairs (Jannuzi and colleagues 2026). Those ends were never run. Does the model answer lures as people do at the graded ends, and at both ends of the entorhinal overlap?

## What changes from E37

| Part | Value | Status |
|---|---|---|
| Mean lure keep | 0.59 and 0.68 | Measured ends (graded IT measure, monkey 1 and monkey 2, all pairs). **Assumed:** that the model's binary keep on noiseless codes equals the graded recorded value. The binary recorded value (0.29 to 0.41) is lowered by single-trial count noise, so the true value lies between the two measures |
| "Old" threshold on the hippocampal signal | set so that the whole rule (hippocampal signal, or familiarity when the signal passes the "new" threshold) calls 0.812 of background repeats old | Scoring correction. E37 set it so the hippocampus alone reached 0.812 and familiarity then added more. Set by repeats and foils only |
| Background lists | E37's, at the same overlap (`results/e37_background_u<u>_T0.41.json`) | Repeats and foils in background lists do not depend on keep (their signals are identical in E37's two keep conditions) |

Everything else is E37's: lure spread across pairs keep × (1 + 0.197 z) capped at 0.99, dentate drive at recall × 0.2 (measured end), entorhinal-to-CA3 potentiation after a plateau × 3 (fitted to the recorded keep ratio), recurrent potentiation × 1.78, gated familiarity (assumed rule) at patients' strength (repeats 1.42, lures 0.68 × keep / mean keep), gains from `results/e37_gains_u<u>.json`, arms intact, no recurrent synapses, no CA3, no DG, 57% of CA1 removed.

## Runs

Evaluation seeds 300 to 309, 8 lists each, 80 lists per condition, in four conditions: overlap 0.07 and 0.19, each at keep 0.59 and 0.68. Seed 300 runs first in every condition as the short run. Scores from `scripts/e38_score.py`, familiarity drawn 20 times.

## Predictions

From E37's lists, the share of lures passing the "new" threshold was tabulated against keep and applied to the new keep distributions. The same table gives back E37's own answers at keep 0.29 and 0.41 to within 0.01.

1. **Overlap 0.07, both keeps:** lures new at most 0.05 (predicted 0.01; people 0.083). Lures old 0.32 to 0.42 (predicted 0.34 to 0.35 from familiarity, plus hippocampal "old" answers to lures with keep above about 0.9, which are 0.4% and 5% of lures; people 0.403). Lures similar 0.55 to 0.67 (people 0.476). LDI 0.40 to 0.52, above people's 0.360. REC 0.76 to 0.82 (people 0.786). Foils old 0.02 to 0.04.
2. **Overlap 0.19:** at keep 0.59, lures new 0.10 to 0.25 and old 0.26 to 0.36; at keep 0.68, new 0.05 to 0.18 and old 0.28 to 0.40. REC 0.76 to 0.82. This is the end where E37 called half of lures new.
3. **CA3 keep ratio** at overlap 0.07 inside the recorded 0.72 to 1.23 at both keeps (0.54 and 0.69 at keep 0.29 and 0.41 in E37). A check on the fitted value, not independent. At overlap 0.19, reported with no prediction.
4. **Lure bins:** 1 − p(old | lure) rises from bin 1 to bin 5 by less than 0.10, against people's 0.48. The input bins differ little in keep, so this is expected to fail against people.
5. **Lesion arms, at intact thresholds:** without DG, REC within 0.15 of intact. Without CA3, lures called similar stay within 0.10 of intact, as in E37. That would again disagree with the lure deficits reported when CA3 and DG are damaged or aged, and is counted as a fault of the model, not a success.
6. **Whole hippocampus removed:** patients' pattern by construction; reported, not counted.

## Stop rules

- S1: after seed 300 at overlap 0.07, if lures new is above 0.15 at either keep, the remaining seeds at that overlap stop and the prediction is reported as failed.
- S2: a failed run is reported as failed; nothing is rerun with changed values.
- S3: nothing is changed after seeing evaluation lists. Any further value is a new protocol.

## Limits declared now

- Two recorded readings of the same neurons give different keeps, and people's answers may lie between them. E34 to E38 together run both; a match at one reading is not a test of which reading is right.
- One value is fitted and one decision rule is assumed, as in E37. Familiarity is drawn at patients' strength, not produced by a module.
- Lure bins are sorted by people's answers, and no recording gives neural similarity by bin.
- Repeats are exact copies of the studied code.
