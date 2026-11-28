# E75 protocol: do the recall dynamics choose cells by input relative to each cell's rheobase? (F17, second link)

Written 2026-11-27, before any E75 list is run. Method: backward chain.

## Arithmetic first

1. **What E74 left.** Each joined cell sends about 1.6 spikes, no athorny cell joins, and static competition at that output keeps 0.54 and 0.49 of an exact copy's pattern against the dynamics' 0.41 and 0.39. Only 0.61 to 0.64 of the joined cells are among the 68 cells the feedforward input drives most (`results/e74.md`). Recurrent input moves static recall by only 0.08 between u 0 and u 1.6, so the reordering comes mostly from how feedforward input becomes firing.
2. **The two rankings.** Static competition ranks input minus rheobase. The dynamics fire a cell at 10 Hz × ln(net input / rheobase), so whether a cell reaches one spike in the window depends on its input divided by its own rheobase.
3. **Rheobase varies widely.** Thorny rheobase is log-normal with log-sd 0.73 (interquartile range 150 to 400 pA, Linaro, Levy and Hunt 2022, S1 Table; grade B: slice whole-cell, used in vivo; the model's range check, Watson and colleagues 2025, gives 0.56). If input varies across cells with a coefficient of variation c, the log of input over rheobase has variance about c² + 0.53, and rheobase carries a share 0.53 / (c² + 0.53) of the ranking: 0.85 at c 0.3, 0.57 at c 0.6. The check measures c.
4. **Pooled inhibition enters as a shift.** Net input is input minus a current h that is the same for every thorny cell in a row, so the dynamics' ranking is (input − h) / rheobase for some h of each row. h 0 is the pure ratio; a large negative h ranks by input alone, the static rule.

## The check

One background list per overlap level (seed 0, list 0), state S47, intact arm, recall only; nothing in the model changes. The hook of E74 is reused, and the captured tensors (feedforward input parts, rheobase, cell types, joined cells, spikes, stored patterns, item types and sources, recurrent weights) are saved locally so later links need only arithmetic. From them, for thorny cells:

1. c, the coefficient of variation of feedforward input across cells per item.
2. For h on a grid, overlap of the joined cells with the top k cells by (input − h) / rheobase, k the item's joined count; the best h and its overlap. Also h 0 and the input-only ranking.
3. Exact copies' overlap with their stored pattern for the best-h set.

## Predictions

1. The best (input − h) / rheobase ranking agrees with the joined cells at 0.85 or more at both levels (input alone: 0.61 to 0.64).
2. Its exact-copy overlap lies within 0.05 of the dynamics (0.41, 0.39).
3. c is 0.6 or less, so rheobase carries more than half the ranking.

Reading: if 1 and 2 hold, the dynamics select by input relative to rheobase, the static checks of E66 and E72 used a different ranking from the model's own rule, and the next link is offline: static competition under the ratio rule, then how much of the recorded rheobase spread recall can carry. If agreement stays below 0.75, membrane time, the join rule or adaptation is the next candidate.

## Addition, 2026-11-27, after the run

The written grid of h (−50 to 0.9 times each item's median input) put the best agreement at its top edge (0.9). The grid was extended to 0.9 to 2.0 from the saved captures, with nothing rerun (`scripts/offline/e75_grid.py`). The predictions are scored on the extended grid.
