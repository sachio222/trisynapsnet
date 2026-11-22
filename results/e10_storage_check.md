# E10 storage check

Each of the 10240 background study drawings (seeds 0 to 9) was stored twice under the full model and under one CA3 cell type, intact and with DG's output removed at study (no mossy excitation, no mossy feedforward inhibition), at the phase G gains (`docs/e10_protocol.md`, seventh amendment). DG effect = 1 - |S_intact and S_noDG| / |S_intact| per drawing; the chance value is 1 - |S_noDG| / 3,400. Activity only: no recall state, CA1 signal or answer was read.

| | `full` | `ko_celltypes` |
|---|---|---|
| DG effect, mean (sd) | 0.291 (sd 0.200) | 0.910 (sd 0.049) |
| chance value, mean (sd) | 0.980 (sd 0.001) | 0.998 (sd 0.001) |
| stored cells, intact | 67.7 | 68.3 |
| stored cells without DG, mean (sd) | 67.2 (sd 3.5) | 8.4 (sd 3.8) |
| empty patterns, intact | 0 | 4 |
| empty patterns without DG | 0 | 181 |
| athorny share of stored cells, intact | 1.000 | 0.000 |
| athorny share of stored cells without DG | 1.000 | 0.000 |
| CA3 gain (phase G) | 1.242 | 1.508 |
| seconds | 349 | 451 |

Rule: the run goes ahead unchanged if the full model's DG effect (0.291) is at least half of the one-type model's (0.455). Decision: **acetylcholine's encoding effects are researched before launch**.

The intact studies give phase G's mean pattern sizes (mean cells equal to `results/e10_gains.json`; only the means were compared). Two processes ran at once; peak resident memory 6.22 GB (`full`) and 6.58 GB (`ko_celltypes`), above the 6 GB set for the runs, which this check did not enforce.
