# E80 protocol: does the binding equation predict when a memory holds itself? (F5)

Written 2026-11-28, before any E80 network is built. Method: equations first (`docs/f5_binding_chain.md`). A check of the equation, with CA3 alone and synthetic memories. It tests the math, not the recorded values.

## The equation

- Separation of a memory cell's recurrent input from other cells': d' = 5.8 f √(N / 3,400), with f the share of its connections from its own memory that one viewing strengthened. Per unitary synapse, this is d' = √n · r s / σu.
- A memory holds 0.9 or more of itself when d' ≥ D* = 4.61. D* is derived from the fixed point of k-winners competition, h ← Q(t − d' h) with (1 − a) Q(t) + a Q(t − d' h) = a and a = 0.02; it is 4.64 from a half cue.
- Predicted held share, from that fixed point:

| N | f 0.38 | f 0.50 | f 0.70 | f 0.94 |
|---|---|---|---|---|
| 3,400 | d' 2.2: 0.02 | 2.9: 0.02 | 4.06: 0.03 | 5.45: 0.98 |
| 10,000 | 3.78: 0.02 | 4.97: 0.95 | 6.96: 1.00 | 9.35: 1.00 |
| 21,500 | 5.54: 0.98 | 7.29: 1.00 | 10.2: 1.00 | 13.7: 1.00 |

The half cue gives the same values.

## The check

This is the E79 network (`scripts/e79_binding_scale.py`): CA3 alone, thorny cells only, the model's wiring rule, 128 random memories of 2% of cells. There is no plateau split: every memory cell has each connected input from its memory strengthened with probability f. The 12 settings of the table are run, one seed each. Measured for each setting: d', and the held share after 8 rounds of k-winners competition from the full memory and from a random half.

## Predictions

1. The measured d' is within 15% of 5.8 f √(N / 3,400) at every setting.
2. Where the measured d' is more than 0.5 from D*, held share is 0.1 or below if d' < D*, and 0.9 or above if d' > D*, from both the full memory and the half cue.
3. Where the measured d' is within 0.5 of D*, the result is reported as at the edge, not scored.

Reading: if 1 and 2 hold, the equation predicts binding and its solution stands for the recorded values. What then decides binding is the recorded value of r · s · √n against 5.1.
