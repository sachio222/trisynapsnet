# E10 twentieth amendment: active mossy inputs per CA3 cell per event from recordings

The cell is the nineteenth amendment's (perforant time to peak 10.48 ms, in-vivo distance to threshold 2.87 ± 1.29 mV per event, athorny × 0.40). Its single-cell checks (`results/e10_spiking2_cell.md`): check 1 (Vyleta, network mossy weights) passed; check 1 as the seventeenth amendment wrote it failed; check 2 (Zucca, fitted to the same points) passed. Every row below was run with these outcomes.

Gains on background seeds 0 to 3; stored patterns on list 0 of seeds 90 to 99; recall on seeds 90 to 94 (64 cues each), with dentate input off and the gain set again on seeds 90 and 91. Entorhinal share kept 0.36. E is the expected number of active mossy inputs per thorny cell per event, 0.01 and 0.34 (the recorded range); 0.02 would let 2% of cells fire (`results/diagnostics_20261123/backward_mossy.json`) and is not a run point. Target 68 cells per pattern. Chance for the best match is 1/128. CA3 activity only; no score.

| active mossy inputs per thorny cell per event (E) | plateau share | entorhinal similarity | cells stored per drawing | study gain (reached) | recall gain (reached) | overlap (first, last) | distinct | DG off, gain reset: best match, whole | 75% cue | 50% cue | own pattern returned, 75% cue | other patterns | no learning, best match | DG off, recall gain: best match, whole (cells) | same cells DG on and off, whole | DG on: best match, whole (cells) | 50% cue: learned (none) | active after cue, DG on | inputs per event, study (test) | events with no granule cell firing, study (test) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.09 | 0.05 | 87.2 | 1.638e+04 (no) | 1.638e+04 (no) | 2.97 (2.35, 3.60) | pass | 9% | 13% | 16% | 56% | 38% | 10% | 6% (753) | 36% | 5% (655) | 12% (12%) | 0% | 0.010 (0.010) | 35% (36%) | 620 |
| 0.01 | 0.3 | 0.05 | 112.3 | 1.638e+04 (no) | 1.638e+04 (no) | 3.91 (2.86, 4.54) | pass | 5% | 6% | 13% | 70% | 52% | 9% | 3% (816) | 36% | 3% (720) | 10% (13%) | 0% | 0.010 (0.010) | 35% (36%) | 621 |
| 0.34 | 0.09 | 0.05 | 493.3 | 1.638e+04 (no) | 1.638e+04 (no) | 1.16 (1.14, 1.18) | pass | 12% | 33% | 35% | 16% | 12% | 4% | 12% (771) | 0% | 1% (1152) | 9% (8%) | 0% | 0.341 (0.342) | 0% (0%) | 738 |
| 0.34 | 0.3 | 0.05 | 495.5 | 1.638e+04 (no) | 1.638e+04 (no) | 1.18 (1.16, 1.20) | pass | 13% | 41% | 53% | 20% | 14% | 4% | 12% (842) | 0% | 1% (1178) | 11% (7%) | 0% | 0.341 (0.342) | 0% (0%) | 757 |

## Every reading of every point

Rows: learned or no potentiation (none); dentate input on (intact), off at the recall gain (no_dg), off with the gain set again (no_dg_reset, seeds 90 and 91); share of the cue's active entorhinal units kept. *same*: share of cues whose final state with dentate input off equals the one with it on at the recall gain. *first*: cells spiking in the first step, 0 by construction with a rising perforant input except where a distance was drawn as exactly 0 (see the protocol's correction).

### E 0.01, plateau share 0.09

Study gain 16384 (87.2 cells per drawing, reached: False); recall gain 16384 (754.0 cells, reached: False); entorhinal similarity 0.049; distinctness ratio 2.97 (first 32 drawings 2.35, last 32 3.60; 86.1 cells per pattern on the stored lists). Active mossy inputs per thorny cell per event: 0.0095 at study (15 list passes), 0.0097 at recall (5 lists); events with no granule cell firing: 35.5% and 36.0%. 620 s (499 s for gains and distinctness).

| row | lists | cells | own pattern returned | other patterns | best match | active after cue | same | first | gain |
|---|---|---|---|---|---|---|---|---|---|
| learned, intact, 0.5 | 5 | 242.0 | 33.6% | 20.3% | 12.5% | 0.0% |  | 0.000 |  |
| learned, intact, 0.75 | 5 | 436.1 | 53.4% | 36.1% | 9.4% | 0.0% |  | 0.003 |  |
| learned, intact, 1.0 | 5 | 654.9 | 66.4% | 50.0% | 5.0% | 0.0% |  | 0.000 |  |
| learned, no_dg_reset, 0.5 | 2 | 280.6 | 35.7% | 21.6% | 15.6% | 0.0% |  | 0.000 | 16320 |
| learned, no_dg_reset, 0.75 | 2 | 523.0 | 56.2% | 38.3% | 13.3% | 0.0% |  | 0.000 | 16320 |
| learned, no_dg_reset, 1.0 | 2 | 777.6 | 69.4% | 52.8% | 8.6% | 0.0% |  | 0.000 | 16320 |
| learned, no_dg, 0.5 | 5 | 269.9 | 34.2% | 20.7% | 13.1% | 0.0% | 41.2% | 0.000 |  |
| learned, no_dg, 0.75 | 5 | 504.9 | 54.6% | 36.9% | 10.3% | 0.0% | 30.6% | 0.003 |  |
| learned, no_dg, 1.0 | 5 | 753.2 | 68.2% | 51.1% | 5.6% | 0.0% | 36.2% | 0.000 |  |
| none, intact, 0.5 | 5 | 191.4 | 20.7% | 13.4% | 11.9% | 0.0% |  | 0.000 |  |
| none, intact, 0.75 | 5 | 361.6 | 39.1% | 26.2% | 12.2% | 0.0% |  | 0.003 |  |
| none, intact, 1.0 | 5 | 579.7 | 55.7% | 40.0% | 6.6% | 0.0% |  | 0.000 |  |
| none, no_dg_reset, 0.5 | 2 | 228.3 | 22.5% | 14.3% | 10.9% | 0.0% |  | 0.000 | 16320 |
| none, no_dg_reset, 0.75 | 2 | 447.9 | 41.6% | 28.0% | 15.6% | 0.0% |  | 0.000 | 16320 |
| none, no_dg_reset, 1.0 | 2 | 703.3 | 58.8% | 42.7% | 10.2% | 0.0% |  | 0.000 | 16320 |
| none, no_dg, 0.5 | 5 | 220.1 | 21.2% | 13.7% | 11.9% | 0.0% | 41.2% | 0.000 |  |
| none, no_dg, 0.75 | 5 | 431.9 | 40.1% | 26.9% | 12.2% | 0.0% | 30.6% | 0.003 |  |
| none, no_dg, 1.0 | 5 | 680.4 | 57.1% | 41.1% | 7.2% | 0.0% | 36.2% | 0.000 |  |

### E 0.01, plateau share 0.3

Study gain 16384 (112.3 cells per drawing, reached: False); recall gain 16384 (818.1 cells, reached: False); entorhinal similarity 0.049; distinctness ratio 3.91 (first 32 drawings 2.86, last 32 4.54; 111.4 cells per pattern on the stored lists). Active mossy inputs per thorny cell per event: 0.0095 at study (15 list passes), 0.0097 at recall (5 lists); events with no granule cell firing: 35.5% and 36.0%. 621 s (499 s for gains and distinctness).

| row | lists | cells | own pattern returned | other patterns | best match | active after cue | same | first | gain |
|---|---|---|---|---|---|---|---|---|---|
| learned, intact, 0.5 | 5 | 303.1 | 46.4% | 30.5% | 9.7% | 0.0% |  | 0.000 |  |
| learned, intact, 0.75 | 5 | 512.2 | 66.3% | 49.1% | 4.1% | 0.0% |  | 0.003 |  |
| learned, intact, 1.0 | 5 | 719.9 | 76.3% | 62.4% | 2.8% | 0.0% |  | 0.000 |  |
| learned, no_dg_reset, 0.5 | 2 | 343.9 | 48.7% | 32.4% | 13.3% | 0.0% |  | 0.000 | 16320 |
| learned, no_dg_reset, 0.75 | 2 | 600.8 | 69.6% | 52.0% | 6.2% | 0.0% |  | 0.000 | 16320 |
| learned, no_dg_reset, 1.0 | 2 | 840.6 | 79.8% | 65.4% | 5.5% | 0.0% |  | 0.000 | 16320 |
| learned, no_dg, 0.5 | 5 | 330.5 | 47.1% | 30.8% | 10.0% | 0.0% | 41.2% | 0.000 |  |
| learned, no_dg, 0.75 | 5 | 579.4 | 67.5% | 49.8% | 3.8% | 0.0% | 30.6% | 0.003 |  |
| learned, no_dg, 1.0 | 5 | 816.2 | 78.0% | 63.3% | 2.8% | 0.0% | 36.2% | 0.000 |  |
| none, intact, 0.5 | 5 | 191.4 | 21.4% | 14.5% | 12.8% | 0.0% |  | 0.000 |  |
| none, intact, 0.75 | 5 | 361.6 | 40.5% | 28.1% | 7.8% | 0.0% |  | 0.003 |  |
| none, intact, 1.0 | 5 | 579.7 | 58.5% | 43.0% | 5.9% | 0.0% |  | 0.000 |  |
| none, no_dg_reset, 0.5 | 2 | 228.3 | 23.1% | 15.3% | 10.9% | 0.0% |  | 0.000 | 16320 |
| none, no_dg_reset, 0.75 | 2 | 447.9 | 42.5% | 29.9% | 10.9% | 0.0% |  | 0.000 | 16320 |
| none, no_dg_reset, 1.0 | 2 | 703.3 | 61.7% | 45.6% | 9.4% | 0.0% |  | 0.000 | 16320 |
| none, no_dg, 0.5 | 5 | 220.1 | 21.8% | 14.7% | 9.1% | 0.0% | 41.2% | 0.000 |  |
| none, no_dg, 0.75 | 5 | 431.9 | 41.3% | 28.8% | 7.8% | 0.0% | 30.6% | 0.003 |  |
| none, no_dg, 1.0 | 5 | 680.4 | 59.7% | 43.9% | 5.9% | 0.0% | 36.2% | 0.000 |  |

### E 0.34, plateau share 0.09

Study gain 16384 (493.3 cells per drawing, reached: False); recall gain 16384 (1228.0 cells, reached: False); entorhinal similarity 0.049; distinctness ratio 1.16 (first 32 drawings 1.14, last 32 1.18; 491.5 cells per pattern on the stored lists). Active mossy inputs per thorny cell per event: 0.3411 at study (15 list passes), 0.3417 at recall (5 lists); events with no granule cell firing: 0.0% and 0.0%. 738 s (619 s for gains and distinctness).

| row | lists | cells | own pattern returned | other patterns | best match | active after cue | same | first | gain |
|---|---|---|---|---|---|---|---|---|---|
| learned, intact, 0.5 | 5 | 626.7 | 22.2% | 19.2% | 9.1% | 0.0% |  | 0.000 |  |
| learned, intact, 0.75 | 5 | 872.8 | 30.4% | 25.1% | 2.5% | 0.0% |  | 0.003 |  |
| learned, intact, 1.0 | 5 | 1152.2 | 39.9% | 31.9% | 1.2% | 0.0% |  | 0.000 |  |
| learned, no_dg_reset, 0.5 | 2 | 258.0 | 8.6% | 6.0% | 35.2% | 0.0% |  | 0.000 | 64 |
| learned, no_dg_reset, 0.75 | 2 | 502.8 | 16.3% | 11.8% | 32.8% | 0.0% |  | 0.000 | 64 |
| learned, no_dg_reset, 1.0 | 2 | 800.6 | 25.2% | 19.3% | 12.5% | 0.0% |  | 0.000 | 64 |
| learned, no_dg, 0.5 | 5 | 248.7 | 8.2% | 5.7% | 34.4% | 0.0% | 0.0% | 0.000 |  |
| learned, no_dg, 0.75 | 5 | 485.8 | 15.7% | 11.4% | 33.1% | 0.0% | 0.3% | 0.003 |  |
| learned, no_dg, 1.0 | 5 | 771.3 | 24.2% | 18.5% | 12.2% | 0.0% | 0.0% | 0.000 |  |
| none, intact, 0.5 | 5 | 616.4 | 20.5% | 18.4% | 7.5% | 0.0% |  | 0.000 |  |
| none, intact, 0.75 | 5 | 858.1 | 27.3% | 23.7% | 2.8% | 0.0% |  | 0.003 |  |
| none, intact, 1.0 | 5 | 1128.6 | 35.7% | 29.5% | 0.9% | 0.0% |  | 0.000 |  |
| none, no_dg_reset, 0.5 | 2 | 228.3 | 5.7% | 4.4% | 11.7% | 0.0% |  | 0.000 | 64 |
| none, no_dg_reset, 0.75 | 2 | 447.9 | 10.9% | 8.8% | 8.6% | 0.0% |  | 0.000 | 64 |
| none, no_dg_reset, 1.0 | 2 | 703.3 | 16.5% | 14.1% | 3.9% | 0.0% |  | 0.000 | 64 |
| none, no_dg, 0.5 | 5 | 220.1 | 5.4% | 4.3% | 11.2% | 0.0% | 0.0% | 0.000 |  |
| none, no_dg, 0.75 | 5 | 431.9 | 10.4% | 8.4% | 11.2% | 0.0% | 0.3% | 0.003 |  |
| none, no_dg, 1.0 | 5 | 680.4 | 16.0% | 13.6% | 2.8% | 0.0% | 0.0% | 0.000 |  |

### E 0.34, plateau share 0.3

Study gain 16384 (495.5 cells per drawing, reached: False); recall gain 16384 (1298.6 cells, reached: False); entorhinal similarity 0.049; distinctness ratio 1.18 (first 32 drawings 1.16, last 32 1.20; 493.9 cells per pattern on the stored lists). Active mossy inputs per thorny cell per event: 0.3411 at study (15 list passes), 0.3417 at recall (5 lists); events with no granule cell firing: 0.0% and 0.0%. 757 s (646 s for gains and distinctness).

| row | lists | cells | own pattern returned | other patterns | best match | active after cue | same | first | gain |
|---|---|---|---|---|---|---|---|---|---|
| learned, intact, 0.5 | 5 | 638.6 | 23.5% | 19.9% | 10.9% | 0.0% |  | 0.000 |  |
| learned, intact, 0.75 | 5 | 890.8 | 32.6% | 26.5% | 2.8% | 0.0% |  | 0.003 |  |
| learned, intact, 1.0 | 5 | 1177.8 | 42.8% | 34.0% | 0.9% | 0.0% |  | 0.000 |  |
| learned, no_dg_reset, 0.5 | 2 | 285.0 | 10.9% | 7.3% | 53.1% | 0.0% |  | 0.000 | 64 |
| learned, no_dg_reset, 0.75 | 2 | 551.7 | 20.3% | 14.4% | 40.6% | 0.0% |  | 0.000 | 64 |
| learned, no_dg_reset, 1.0 | 2 | 873.4 | 31.0% | 23.2% | 13.3% | 0.0% |  | 0.000 | 64 |
| learned, no_dg, 0.5 | 5 | 274.8 | 10.4% | 7.0% | 51.9% | 0.0% | 0.0% | 0.000 |  |
| learned, no_dg, 0.75 | 5 | 531.6 | 19.5% | 13.8% | 42.8% | 0.0% | 0.3% | 0.003 |  |
| learned, no_dg, 1.0 | 5 | 841.9 | 29.9% | 22.2% | 12.5% | 0.0% | 0.0% | 0.000 |  |
| none, intact, 0.5 | 5 | 616.4 | 20.4% | 18.4% | 7.2% | 0.0% |  | 0.000 |  |
| none, intact, 0.75 | 5 | 858.1 | 27.2% | 23.7% | 2.5% | 0.0% |  | 0.003 |  |
| none, intact, 1.0 | 5 | 1128.6 | 35.5% | 29.5% | 1.2% | 0.0% |  | 0.000 |  |
| none, no_dg_reset, 0.5 | 2 | 228.3 | 5.6% | 4.4% | 12.5% | 0.0% |  | 0.000 | 64 |
| none, no_dg_reset, 0.75 | 2 | 447.9 | 10.7% | 8.7% | 9.4% | 0.0% |  | 0.000 | 64 |
| none, no_dg_reset, 1.0 | 2 | 703.3 | 16.3% | 14.0% | 3.9% | 0.0% |  | 0.000 | 64 |
| none, no_dg, 0.5 | 5 | 220.1 | 5.3% | 4.3% | 10.9% | 0.0% | 0.0% | 0.000 |  |
| none, no_dg, 0.75 | 5 | 431.9 | 10.3% | 8.4% | 8.4% | 0.0% | 0.3% | 0.003 |  |
| none, no_dg, 1.0 | 5 | 680.4 | 15.7% | 13.5% | 2.2% | 0.0% | 0.0% | 0.000 |  |
