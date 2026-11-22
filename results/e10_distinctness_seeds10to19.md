# E10 distinctness check, held-out lists

Stored CA3 patterns, study only, on list 0 of background seeds 10 to 19 (`docs/e10_protocol.md`, change 24 as declared and the twelfth amendment). The overlap ratio is the mean number of cells two drawings share over every pair, divided by the mean of k_i k_j / N. Values are means over a condition's lists.

| condition | lists | stored cells (sd) | overlap ratio | first 32 | last 32 | top 6% share | thorny share | potentiated recurrent | potentiated perforant |
|---|---|---|---|---|---|---|---|---|---|
| `full` | 10 | 70.2 (15.0) | 6.61 | 3.11 | 14.63 | 51.5% | 98.9% | 0.42% | 1.11% |
| `pp0` | 10 | 69.1 (9.3) | 14.33 | 3.83 | 38.66 | 58.7% | 58.8% | 0.35% | 0.00% |
| `pp_f1` | 10 | 71.1 (20.3) | 15.48 | 6.98 | 25.06 | 78.0% | 100.0% | 0.29% | 3.97% |

Rule (change 24, unchanged): the ratio is at most 5.8 and the last 32 drawings' ratio is at most 2.0 times the first 32's. Both parts must hold.

- `full`: fail (ratio not met, trend not met).
- `pp0`: fail (ratio not met, trend not met).
- `pp_f1`: fail (ratio not met, trend not met).
