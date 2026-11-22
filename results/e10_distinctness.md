# E10 distinctness check

Stored CA3 patterns, study only (`docs/e10_protocol.md`, eleventh amendment, change 24): `full` on the first list of each background seed 0 to 9, the other conditions on the probe list. The overlap ratio is the mean number of cells two drawings share over every pair, divided by the mean of k_i k_j / N. Values are means over a condition's lists.

| condition | lists | stored cells (sd) | overlap ratio | first 32 | last 32 | top 6% share | thorny share | potentiated recurrent | potentiated perforant |
|---|---|---|---|---|---|---|---|---|---|
| `full` | 10 | 69.4 (13.7) | 6.53 | 3.27 | 14.09 | 51.1% | 98.2% | 0.42% | 1.11% |
| `ko_ach` | 1 | 62.4 (2.7) | 52.65 | 50.97 | 53.13 | 100.0% | 0.0% | 0.06% | 0.40% |
| `ko_graded` | 1 | 67.9 (20.3) | 25.99 | 25.67 | 25.90 | 97.8% | 100.0% | 0.39% | 1.83% |
| `n2` | 1 | 68.4 (8.9) | 2.99 | 2.82 | 4.06 | 33.3% | 95.5% | 0.15% | 0.44% |
| `n14` | 1 | 68.8 (28.1) | 15.04 | 4.35 | 27.40 | 77.8% | 100.0% | 0.44% | 1.55% |
| `n27` | 1 | 70.7 (28.5) | 22.59 | 7.67 | 28.47 | 90.4% | 100.0% | 0.39% | 1.64% |
| `inh0.86` | 1 | 65.7 (11.6) | 5.05 | 3.26 | 9.47 | 45.0% | 99.7% | 0.40% | 1.09% |

Rule for `full`: the ratio is at most 5.8 (not met) and the last 32 drawings' ratio is at most 2.0 times the first 32's (not met). Result: **fail**. The recorded top 6% share of memberships is 31% to 38%; no bar is set on it.
