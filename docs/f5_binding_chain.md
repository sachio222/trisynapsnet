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
