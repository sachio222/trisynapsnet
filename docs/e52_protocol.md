# E52 protocol: the two-question rule, predicted on unseen lists

Written 2026-11-27, before any E52 run. E48 to E51 found a decision rule on lists the model had already run. This protocol fixes the rule, its criteria and its predicted numbers, then scores lists no experiment has used.

## Model

E47's model unchanged: 3,750 perforant synapses per CA3 cell, perforant potentiation x1.567, recurrent x1.78, mossy input at recall x0.2. Conditions u0.07_T0.68 and u0.19_T0.68 (the two conditions E49 and E50 computed). Arms: intact and no DG.

## Rule (fixed)

Per test item: B is the largest overlap of CA3's final state with any stored pattern. Support is the share of connected recurrent pairs that are potentiated among the 68 CA3 cells the item's mossy input selects (E49); in the no-DG arm, among the 68 cells with the largest perforant input.

- Recalled if B > n. Not recalled: "new".
- Recalled and (support > s or familiarity > c): "old". Otherwise "similar".

Familiarity is not simulated; its probability is computed. Foils N(0,1), repeats N(1.42,1) (Kirwan and colleagues 2012). Lures, two declared rules, both scored:
- proportional: N(0.68 x keep / mean keep, 1), the rule used since E38;
- line: N(2.31 x (keep - 0.38), 1), through the recorded repeat and mean-lure strengths (E51).

Familiarity is taken as independent of recall. This is assumed.

## Criteria (set on background lists only)

Background split, seeds 0 and 1 (16 lists per condition), intact arm:
- n: the level of B that 0.148 of foils exceed (people: foils called old or similar, of answered trials).
- c = 0.904: so that recalled foils are called old at people's rate (0.026 / 0.142).
- s: the level of support that 0.584 of repeats exceed (the DG agreement repeats need, E50).

No lure answer is used. The same three values are applied to both arms and to the evaluation lists.

## Evaluation

Evaluation split, seeds 400 to 409 (80 lists per condition), never used before. One list first as a check that the run completes; stop if support is undefined or any list fails.

## Predictions (from E50's arithmetic on 8 seen lists)

Shares of each item type, old / similar / new.

1. Intact, lures old: 0.33 to 0.46 in both conditions (people 0.40).
2. Intact, lures similar: 0.45 to 0.63 (people 0.48).
3. Intact, foils: old at most 0.05, new 0.82 to 0.90 (people 0.03, 0.82).
4. Intact, repeats: old 0.84 to 0.90, new at most 0.02. This is a predicted miss against people (0.81, 0.04), because repeats are exact copies.
5. No DG, lures: similar at most 0.03; old at least 0.60. Direction of the DG patient (Baker and colleagues 2016).
6. No DG, repeats old at least 0.85; foils new at least 0.85.
7. Lures called old by similarity bin, intact: the range from bin 1 to bin 5 is at most 0.12 under both familiarity rules. This is a predicted miss against people (range 0.48), because the lists' per-pair similarity orders the bins poorly (E51).
8. The two familiarity rules give lure totals within 0.03 of each other.

Predictions 4 and 7 are faults the run is expected to confirm, not fix.

## What the result will and will not show

If 1 to 3, 5 and 6 hold, the rule found post hoc predicts unseen lists at the two conditions tested. It will not show the rule is how people decide, that the model matches at lure keep 0.59, or anything about the contradicted values in `docs/ledger.md`.
