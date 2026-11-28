# F5 binding chain: why a stored pattern's own connections do not hold it (2026-11-27)

Method: backward chain, arithmetic only, on the recurrent weights saved in E75's capture (overlap 0.07, seed 0, list 0, S47). No run.

## Outcome

A stored pattern keeps only 0.11 to 0.20 of itself under its learned weights (E66c), and lowering inhibition recruits mostly unstored cells (E78: 6 of about 32 extra cells are stored).

## What the last stage needs

To be pulled in by its pattern, a stored cell's recurrent input from that pattern must stand out from the spread of recurrent input across the other 3,330 cells. To pick about 68 of 3,400 cells with few false ones, it needs to be about 4 sd above the others (false-positive tail near 0.2%, hit rate near 90%). Feedforward input helps, so the recurrent part may need somewhat less.

## What the model supplies (measured from the saved weights)

| Quantity | Value |
|---|---|
| Recurrent input from a stored pattern to other cells: sd | 13.8 units |
| Extra input from one potentiated synapse (2.0 × 0.78) | 1.56 units |
| Potentiated own-pattern inputs needed for 4 sd | about 35 |
| Connected own-pattern inputs per stored cell | 34.2 (ledger 7.2: about 34; human count about 430) |
| Potentiated own-pattern inputs per stored cell: median, 10th and 90th percentile | 5, 2, 36 |
| Mean | 12.9 (0.30 × 34 plateau cells + 0.70 × 34 × 0.0785, about 12.1) |

So a stored cell is held only if every connection from its pattern is potentiated, which happens only for the 30% of stored cells with a plateau (ledger 5.6). The other 70% get about 2.7 potentiated inputs (f 0.0785, ledger 7.5), 4 units against a spread of 13.8: d' about 0.3. Memory holds its plateau cells and loses the rest, which agrees with a pattern keeping 0.11 to 0.20 of itself.

## One stage back: does scale fix it?

Signal grows with the number of pattern inputs, the spread with its square root. At the human count (about 430 pattern inputs), the spread is about 13.8 × √(430/34) = 49 units, and 4 sd needs f × 430 × 1.56 ≥ 196, so f ≥ 0.29 for cells without a plateau. Scale alone leaves f about four times short, which agrees with E42 (shrinking the spread to human size changed nothing).

## The part this points to

The share of a stored cell's synapses from its own pattern that one event potentiates: 1 for plateau cells (30% of stored cells, fitted), 0.0785 for the rest (ledger 7.5, "measured" from Kobayashi and Poo 2004 by reading a percent-per-spike change as a share of synapses that switch, an interpretation flagged as a mismatch). One-shot binding needs about 0.3 or more on most stored cells at human scale, and near 1 at the model's scale.

## Next link

A source search with the quantity named: the recorded share of CA3 cells, or of their recurrent synapses, potentiated by a single experience in vivo (plateau or one-trial potentiation in CA3), against the needed 0.3 or more. The model's scale (34 pattern inputs against about 430) is the second part: at model size even the recorded value would have to be near 1, so a fix may need the human count of pattern inputs as well.

## Addition, 2026-11-27: recorded values against the need

The recorded values are already collected in `docs/sources/ca3_one_exposure_binding.md` and the ledger:

- Share of a cell's eligible recurrent synapses strengthened in one event, without a plateau: 0.078 to 0.164 at 6 spikes per picture, reading Kobayashi and Poo 2004's 1.02% to 2.13% per postsynaptic spike as a share of a 78% full gain (the higher value with recurrent spikes after the mossy burst). An interpretation, grade B.
- Share of stored cells with a plateau: 0.05 to 0.09 per experience in the result files, up to 0.30 per session (ledger 7.7, contradicted); Arc in about 0.70 of the full CA3 ensemble after one lap (Miyashita and colleagues 2009, grade B, a gene marker, not synapses).

The separation the recurrent input gives a stored cell without a plateau is d' = f × 1.56 × √n / (13.8 / √34) = 0.66 f √n, with n the connected inputs from its pattern:

| n (pattern inputs) | f 0.078 | f 0.164 | f 1 (plateau) |
|---|---|---|---|
| 34 (model) | 0.30 | 0.63 | 3.8 |
| 430 (human count, ledger 7.2) | 1.07 | 2.24 | 13.7 |

Feedforward input separates stored from other cells by about 2 sd per input (E76: perforant 92 against 65, sd 14; mossy 86 against 38, sd 24). So recall needs a recurrent d' of roughly 2 to 4 on top of it. At the human count the upper recorded f gives 2.2, at the edge of the need; at the model's count no recorded f gets above 0.63. The part that blocks binding most clearly is the model's scale: 34 pattern inputs per cell against about 430. A 68-cell pattern can supply at most 68 inputs, so reaching 430 at 2% activity needs at least about 21,500 CA3 cells even if every pair is connected, and the recorded sparse wiring needs more. The reading of f is the second part, at the edge either way.
