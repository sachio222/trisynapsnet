# Record: from a model whose lesions cost nothing to a tested account of CA3 and the dentate gyrus

2026-11-25 to 2026-11-27. This is the record of what was done, in order, with the numbers and where each is stored. Every result file named here is in `results/`, every script in `scripts/`, and each step is one or more commits on this branch.

## Terms

The model is a simulation of the hippocampus tested on the Mnemonic Similarity Task (Stark and colleagues 2013). People study pictures, then see repeats, lures (pictures similar to studied ones) and foils (new pictures) and answer "old", "similar" or "new". Young adults answer, as shares of all trials: repeats 0.81 / 0.12 / 0.04, lures 0.40 / 0.48 / 0.08, foils 0.03 / 0.12 / 0.82.

A picture reaches the model as an entorhinal code. The dentate gyrus (DG) gives similar pictures different patterns and drives CA3 through the mossy fibres. CA3 cells also receive the entorhinal code directly through the perforant path and connect to each other through recurrent synapses. A lure's keep is the share of its source picture's entorhinal code it keeps beyond an unrelated picture. Conditions are named by the overlap of unrelated entorhinal codes (0.07 or 0.19) and the mean lure keep (0.59 or 0.68). `docs/ledger.md` lists every value in the model as measured, fitted, assumed, a scaling choice or contradicted by recordings.

## 1. The starting fault (E38 to E40)

| Step | Finding | Stored in |
|---|---|---|
| E38 | With recorded graded lure keep, recognition matched people (0.79 against 0.786) and lures came out 0.31 to 0.35 old, 0.53 to 0.65 similar. Removing CA3 changed nothing | `e38.md` (3953eb2) |
| E39 | Why: repeats are exact copies of the studied code, so every route into CA1 returns the same signal. CA3 recalled 0.52 of an exact repeat's pattern. A target of 0.81 used earlier was a value for two six-minute visits, the wrong unit | `e39_arms.md` |
| E40 | A readout taken from CA3 itself made DG and recurrent lesions cost recognition, but lures went to "new", where the DG patient calls them "old" | `e40.md` (03af02c) |

## 2. Forward probes that did not find the part (E41 to E46)

Network size, recall window, pattern size, inhibition gain, a winner-take-all rule and the published E%-max rule were each changed and probed. None gave selective recall, several predictions failed, and one result (a patient-like pattern without DG) came from an oversized fitted value. These are kept as a record of what the fault is not: `e41.md` to `e46.md`. Two findings carried forward:

- Recall in the model spreads under pooled inhibition; inhibition per firing cell is 1.6 units against 1.0 of recurrent excitation, where recordings give about 20 to 70 (E44).
- Each CA3 cell had 710 perforant synapses, the rat's 3,750 scaled by network size, and the potentiation of those synapses (x3) had been fitted at that count (E46).

## 3. The perforant path at recorded values (E47)

Protocol 1746489, results e52db20, `e47.md`. Perforant synapses per CA3 cell set to the rat's 3,750; potentiation set to the measured x1.567 (McMahon and Barrionuevo 2002) in place of the fitted x3. 80 evaluation lists per condition, no failures.

| Condition | CA3 keep ratio (recorded 0.72 to 1.23) | CA3 cells at recall (pattern 68) | Lures old / similar / new |
|---|---|---|---|
| u 0.07, keep 0.59 | 1.05 | 64 to 70 | 0.35 / 0.64 / 0.01 |
| u 0.07, keep 0.68 | 1.04 | | 0.35 / 0.64 / 0.00 |
| u 0.19, keep 0.59 | 0.89 | | 0.30 / 0.54 / 0.16 |
| u 0.19, keep 0.68 | 0.94 | | 0.34 / 0.58 / 0.08 |

Four of five written predictions held; removing the recurrent synapses cost 0.08 of recognition at u 0.19 where at least 0.10 was predicted. One fitted value is replaced by two measured ones.

## 4. The method changed (2026-11-26)

From here the work ran backwards from one wrong outcome, by arithmetic on saved results, with a run only to check a single link and its predicted numbers written first. The method is written up as the skill `find-the-wrong-part-via-backward-chain`.

## 5. The chain from the DG patient (E48 to E51)

| Step | Kind | Finding | Stored in |
|---|---|---|---|
| E48 | Arithmetic | The DG patient (Baker and colleagues 2016) calls lures "old" and almost never "similar". The part that fails is the assumed meaning of "similar". Needed: an item is recalled, and a signal says whether the DG treats it as the stored picture | `e48.md` (cb0b5fc, 3086709) |
| E49 | Run, 8 lists, 4 minutes | The signal exists in the circuit: among the 68 CA3 cells a test item's mossy input selects, the share of connected recurrent pairs that are potentiated. Repeats 0.17 to 0.18, lures 0.05 to 0.06, foils 0.04 to 0.05; 2% of lures pass as repeats. Without DG, on the perforant-selected cells, 88 to 90% of lures pass. Three of five predictions held; the repeats' value was predicted 0.30 to 0.40 because the selected cells were taken to be the whole stored pattern, and are 0.62 of it | `e49.md` (d9048ef, cab6882) |
| E50 | Arithmetic | With that signal, recall and familiarity, lure totals come out 0.41 / 0.58 / 0.02 and 0.38 / 0.51 / 0.11 with no lure answer used. Lures called old do not fall across similarity bins (0.44 to 0.39; people 0.66 to 0.18); familiarity means of 1.30 down to 0.01 would be needed, the model gives 0.72 to 0.64 | `e50.md` (ee5ee08) |
| E51 | Arithmetic | The proportional familiarity rule gives a repeat 1.00 against the recorded 1.42. A line through the recorded repeat and mean-lure strengths gives 0.57 to 0.25 across bins, two-thirds of people's range. The lists' per-pair similarity orders the bins at 0.20 of a full ordering | `e51.md` (2d147e7) |

The rule that results: an item is recalled if CA3's final state overlaps a stored pattern above a level n; a recalled item is "old" if the DG signal passes a level s or familiarity passes a criterion c, otherwise "similar"; an item not recalled is "new". Familiarity is computed from strengths measured in patients (Kirwan and colleagues 2012), not simulated.

## 6. The test on unseen lists (E52)

Protocol 21ee679, results 5059ec7, `e52.md`. Criteria n, s and c from 16 background lists per condition, using people's foil and repeat totals only. 80 evaluation lists per condition that no earlier step used, lure keep 0.68. All eight written predictions held.

| | People | u 0.07 intact | u 0.19 intact | u 0.07 no DG | u 0.19 no DG |
|---|---|---|---|---|---|
| Repeats | 0.81 / 0.12 / 0.04 | 0.88 / 0.12 / 0.00 | 0.87 / 0.13 / 0.00 | 0.99 / 0.00 / 0.01 | 0.94 / 0.00 / 0.06 |
| Lures | 0.40 / 0.48 / 0.08 | 0.41 / 0.57 / 0.02 | 0.37 / 0.50 / 0.13 | 0.93 / 0.01 / 0.06 | 0.72 / 0.00 / 0.28 |
| Foils | 0.03 / 0.12 / 0.82 | 0.03 / 0.14 / 0.83 | 0.03 / 0.12 / 0.86 | 0.00 / 0.00 / 1.00 | 0.05 / 0.00 / 0.95 |

Two of the eight were predicted misses against people, and both appeared: repeats are never "new", and lures called old span 0.04 to 0.10 across similarity bins against people's 0.48.

## 7. The same test at lure keep 0.59 (E53)

Protocol 1361694, predictions from saved lists in `e53_predict.json`; results in `e53.md`. 80 unseen evaluation lists per condition. All eight written predictions held.

| | People | u 0.07 intact | u 0.19 intact | u 0.07 no DG | u 0.19 no DG |
|---|---|---|---|---|---|
| Lures | 0.40 / 0.48 / 0.08 | 0.40 / 0.56 / 0.05 | 0.32 / 0.43 / 0.25 | 0.88 / 0.01 / 0.11 | 0.60 / 0.00 / 0.40 |

Repeats and foils are the same items as in E52. One prediction was a miss against people, and it appeared: at overlap 0.19 a quarter of lures are not recalled and come out "new". The rule has now predicted unseen lists at all four conditions.

## What is established, and what is not

Established at the conditions tested:
- The perforant path to CA3 at the rat's synapse count and measured potentiation gives the recorded share of lure similarity in CA3, with no fitted value.
- CA3's recurrent synapses hold a signal, readable only through the cells the DG selects, that separates a repeat from a lure.
- A rule built on recall, that signal and familiarity predicted people's totals and the direction of the DG patient's error on unseen lists.

Not established:
- Four values contradict recordings (`docs/ledger.md`): CA1 plateau probability 0.30 against 0.05 to 0.09, CA3 pattern size, repeats as exact copies, the no-CA3 arm.
- About 40 values are assumed and 10 fitted.
- CA3's inhibition is weaker than recorded and its recall spreads.
- Familiarity is computed from patients' behaviour; perirhinal cortex, which carries it, is not in the model.
- Lure answers do not grade with similarity; the per-pair similarity comes from a vision network that orders the pairs poorly.
- The patient comparison is by direction: his damage is partial and includes part of CA3, the model removes the whole DG.

## Addition, 2026-11-27: E54, partial dentate lesion

Files: `docs/e54_protocol.md` (4bb4867), `scripts/e54_chain.py`, `e54_run.py`, `e54_score.py`, `results/e54.md`, `e54_chain.json`, `e54_scores.json`, `e54_background_*`, `e54_evaluation_*`.

- Arithmetic on saved lists: the DG patient's lure answers (0.75 / 0.15 / 0.10) need the DG to choose 0.15 to 0.20 of a test item's selected CA3 cells at overlap 0.07, and 0.40 to 0.55 at overlap 0.19.
- Run, predictions first: half the granule cells removed at random, study and test. Lures 0.41 / 0.58 / 0.01 and 0.39 / 0.54 / 0.07 (intact criteria): unchanged from the intact model, as predicted. Predictions 1 and 2 held; prediction 3 held for repeats and failed for foils under the intact model's criteria (foils new 0.56, 0.48).
- Lesion status for the report: whole DG removed matches the patient in direction (lures move from "similar" to "old"); half DG removed does not match him. Named cause withdrawn after E55: the surviving granule cells make up the loss (530 fire per item against 600 intact), so mossy density and strength do not carry the effect; see `results/e55.md`.

## Addition, 2026-11-27 (later): E55 to E58

- E55 (`results/e55.md`): surviving granule cells make up a half loss; mossy density and strength do not explain E54.
- E56 (`results/e56.md`): a less sparse DG cannot give the DG patient's answers.
- Sources, graded (`docs/sources/dg_partial_loss.md`; grades added to `docs/sources/dg_loss_ca3.md`): the DG patient's printed answers 75 / 12.5 / 12.5; 15 patients with DG 16% smaller keep their "old" rate; the CA1 patient 25 / 7.8 / 67.8.
- E57 (`results/e57.md`): a graded DG lesion needs three assumed changes; one candidate setting fits at overlap 0.19, none at 0.07. Left open.
- E58 (`results/e58.md`): the CA1 lesion does not match (model: no change; patient: 42% of repeats and 68% of lures "new"). Her loss of discriminability (× 0.72, × 0.58) brackets the square root of the cells left (0.66). Named part: the recall readout, which must pass through CA1 with per-cell noise.
- Lesion status for the report: whole DG, direction matches; half DG, not matched; CA1 57%, not matched, cause named; CA3 recurrent synapses and CA3 removed, not yet tested under the current rule.
