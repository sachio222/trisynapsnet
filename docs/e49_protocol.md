# E49 protocol: can CA3 read "same picture" from the cells the dentate gyrus drives?

Written 2026-11-26, before the run. A check of one link (Link D in `results/e48.md`), not a test against behaviour.

## Question

E48's rule calls a recalled item "similar" when the dentate gyrus (DG) disagrees with the stored memory. E48 scored that with the known source of each item. The circuit has no such label. This run measures a quantity the circuit holds: among the CA3 cells the test item's mossy input selects, the share of connected recurrent pairs that are potentiated.

## Measure

For each test item, A is the set of CA3 cells its mossy input selects (`study.dg_pattern`, 68 cells). Support = potentiated connected pairs inside A / connected pairs inside A. Also logged: f, the share of A inside the stored pattern of the item's source. Without DG, A is the 68 cells with the largest perforant input, logged as a comparison.

## Setting

E47's model unchanged (3,750 perforant synapses, potentiation x1.567, recurrent x1.78). Conditions u0.07_T0.68 and u0.19_T0.68, evaluation seed 300, lists 0 to 3 each (8 lists). Arms intact and no DG. One list first; stop if support is undefined (no connected pairs in A).

## Predictions (arithmetic on saved E47 lists)

Inputs: potentiated share inside a stored pattern q = 0.37; potentiated share of all connected pairs 0.018; a lure's DG cells shared with its source 0.42 (u 0.07) and 0.47 (u 0.19). Support is about q f² + 0.018.

1. Repeats: 0.30 to 0.40 (f near 1).
2. Lures: 0.05 to 0.15 (f 0.4 to 0.6).
3. Foils: 0.01 to 0.04.
4. Repeats and lures separate: fewer than 5% of lures above the 5th percentile of repeats.
5. Without DG, on the perforant-selected cells, lures lie closer to repeats: the lure-to-repeat ratio of mean support is higher than in the intact arm.

If 1 to 4 hold, the circuit can supply the signal E48's rule needs. If 4 fails, the rule has no circuit basis in this model and Link D is the part to fix.
