# E87 protocol: where is a lure's recall lost in CA3, in its inputs or in the recurrent loop? (F5)

Written 2026-11-28, before any E87 network is built. A check of one link; nothing in the model changes.

## The link

E86 (21,500 cells, Watson wiring, s 1.83, mossy × 1 at recall): CA3 keeps 0.27 to 0.32 of a lure's similarity to its source (keep ratio 0.39 to 0.47; recorded 0.72 to 1.23). For the recorded ratio, a lure must bring back φ ≈ 0.40 of its source's stored pattern, against 0.23 and 0.27 (T 0.74). Repeats are completed (φ 0.78 to 0.80) and lures are not. A lure keeps 0.68 of its source's entorhinal code (E47 input keep) and the model's dentate gyrus keeps 0.41 of it (E47 DG keep). Two places it can be lost:

- **In the inputs.** If the cells with the most feedforward input (perforant plus mossy, less feedforward inhibition, over rheobase) already overlap the source by about the keep the dynamics end at, the inputs are the part; the dentate gyrus's lure keep sets it, since mossy input dominates thorny cells' feedforward drive (E82 budget: thorny memory cells 176 against athorny 57).
- **In the loop.** If the feedforward overlap is higher and the dynamics end lower, the recurrent loop pulls lures away from their source (completion toward other memories or away from partial cues).

Arithmetic expectation. A mix of a perforant input keeping 0.68 and a mossy input keeping 0.41, with mossy dominant, ranks cells with a lure keep between them, nearer 0.41; thresholding at 2% lowers it further (`docs/f5_binding_chain.md`, dentate addition: 0.68 to 0.44 at 2% for one input).

## The check

`scripts/e82_inhibition.py watson e87 <level>`: mossy at recall × 1, s 1.83, both levels. Arms: T 0.74 and the model rule with the full dynamics, each also scored by feedforward ranking (per item, the top cells by feedforward input over rheobase, as many as joined in that item's dynamics); and the dynamics with no recurrent synapses (arm "none", gain fitted so 2% join). Six arms, two processes, about 30 minutes. Measured as E86: φ repeat, φ lure, φ foil, keep ratio, exact copies.

## Predictions

1. Feedforward ranking: CA3 lure keep ((φ lure − φ foil) / (φ repeat − φ foil)) 0.25 to 0.45 in both arms and levels.
2. Feedforward ranking: φ lure within 0.06 of the full dynamics' φ lure in the same arm (the loop adds little to lures).
3. Feedforward ranking: φ repeat at least 0.15 below the full dynamics at T 0.74 (the loop completes repeats).
4. No recurrent synapses: φ lure within 0.06 of the feedforward ranking's.

If 1 and 2 hold, the lure's recall is lost in its inputs and the loop neither completes nor removes it; the next link is the lure keep of the input reaching CA3 (the dentate gyrus at 2% of a random projection, and the entorhinal code it reads), set against recordings. If φ lure in the ranking is 0.35 or more and the dynamics end lower, the loop is the part.
