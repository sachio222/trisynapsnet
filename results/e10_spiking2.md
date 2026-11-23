# E10 nineteenth amendment: the spiking CA3 cell in the network

Single-cell checks (`results/e10_spiking2_cell.md`): check 1 (Vyleta, slice end, each cell one connection from the network's mossy weights) passed; check 1 as the seventeenth amendment wrote it (every cell 9.6 mV) failed; check 2 (Zucca, the in-vivo distance, fitted to the same points) passed. Every row below was run with these outcomes.

Gains on background seeds 0 to 3; stored patterns on list 0 of seeds 80 to 89; recall on seeds 80 to 84 (64 cues each), with dentate input off and the gain set again on seeds 80 and 81. Plateau rule, cortical feedforward inhibition (ρ 0.85, × 0.68 at recall) and dentate input 9.6 mV with the burst ratios as the fifteenth amendment; refractory 4 ms, AHP decay 84.93 ms. Time to peak 0 is the seventeenth amendment's onset (control for the inferred cause). Recorded plateau shares bearing on p: 0.05 to 0.09. Chance for the best match is 1/128. CA3 activity only; no score.

| time to peak (ms) | plateau share | entorhinal similarity | distance draw | athorny factor | cells stored (study gain) | gains reached | overlap (first, last) | distinct | DG off, gain reset: best match, whole | 75% cue | 50% cue | own pattern returned, 75% cue | other patterns | no learning, best match | DG off, recall gain: best match, whole (cells) | same cells DG on and off, whole | cells spiking in step 1, DG on | DG on: best match, whole | 50% cue: learned (none) | active after cue, DG on | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10.48 | 0.09 | 0.05 | per event | 0.4 | 2508.3 | no | 1.30 (1.29, 1.31) | pass | 21% | 20% | 12% | 15% | 15% | 3% | 21% (863) | 0% | 0.0 | 8% | 22% (15%) | 0% | 2280 |

## Point 0: every reading

Study gain 16384 (2508.3 cells per drawing, target 68, reached: False); recall gain 16384 (3018.9 cells, reached: False); entorhinal similarity 0.049; distinctness ratio 1.30 (first 32 drawings 1.29, last 32 1.31; 2514.4 cells per pattern). 2280 s, of which 2019 s the two gain searches and distinctness; peak memory 6.27 GB.

Rows: learned or no potentiation (none); dentate input on (intact), off at the recall gain (no_dg), off with the gain set again (no_dg_reset, seeds 80 and 81); share of the cue's active entorhinal units kept. *same*: share of cues whose final state with dentate input off equals the one with it on at the recall gain. *first*: cells spiking in the first step (with a rising input, the perforant input is 0 in that step, so this reading is 0 by construction).

| row | lists | cells | own pattern returned | other patterns | best match | active after cue | same | first | gain |
|---|---|---|---|---|---|---|---|---|---|
| learned, intact, 0.5 | 5 | 2520.2 | 94.8% | 94.4% | 22.5% | 0.0% |  | 0.0 |  |
| learned, intact, 0.75 | 5 | 2646.0 | 97.5% | 96.8% | 5.0% | 0.0% |  | 0.0 |  |
| learned, intact, 1.0 | 5 | 2748.3 | 99.8% | 98.1% | 7.8% | 0.0% |  | 0.0 |  |
| learned, no_dg_reset, 0.5 | 2 | 256.3 | 7.4% | 7.2% | 11.7% | 0.0% |  | 0.0 | 64 |
| learned, no_dg_reset, 0.75 | 2 | 513.9 | 15.0% | 14.8% | 20.3% | 0.0% |  | 0.0 | 64 |
| learned, no_dg_reset, 1.0 | 2 | 854.5 | 25.4% | 25.1% | 21.1% | 0.0% |  | 0.0 | 64 |
| learned, no_dg, 0.5 | 5 | 257.4 | 7.4% | 7.3% | 11.6% | 0.0% | 0.0% | 0.0 |  |
| learned, no_dg, 0.75 | 5 | 518.2 | 15.2% | 14.9% | 19.4% | 0.0% | 0.0% | 0.0 |  |
| learned, no_dg, 1.0 | 5 | 862.9 | 25.8% | 25.5% | 20.6% | 0.0% | 0.0% | 0.0 |  |
| none, intact, 0.5 | 5 | 2582.6 | 94.3% | 94.0% | 14.7% | 0.0% |  | 0.0 |  |
| none, intact, 0.75 | 5 | 2788.5 | 97.2% | 96.5% | 4.4% | 0.0% |  | 0.0 |  |
| none, intact, 1.0 | 5 | 2965.2 | 99.8% | 97.9% | 5.3% | 0.0% |  | 0.0 |  |
| none, no_dg_reset, 0.5 | 2 | 226.2 | 3.4% | 3.3% | 5.5% | 0.0% |  | 0.0 | 64 |
| none, no_dg_reset, 0.75 | 2 | 444.7 | 6.5% | 6.4% | 4.7% | 0.0% |  | 0.0 | 64 |
| none, no_dg_reset, 1.0 | 2 | 695.1 | 10.8% | 10.6% | 3.1% | 0.0% |  | 0.0 | 64 |
| none, no_dg, 0.5 | 5 | 228.0 | 3.4% | 3.3% | 5.3% | 0.0% | 0.0% | 0.0 |  |
| none, no_dg, 0.75 | 5 | 448.2 | 6.6% | 6.4% | 6.2% | 0.0% | 0.0% | 0.0 |  |
| none, no_dg, 1.0 | 5 | 701.3 | 10.9% | 10.7% | 5.6% | 0.0% | 0.0% | 0.0 |  |

With dentate input off, the gain set again cannot bring the active cells up to the dentate-on count (2,748): the bisection ends at gain 64, where about 854 cells fire, so the reset rows are close to the recall-gain rows.

## Points planned and not run

The network run was stopped after point 0 (protocol, nineteenth amendment, dated paragraph of 2026-11-23): at this distance to threshold no study gain holds patterns near 68 cells, and each further point would spend most of its time on gain searches that run to the cap. Not run:

- point 1: time to peak 10.48 ms, plateau share 0.09, entorhinal share kept 1.0, distance per event, athorny × 0.4
- point 2: time to peak 10.48 ms, plateau share 0.3, entorhinal share kept 0.36, distance per event, athorny × 0.4
- point 3: time to peak 10.48 ms, plateau share 0.3, entorhinal share kept 1.0, distance per event, athorny × 0.4
- point 4: time to peak 23.85 ms, plateau share 0.09, entorhinal share kept 0.36, distance per event, athorny × 0.4
- point 5: time to peak 23.85 ms, plateau share 0.09, entorhinal share kept 1.0, distance per event, athorny × 0.4
- point 6: time to peak 23.85 ms, plateau share 0.3, entorhinal share kept 0.36, distance per event, athorny × 0.4
- point 7: time to peak 23.85 ms, plateau share 0.3, entorhinal share kept 1.0, distance per event, athorny × 0.4
- point 8: time to peak 0 (on in full), plateau share 0.3, entorhinal share kept 0.36, distance per event, athorny × 0.4
- point 9: time to peak 10.48 ms, plateau share 0.3, entorhinal share kept 0.36, distance per cell, athorny × 0.4
- point 10: time to peak 10.48 ms, plateau share 0.3, entorhinal share kept 0.36, distance per event, athorny × 1.0
