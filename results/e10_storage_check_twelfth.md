# E10 storage check, twelfth amendment

Each of the 10240 background study drawings (seeds 0 to 9) was stored twice under the full model and under one CA3 cell type, intact and with DG's output removed at study (no mossy excitation, no mossy feedforward inhibition), at the phase G gains (`docs/e10_protocol.md`, seventh amendment). DG effect = 1 - |S_intact and S_noDG| / |S_intact| per drawing; the chance value is 1 - |S_noDG| / 3,400. Activity only: no recall state, CA1 signal or answer was read. full and ko_celltypes are the eleventh amendment's runs, unchanged; pp0 is this one. The seventh amendment's decision line compares full with one cell type as before and sets nothing here.

| | `full` | `ko_celltypes` | `pp0` |
|---|---|---|---|
| DG effect, mean (sd) | 0.931 (sd 0.061) | 0.893 (sd 0.057) | 0.695 (sd 0.204) |
| chance value, mean (sd) | 0.982 (sd 0.004) | 0.981 (sd 0.002) | 0.979 (sd 0.003) |
| stored cells, intact | 67.9 | 68.5 | 67.9 |
| stored cells without DG, mean (sd) | 59.9 (sd 14.3) | 64.3 (sd 6.0) | 72.9 (sd 8.5) |
| empty patterns, intact | 0 | 0 | 0 |
| empty patterns without DG | 0 | 0 | 0 |
| overlap ratio between drawings, intact | 7.06 | 8.59 | 20.65 |
| overlap ratio between drawings, without DG | 53.54 | 49.34 | 44.64 |
| athorny share of stored cells, intact | 0.036 | 0.000 | 0.554 |
| athorny share of stored cells without DG | 0.412 | 0.000 | 0.962 |
| CA3 gain (phase G) | 0.6035 | 0.6445 | 0.5527 |
| seconds | 245 | 217 | 239 |

Rule: the run goes ahead unchanged if the full model's DG effect (0.931) is at least half of the one-type model's (0.447). Decision: **the run goes ahead unchanged**.
