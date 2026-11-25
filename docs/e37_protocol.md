# E37 protocol: the hippocampus with one fitted value, potentiation of entorhinal-to-CA3 synapses after a plateau, tested on people's lure answers

Written 2026-11-25, after E36's arithmetic and two-list looks (`results/e36_solve.md`, `results/e36_quick_scores.json`) and before any list named below is run.

## Question

E36 worked backwards from one recording: hippocampal units keep 0.72 to 1.23 of the lure similarity that inferior temporal units keep (Jannuzi and colleagues 2026). The model's CA3 kept 0.16 to 0.48. Arithmetic on CA3's own inputs gave the change that closes it: with the dentate drive at recall cut to 20% (the largest recorded cut with recall intact; Madroñal and colleagues 2016), entorhinal-to-CA3 synapses that potentiate must strengthen about threefold, where the model had × 1.567. On two probe lists this gave lure answers old 0.38, similar 0.55, new 0.08 with familiarity gated by the hippocampus, against people's 0.40, 0.48, 0.08. Does that hold on the evaluation lists, in all four input conditions, with the other scores and the lesion arms?

## Status of every part changed since E34

| Part | Value | Status |
|---|---|---|
| Lure keep across pairs | each MST pair keeps its ResNet-50 rank; keep = mean T × (1 + 0.197 z) | measured spread (monkey 2's thirds, Jannuzi 2026 via E25; a lower bound); replaces E34's floored ResNet spread, which made 27% to 30% of lures unrelated |
| Dentate drive at recall | × 0.2 | measured end (Madroñal 2016), run in E13 and E35 |
| Potentiation of entorhinal-to-CA3 synapses after a plateau | × 3 | **fitted** to the recorded keep ratio (not to behaviour). Size recorded for plateau-driven potentiation elsewhere: × 3.1 to × 3.3 at Schaffer synapses in CA1 after five pairings, × 2.3 to × 2.7 at perforant synapses onto CA1, about × 2 at single spines after one pairing (`docs/sources/plateau_potentiation.md`). Never measured at this synapse; Li and colleagues 2024 expect the entorhinal change in CA3 to be "relatively small" |
| Recurrent potentiation | × 1.78 | unchanged (measured, spike pairing) |
| Decision | familiarity can call an item old only if the hippocampal signal passes the "new" threshold | **assumed** rule; its one criterion is set by people's foil answers, not lures |
| Familiarity strength | repeats 1.42, lures 0.68 × keep / mean keep, foil sd 1, independent of the hippocampal signal | measured in hippocampal patients (Kirwan and colleagues 2012); so the no-hippocampus arm matches patients by construction |

Everything else is E34's: E10's `cand_p0.30`, synthetic entorhinal codes with share 0.0621, unrelated overlap 0.07 and 0.19, mean lure keep 0.29 and 0.41, DG gain from E34.

## Runs

- Gains: CA3 study and recall gains set again for the variant on background seeds 0 to 3, list 0, per unrelated overlap (as E35 and E36).
- Background: seeds 0 to 4, 8 lists each (thresholds only). Evaluation: seeds 300 to 309, 8 lists each, 80 lists per condition. Arms: intact, no recurrent synapses, no CA3, no DG, 57% of CA1 removed.
- Thresholds on the hippocampal signal R1 from background repeats and foils (p(old | repeat) 0.812, p(new | foil) 0.820), as E34. Familiarity criterion from background foils so that 2.6% of foils are called old. Familiarity is drawn 20 times per item set and rates are averaged.
- Lesion arms are scored with the intact thresholds and criterion, and with their own.

## Predictions

1. **Main condition (u 0.07, T 0.41), with gated familiarity:** lures old 0.33 to 0.43, similar 0.45 to 0.60, new at most 0.15; LDI 0.25 to 0.40. REC 0.80 to 0.92, above people's 0.786 (the gate adds familiarity-driven old answers to repeats). Foils old 0.02 to 0.06.
2. **T 0.29 at u 0.07:** lures new 0.20 to 0.35, so lures old below people's (0.25 to 0.35).
3. **u 0.19, both T:** not matched: lures new above 0.40. The arithmetic needs × 5 or more there, and × 5 broke recall on the two-list look.
4. **CA3 keep ratio** inside 0.72 to 1.23 at u 0.07 (the fitted target; a check that the fit carried over, not an independent test).
5. **Independent of the fit, main condition:** (a) 1 − p(old | lure) rises from bin 1 to bin 5, as people's does (0.34 to 0.82; Stark and colleagues 2013, Figure 3C); expected weaker, a rise of 0.05 to 0.25, because the bins are only weakly ordered in the input. (b) Without DG at intact thresholds, repeats are still called old (REC within 0.15 of intact), unlike E34 where REC fell to 0.005: recall now runs through the entorhinal input. (c) Without CA3, lures called "similar" fall by at least half, unlike E34 where LDI rose: CA3 now carries the lure's link to its source.
6. **Whole hippocampus removed** (familiarity alone, own criteria): patients' pattern by construction; reported, not counted.

## Stop rules

- S1: after evaluation seed 300 (8 lists) in the main condition, if lures new is above 0.20 or lures old below 0.25 with gated familiarity, stop the remaining seeds and report that the two-list match did not hold.
- S2: if a gain is not reached for the variant at u 0.19, that end is reported as not run.
- S3: nothing is changed after seeing evaluation lists. Any further value is a new protocol.

## Limits declared now

- One value is fitted, and one decision rule is assumed. The match to people is a test of both together.
- Familiarity is not a module here: it is drawn at patients' measured strength. A module that produces that strength from recorded cortex is not in hand (E22 to E30).
- The entorhinal unrelated overlap decides the outcome; the two ends are both recorded (0.07 and 0.19, cells that project to CA3).
- Repeats are exact copies of the studied code.
