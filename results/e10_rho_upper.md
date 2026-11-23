# E10 twenty-first amendment: cortical feedforward inhibition at ρ 2.7

The cell is the nineteenth amendment's (perforant time to peak 10.48 ms, in-vivo distance to threshold 2.87 ± 1.29 mV per event, athorny × 0.40). Its single-cell checks (`results/e10_spiking2_cell.md`): check 1 (Vyleta, network mossy weights) passed; check 1 as the seventeenth amendment wrote it failed; check 2 (Zucca, fitted to the same points) passed. Every row below was run with these outcomes.

Gains on background seeds 0 to 3; stored patterns on list 0 of seeds 110 to 119; recall on seeds 110 to 114 (64 cues each), with dentate input off and the gain set again on seeds 110 and 111. Entorhinal share kept 0.36. Cortical feedforward inhibition ρ 2.7, × 0.68 at recall (the twentieth amendment used 0.85). E is the expected number of active mossy inputs per thorny cell per event, 0.01 and 0.34 (the recorded range); 0.02 would let 2% of cells fire (`results/diagnostics_20261123/backward_mossy.json`) and is not a run point. Target 68 cells per pattern. Chance for the best match is 1/128. CA3 activity only; no score.

| active mossy inputs per thorny cell per event (E) | plateau share | entorhinal similarity | cells stored per drawing | study gain (reached) | recall gain (reached) | overlap (first, last) | distinct | DG off, gain reset: best match, whole | 75% cue | 50% cue | own pattern returned, 75% cue | other patterns | no learning, best match | DG off, recall gain: best match, whole (cells) | same cells DG on and off, whole | DG on: best match, whole (cells) | 50% cue: learned (none) | active after cue, DG on | inputs per event, study (test) | events with no granule cell firing, study (test) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.09 | 0.05 | 65.2 | 0.9844 (no) | 3.688 (no) | 1.17 (1.21, 1.25) | pass | 4% | 4% | 2% | 9% | 7% | 2% | 5% (10) | 30% | 4% (421) | 2% (2%) | 57% | 0.010 (0.010) | 38% (36%) | 483 |

## Not run (stop rule)

- E 0.34, plateau share 0.09: the probe's whole-cue recall state with dentate input on stays at or above 324 cells at every gain (results/diagnostics_20261123/rho_probe_2.7_E0.34*.txt).

## Beside it: the twentieth amendment's point at ρ 0.85 (seeds 90 to 99)

ρ 0.85, E 0.01, plateau share 0.09: 87.2 cells stored per drawing (gain 16384); distinctness ratio 2.97; whole-cue recall state 655 cells with dentate input on and 753 off; best match with dentate input off and the gain set again 9% against 10% with no potentiation (`results/e10_dentate_event.json`).
