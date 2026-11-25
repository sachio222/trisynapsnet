# E40 protocol: a retrieval-strength readout of CA3, scored on E38's saved lists, tested against people and patients

Written 2026-11-25, after `results/e39_arms.md` section 6, and before E38's lists are scored with this readout. No model is run.

## Question

The hippocampal signal used through E38 is the match between the code CA1 returns and the test picture. A lure can never reach a repeat's level on it, so no circuit change can make lures look old, and removing the dentate gyrus (DG) changes nothing. A person with DG damage and an intact CA1 called lures "old" about five times as often as "similar", with targets and foils in the control range (Baker and colleagues 2016). Human CA1 responds to similar lures 0.59 to 0.83 of the way toward a repeat (Bakker and colleagues 2008). Does a readout of how strongly a stored memory comes back give people's answers with the circuit intact, and the patient's error with the DG removed?

## The readout

B, for each test item: the largest overlap of CA3's final state with any stored CA3 pattern (logged as `best_overlap` for every item, foils included; no knowledge of which item is the source). **Assumed:** that the strength of retrieval in CA3 reaches the old/similar/new decision through CA1. Status: assumed rule, motivated by the human CA1 recordings above; no recording measures it.

## Scoring

As E38 (`scripts/e38_score.py`), with B in place of R1: "new" threshold where 0.820 of background foils fall below it; "old" threshold set so the whole rule calls 0.812 of background repeats old; familiarity can call an item old only when B passes the "new" threshold, at patients' strength (repeats 1.42, lures 0.68 × keep / mean keep), criterion so that 2.6% of background foils are called old. Background lists: E37's at the same overlap. Arms with B logged: intact, no DG, no recurrent synapses. The no-CA3 arm has no CA3 state and is not scored (see `results/e39_arms.md` section 6). Lesion arms are scored with the intact thresholds and criterion (a patient keeps the decision stage). Conditions: E38's four (overlap 0.07 and 0.19, keep 0.59 and 0.68), 80 lists each.

## What was seen before this was written

On E38's evaluation lists, with the source's own pattern (`phi_paired`, which a brain could not use) and a threshold from evaluation repeats: lures reaching the repeat level 0.043 and 0.039 intact, 0.198 and 0.239 without DG, 0.024 without recurrent synapses. On one background list, B medians repeat 0.36, lure 0.12, foil 0.09. Nothing else with B.

## Predictions

1. **DG removed, hippocampus alone:** lures called old at least 3 times the intact rate, in all four conditions.
2. **DG removed, with familiarity (the patient's case):** lures called old more often than similar, in all four conditions. Repeats called old and foils called new each within 0.10 of intact.
3. **Recurrent synapses removed:** lures called old at most the intact rate.
4. **Intact, with familiarity:** foils old 0.02 to 0.04 and REC 0.76 to 0.82 (set by the scoring). Lures old 0.30 to 0.50, new at most 0.20. LDI 0.20 to 0.50.
5. **Lure bins:** 1 − p(old | lure) rises from bin 1 to bin 5 by less than 0.15 (the input bins differ little in keep).

## Rules

- S1: nothing is changed after seeing the scores; any further readout or value is a new protocol.
- The ratio in prediction 2 is compared with the patient's about 5 to 1, but only its direction is predicted, because the patient's exact proportions are in a table not obtained.

## Limits declared now

- One assumed readout and one assumed decision rule; one fitted value (entorhinal-to-CA3 potentiation × 3).
- Repeats are exact copies of the studied code.
- The model's no-DG arm removes the DG at study and at test; the patient's damage also took part of CA3.
- One patient.
