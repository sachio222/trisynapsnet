# E79 protocol: can CA3's recurrent synapses hold a stored pattern at human count? (F5, binding against size)

Written 2026-11-27, before any E79 network is built. Method: backward chain (`docs/f5_binding_chain.md`). A check of one link, with CA3 alone and synthetic stored patterns; nothing in the model changes.

## Arithmetic first

1. **Measured in the model** (E75 capture, overlap 0.07): among thorny cells, recurrent input from a stored pattern has sd 9.18 units across the cells outside it. Stored cells without a plateau (0.71 of them) stand 0.55 sd above that; stored cells with a plateau 5.7 sd.
2. **Formula.** With the model's wiring (thorny pairs connected with probability 0.5 at weight 2, `foundations.sparse_pairs`; potentiated × 1.78), a stored cell receives k × 0.5 connected inputs from its pattern of k cells, and each potentiated one adds 1.56 units. The spread grows as √k. So d' = 5.8 f √(N / 3,400) for a cell whose share f of pattern inputs is potentiated, and 5.8 √(N / 3,400) with a plateau (f = 1). At N 3,400 this gives 0.45 and 5.8 against the measured 0.55 and 5.7.
3. **Human count.** Ledger 7.2 gives about 430 pattern inputs per stored cell at human count. With 2% of cells per pattern, k = 430 at N = 21,500.
4. **Recall needs about 2 to 4 sd** on top of the feedforward input (`docs/f5_binding_chain.md`). With f 0.0785 (ledger 7.5) d' stays below 1.2 at every size checked; with f 0.164 (the higher reading of the same source) it reaches 2.4 at N 21,500. Plateau cells are held at every size.
5. **First-round keep.** For each setting, the share of a stored pattern among the k cells with the most recurrent input from (a) the full pattern and (b) a random half of it, from a Gaussian model of those d' values (`results/e79.md` will quote the table; computed by the protocol's script before the run):

| N | Plateau share P | f | d' without plateau | Full pattern | Half cue |
|---|---|---|---|---|---|
| 3,400 | 0.30 | 0.0785 | 0.46 | 0.33 | 0.31 |
| 21,500 | 0.30 | 0.0785 | 1.14 | 0.39 | 0.36 |
| 21,500 | 0.30 | 0.164 | 2.39 | 0.64 | 0.49 |
| 21,500 | 0.09 | 0.164 | 2.39 | 0.56 | 0.36 |
| 21,500 | 0.70 | 0.164 | 2.39 | 0.82 | 0.76 |

The full grid (N 3,400, 10,000, 21,500; P 0.09, 0.30, 0.70; f 0.0785, 0.164) is printed by `scripts/e79_binding_scale.py --predict` and saved with the results.

## The check

CA3 alone, thorny cells only, wiring drawn with the model's rule (`foundations.recurrent_wiring` with one cell type: probability 0.5, weight 2). 128 random stored patterns of 2% of the cells, as in one list. Potentiation by the model's rule (ledger 5.6): a stored cell with a plateau (probability P) potentiates every connected input from its pattern; other stored cells each such input with probability f; potentiated weight × 1.78. One seed per setting, the 18 settings of the grid.

Measured for each setting:
1. d' of own-pattern recurrent input for stored cells with and without a plateau, against cells outside the pattern.
2. First-round keep: the share of the pattern among the top k cells by recurrent input from the full pattern, and from a random half.
3. Held keep: the same after 8 rounds of top-k competition on recurrent input alone.

## Predictions

1. Sanity at N 3,400, P 0.30, f 0.0785: d' without a plateau 0.55 ± 0.2 and with a plateau 5.7 ± 1.0 (the model's own values). If not, the synthetic network misses part of the model's wiring and the rest is read with that caveat.
2. d' without a plateau within 25% of 5.8 f √(N / 3,400) at every setting.
3. First-round keep within 0.07 of the Gaussian table at every setting.
4. Held keep after 8 rounds is at or below first-round keep wherever d' without a plateau is below 2; the pattern shrinks toward its plateau cells.

Reading: if 2 and 3 hold, the formula is reliable and the size and potentiation values needed for one-shot binding can be read from it, not from more runs. Then a memory is held whole only with (a) human count and the higher reading of f, together with a plateau share well above the recorded 0.05 to 0.09, or (b) a plateau share near 0.70 at any size. Either way the deciding values are the per-event share and the plateau share, read against recordings, with model size as the multiplier.
