# E10 nineteenth amendment: single-cell checks of the spiking CA3 cell

100,000 model cells per reading; input from rest (or from the in-vivo distance) with nothing else.

## Check 1: Vyleta and colleagues 2016 (slices), threshold 21.0 ± 9.7 mV above −70 mV

Each cell has one mossy connection. Declared form (change 32): its unitary EPSP drawn from the network's mossy weight rule, uniform with a mean of 9.6 mV (0 to 19.2 mV). The seventeenth amendment's form: every cell 9.6 mV. Burst ratios 1, 2.57 and 3.12 at 0, 20 and 40 ms, linear summation.

| reading | input | model | recorded | pass line | pass |
|---|---|---|---|---|---|
| one input | network weights (declared) | 14.2% | 12% ± 8% | 4% to 20% | yes |
| third of three at 50 Hz | network weights (declared) | 81.9% | 82% ± 9% | 73% to 91% | yes |
| one input | every cell 9.6 mV (seventeenth) | 10.7% | 12% ± 8% | 4% to 20% | yes |
| third of three at 50 Hz | every cell 9.6 mV (seventeenth) | 100.0% | 82% ± 9% | 73% to 91% | no |

## Check 2: Zucca and colleagues 2017 (in vivo), distance to threshold 2.87 ± 1.29 mV, per event, cut at 0

The distance was fitted to these four points, so this check tests only the entry into the cell (the cut at 0 and the mossy PSP), not the cell against independent data.

| EPSP | model | recorded | recorded less chance (5.2%) | pass line | pass |
|---|---|---|---|---|---|
| 0.18 mV | 0.6% | 1.7% | 0.0% | 0.0% to 5.2% | yes |
| 0.48 mV | 1.9% | 3.6% | 0.0% | 0.0% to 5.2% | yes |
| 0.89 mV | 5.0% | 5.7% | 0.5% | 0.0% to 5.7% | yes |
| 1.69 mV | 16.9% | 18.1% | 12.9% | 7.7% to 18.1% | yes |

Check 1 (declared form) passes; check 1 as the seventeenth amendment wrote it fails; check 2 passes. The network points run whatever the checks show.

## Check 1 at every refractory period and AHP decay (no pass lines)

| refractory (ms) | AHP decay (ms) | input | one input | third of three |
|---|---|---|---|---|
| 4.0 | 84.93 | network weights | 14.2% | 81.9% |
| 4.0 | 84.93 | every cell 9.6 mV | 10.7% | 100.0% |
| 4.0 | 50.0 | network weights | 14.2% | 81.9% |
| 4.0 | 50.0 | every cell 9.6 mV | 10.7% | 100.0% |
| 2.0 | 84.93 | network weights | 14.2% | 81.9% |
| 2.0 | 84.93 | every cell 9.6 mV | 10.7% | 100.0% |
| 2.0 | 50.0 | network weights | 14.2% | 81.9% |
| 2.0 | 50.0 | every cell 9.6 mV | 10.7% | 100.0% |

## The in-vivo cell at every setting (no pass lines)

One input of each size, the share with a spike within 50 ms. The time to peak of change 30 does not enter (no perforant input), and with one event per cell the per-event and per-cell draws are the same rule.

| refractory (ms) | AHP decay (ms) | athorny factor | type | 0.18 mV | 0.48 mV | 0.89 mV | 1.69 mV | 9.6 mV |
|---|---|---|---|---|---|---|---|---|
| 4.0 | 84.93 | 0.40 | thorny | 0.6% | 1.9% | 5.0% | 16.9% | 100.0% |
| 4.0 | 84.93 | 0.40 | athorny | 1.7% | 8.5% | 29.8% | 85.1% | 100.0% |
| 4.0 | 84.93 | 1.00 | thorny | 0.6% | 1.9% | 5.0% | 16.9% | 100.0% |
| 4.0 | 84.93 | 1.00 | athorny | 0.6% | 1.9% | 5.0% | 16.9% | 100.0% |
| 4.0 | 50.0 | 0.40 | thorny | 0.6% | 1.9% | 5.0% | 16.9% | 100.0% |
| 4.0 | 50.0 | 0.40 | athorny | 1.7% | 8.5% | 29.8% | 85.1% | 100.0% |
| 4.0 | 50.0 | 1.00 | thorny | 0.6% | 1.9% | 5.0% | 16.9% | 100.0% |
| 4.0 | 50.0 | 1.00 | athorny | 0.6% | 1.9% | 5.0% | 16.9% | 100.0% |
| 2.0 | 84.93 | 0.40 | thorny | 0.6% | 1.9% | 5.0% | 16.9% | 100.0% |
| 2.0 | 84.93 | 0.40 | athorny | 1.7% | 8.5% | 29.8% | 85.1% | 100.0% |
| 2.0 | 84.93 | 1.00 | thorny | 0.6% | 1.9% | 5.0% | 16.9% | 100.0% |
| 2.0 | 84.93 | 1.00 | athorny | 0.6% | 1.9% | 5.0% | 16.9% | 100.0% |
| 2.0 | 50.0 | 0.40 | thorny | 0.6% | 1.9% | 5.0% | 16.9% | 100.0% |
| 2.0 | 50.0 | 0.40 | athorny | 1.7% | 8.5% | 29.8% | 85.1% | 100.0% |
| 2.0 | 50.0 | 1.00 | thorny | 0.6% | 1.9% | 5.0% | 16.9% | 100.0% |
| 2.0 | 50.0 | 1.00 | athorny | 0.6% | 1.9% | 5.0% | 16.9% | 100.0% |

Athorny cells receive no mossy input in the network; their rows give the same inputs to their distances.
