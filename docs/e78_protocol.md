# E78 protocol: recall from silence with the recall gain fitted on recall itself (F17, fifth link)

Written 2026-11-27, before any E78 list is run. Method: backward chain. A check of one link; S47 stays the reference model.

## Arithmetic first

1. **E77.** Recall from silence selects stored cells more precisely (0.62 and 0.55 of joined cells are stored, against 0.45 and 0.38 from the S47 start), but only 42 and 45 cells join against a stored pattern of 68, so exact copies recall 0.38 and 0.36 (`results/e77.md`).
2. **The recall gain was never fitted on recall.** `e47_run.cmd_gains` fits it with `set_gain`, which calibrates study's dynamics (from silence, on study drawings, with unpotentiated perforant synapses) at recall-strength mossy input to the target count (`fd.target_count`, 68 cells). Recall itself uses potentiated perforant and recurrent synapses and, in S47, starts from the perforant-only steady state. The fitted gain (1.83) therefore matches neither recall start. This is a fitted value whose target is the recorded share of CA3 cells active per event, so refitting it to that target on recall itself solves it backwards from the recording, not from behaviour.
3. **Expected recall at 68 cells.** From E75's captures, the silence-weighted ranking (perforant 0.33, mossy 0.86, single mossy 0.33, feedforward inhibition 0.30) at k equal to the stored size recalls 0.53 (overlap 0.07) and 0.52 (overlap 0.19) of an exact copy's pattern (E77 protocol, arithmetic 2). At the counts E77 observed, the same ranking predicted the dynamics within 0.04.
4. **Direction of the gain.** Fewer cells join from silence at 1.83, so the gain that brings 68 cells is lower.

## The check

One background list per overlap level (seed 0, list 0), S47, intact arm, recall started from silence as in E77. The recall-window dynamics call of each block is captured with its arguments; the in-force inhibition gain is then multiplied by m and the window rerun from silence for each m, bisecting m until the mean joined count over all test items of the list is 68 (within 1). Fitting uses all items, not only repeats, and counts only cells, never recall of stored patterns. At the fitted m, for repeats: exact copies' overlap with the stored pattern, cells joined, share of joined cells that are stored.

## Predictions

1. m is below 1.
2. Exact copies recall 0.53 ± 0.05 at overlap 0.07 and 0.52 ± 0.05 at overlap 0.19.
3. Of the joined cells, 0.50 or more are stored cells at both levels (S47 start: 0.45, 0.38).

Reading: if 2 and 3 hold, the recall start and an unfitted recall gain together cost about 0.12 of every exact copy, and recall from silence with a gain fitted on recall reaches about what the input carries. The start state still changes in the model only after the recorded timing of perforant and dentate input to CA3 is read in full text. If recall stays near 0.41 at 68 cells, the ranking proxy fails at higher counts, and the per-step trace is next.
