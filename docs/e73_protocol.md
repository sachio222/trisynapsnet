# E73 protocol: top-edge binding in the model's own dynamics (F5, first check)

Written 2026-11-27, before any E73 list is run. Method: backward chain.

## Arithmetic first

1. **Inhibition is not short of cells.** In the model's dynamics (state S47, node panel N47) 64 to 70 CA3 cells fire at the end of the recall window, about the 68 that static competition allows. So the gap between static and dynamic recall is not the number of cells inhibition lets through.
2. **The dynamics lose about 30% against static competition.** With the model's own potentiated record, an exact copy recalls 0.58 (overlap 0.07) and 0.52 (overlap 0.19) of its pattern in static competition (E72) and 0.41 and 0.38 in the dynamics (N47): ratios 0.70 and 0.73.
3. **Top-edge binding changes mean recurrent strength by about 1.6%** (potentiated share of all connected pairs 0.018 to about 0.039, each worth × 0.78 more). E42 found that under pooled inhibition recall follows mean recurrent strength and ignores which pairs are potentiated. If that holds here, nothing changes.

## The check

One background list per overlap level (seed 0, list 0), intact arm. At recall only, the recurrent weights are replaced by a record rebuilt at the top ends of the recorded range (plateau probability 0.09, f 0.737: 27 spikes at 2.13% per spike; `results/e72.md`). Study is unchanged (the stored patterns were formed with the model's own record), gains unchanged. This checks whether the dynamics use better binding at all before anything else is changed; a full test would also change study.

## Predictions

1. Cells firing at the end of the window stay within 10 of the model's (64 at overlap 0.07, 70 at 0.19): the change does not ignite the network.
2. Exact copies' overlap with their stored pattern lies between 0.41 (no change, E42's result) and 0.83 (static); if the dynamics keep their 0.70 ratio to static, about 0.58 at overlap 0.07 and 0.50 at 0.19.
3. Foils' retrieval strength B stays within 0.03 of the model's (0.14, 0.17).

Reading: overlap below 0.45 means the dynamics ignore binding as in E42, and the competition rule is the next link. Overlap of 0.55 or more means binding acts in the dynamics, and the full test (study and recall at the recorded ends, gains refitted) follows.
