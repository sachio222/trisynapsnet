# E10 seventeenth amendment: single-cell checks of the spiking CA3 cell

100,000 model cells of each type, thresholds drawn by the amendment's rule; input from rest with nothing else. The mossy PSP rises with a 3.08 ms exponential (20 to 80% in 3.6 ms) and decays with 134 ms.

## Check 1: Vyleta and colleagues 2016 (slices), threshold 21.0 ± 9.7 mV above −70 mV

| reading | model | recorded | pass line | pass |
|---|---|---|---|---|
| one 9.6 mV input | 10.7% | 12% ± 8% | 4% to 20% | yes |
| third of three at 50 Hz | 100.0% | 82% ± 9% | 73% to 91% | no |

## Check 2: Zucca and colleagues 2017 (in vivo), threshold 13.0 ± 6.67 mV above −57 mV

| EPSP | model | recorded | recorded less chance (5.2%) | pass line | pass |
|---|---|---|---|---|---|
| 0.18 mV | 0.2% | 1.7% | 0.0% | 0.0% to 5.2% | yes |
| 0.48 mV | 0.5% | 3.6% | 0.0% | 0.0% to 5.2% | yes |
| 0.89 mV | 1.0% | 5.7% | 0.5% | 0.0% to 5.7% | yes |
| 1.69 mV | 2.1% | 18.1% | 12.9% | 7.7% to 18.1% | no |

Check 1 fails; check 2 fails. By the addition before any run, the network points run whatever the checks show, each labelled with this outcome.

## Every condition (no pass lines)

| threshold | refractory (ms) | AHP decay (ms) | type | 9.6 mV | third of three | 0.18 mV | 0.48 mV | 0.89 mV | 1.69 mV |
|---|---|---|---|---|---|---|---|---|---|
| 13.0 ± 6.67 mV above −57 | 4.0 | 84.93 | thorny | 28.9% | 100.0% | 0.2% | 0.5% | 1.0% | 2.1% |
| 13.0 ± 6.67 mV above −57 | 4.0 | 84.93 | athorny | 70.5% | 100.0% | 0.5% | 1.5% | 2.9% | 6.2% |
| 13.0 ± 6.67 mV above −57 | 4.0 | 50.0 | thorny | 28.9% | 100.0% | 0.2% | 0.5% | 1.0% | 2.1% |
| 13.0 ± 6.67 mV above −57 | 4.0 | 50.0 | athorny | 70.5% | 100.0% | 0.5% | 1.5% | 2.9% | 6.2% |
| 13.0 ± 6.67 mV above −57 | 2.0 | 84.93 | thorny | 28.9% | 100.0% | 0.2% | 0.5% | 1.0% | 2.1% |
| 13.0 ± 6.67 mV above −57 | 2.0 | 84.93 | athorny | 70.5% | 100.0% | 0.5% | 1.5% | 2.9% | 6.2% |
| 13.0 ± 6.67 mV above −57 | 2.0 | 50.0 | thorny | 28.9% | 100.0% | 0.2% | 0.5% | 1.0% | 2.1% |
| 13.0 ± 6.67 mV above −57 | 2.0 | 50.0 | athorny | 70.5% | 100.0% | 0.5% | 1.5% | 2.9% | 6.2% |
| 21.0 ± 9.7 mV above −70 | 4.0 | 84.93 | thorny | 10.7% | 100.0% | 0.1% | 0.2% | 0.4% | 0.8% |
| 21.0 ± 9.7 mV above −70 | 4.0 | 84.93 | athorny | 11.2% | 100.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| 21.0 ± 9.7 mV above −70 | 4.0 | 50.0 | thorny | 10.7% | 100.0% | 0.1% | 0.2% | 0.4% | 0.8% |
| 21.0 ± 9.7 mV above −70 | 4.0 | 50.0 | athorny | 11.2% | 100.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| 21.0 ± 9.7 mV above −70 | 2.0 | 84.93 | thorny | 10.7% | 100.0% | 0.1% | 0.2% | 0.4% | 0.8% |
| 21.0 ± 9.7 mV above −70 | 2.0 | 84.93 | athorny | 11.2% | 100.0% | 0.0% | 0.0% | 0.1% | 0.1% |
| 21.0 ± 9.7 mV above −70 | 2.0 | 50.0 | thorny | 10.7% | 100.0% | 0.1% | 0.2% | 0.4% | 0.8% |
| 21.0 ± 9.7 mV above −70 | 2.0 | 50.0 | athorny | 11.2% | 100.0% | 0.0% | 0.0% | 0.1% | 0.1% |

Athorny cells receive no mossy input in the model; their rows show the same inputs given to their thresholds (7.0 or 15.0 ± 4.45 mV).
