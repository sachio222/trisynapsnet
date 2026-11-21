# E10 storage check with the cholinergic encoding state

Each of the 10240 background study drawings (seeds 0 to 9) was stored twice under the full model and under one CA3 cell type, intact and with DG's output removed at study (no mossy excitation, no mossy feedforward inhibition), at the phase G gains (`docs/e10_protocol.md`, seventh amendment). DG effect = 1 - |S_intact and S_noDG| / |S_intact| per drawing; the chance value is 1 - |S_noDG| / 3,400. Activity only: no recall state, CA1 signal or answer was read. The model has the encoding state of change 18 as revised (eighth amendment); gains from phase G for these studies. The decision compares full with ko_celltypes; ach_rec0.94 (recurrent x 0.937) is reported beside them.

| | `full` | `ko_celltypes` | `ach_rec0.94` |
|---|---|---|---|
| DG effect, mean (sd) | 0.940 (sd 0.031) | 0.943 (sd 0.031) | 0.961 (sd 0.026) |
| chance value, mean (sd) | 0.991 (sd 0.001) | 0.991 (sd 0.001) | 0.992 (sd 0.001) |
| stored cells, intact | 68.6 | 68.3 | 68.3 |
| stored cells without DG, mean (sd) | 29.3 (sd 2.6) | 31.0 (sd 2.2) | 26.6 (sd 2.7) |
| empty patterns, intact | 0 | 0 | 0 |
| empty patterns without DG | 0 | 0 | 0 |
| athorny share of stored cells, intact | 0.000 | 0.000 | 0.000 |
| athorny share of stored cells without DG | 0.000 | 0.000 | 0.000 |
| CA3 gain (phase G) | 0.8203 | 0.8281 | 1.594 |
| seconds | 312 | 310 | 310 |

Rule: the run goes ahead unchanged if the full model's DG effect (0.940) is at least half of the one-type model's (0.471). Decision: **the run goes ahead unchanged**.
