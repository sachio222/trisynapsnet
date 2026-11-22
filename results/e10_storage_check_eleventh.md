# E10 storage check, eleventh amendment

Each of the 10240 background study drawings (seeds 0 to 9) was stored twice under the full model and under one CA3 cell type, intact and with DG's output removed at study (no mossy excitation, no mossy feedforward inhibition), at the phase G gains (`docs/e10_protocol.md`, seventh amendment). DG effect = 1 - |S_intact and S_noDG| / |S_intact| per drawing; the chance value is 1 - |S_noDG| / 3,400. Activity only: no recall state, CA1 signal or answer was read. Run again at the gains of the eleventh amendment. The seventh amendment's decision line is printed below as before and sets nothing here; whether the runs start is set by the runaway and distinctness rules (results/e10_distinctness.md).

| | `full` | `ko_celltypes` |
|---|---|---|
| DG effect, mean (sd) | 0.931 (sd 0.061) | 0.893 (sd 0.057) |
| chance value, mean (sd) | 0.982 (sd 0.004) | 0.981 (sd 0.002) |
| stored cells, intact | 67.9 | 68.5 |
| stored cells without DG, mean (sd) | 59.9 (sd 14.3) | 64.3 (sd 6.0) |
| empty patterns, intact | 0 | 0 |
| empty patterns without DG | 0 | 0 |
| overlap ratio between drawings, intact | 7.06 | 8.59 |
| overlap ratio between drawings, without DG | 53.54 | 49.34 |
| athorny share of stored cells, intact | 0.036 | 0.000 |
| athorny share of stored cells without DG | 0.412 | 0.000 |
| CA3 gain (phase G) | 0.6035 | 0.6445 |
| seconds | 245 | 217 |

Rule: the run goes ahead unchanged if the full model's DG effect (0.931) is at least half of the one-type model's (0.447). Decision: **the run goes ahead unchanged**.
