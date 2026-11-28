# E81 protocol: does recorded one-viewing strengthening hold a memory in the model's recall dynamics at the human input count? (F5)

Written 2026-11-28, before any E81 network is built. Method: backward chain and equations first (`docs/f5_binding_chain.md`). A check of one link before the model changes. Nothing in the model changes.

## The link

E79 and E80 confirmed the binding condition under k-winners competition: a memory holds itself when T √n ≥ 6.0, T the strengthening per viewing of a memory cell's inputs from its own memory, n the number of those inputs (unitary synapses). E73 showed that the model's spiking dynamics recall less than k-winners competition on the same weights (0.41 to 0.49 against 0.83 to 0.87). So the condition has to be checked in the dynamics before the model's strengthening rule or size is changed to the recorded values.

## Values

| Quantity | Values run | Basis |
|---|---|---|
| n | 68 (3,400 cells, the model now); 430 (21,500 cells, the human count at 2% per memory) | Measured: human count 313 to 515 (ledger 1.2, 7.2) |
| T | 0.23 and 0.74, the declared ends of recorded adult strengthening; 0.29 shown beside them | Adult slices 0.23 to 0.29 (Yang 2013, B); adult in vivo 0.74 ± 0.54, 4 rats (Ballesteros 2012, C) |
| Who is strengthened | Every cell of the memory, on every connected input from its memory | Assumed: the step rule with every memory cell above the threshold (novelty, Hagena 2011); declared as assumed |
| Control | The model's own rule rebuilt (plateau 0.30, otherwise share 0.0785, each at 0.78) | The model now |
| Reference | No recurrent input | How much the cue alone gives |

## The check

1. One list per overlap level (u0.07_T0.68, u0.19_T0.68), seed as E78, recall started from silence (E77), every recall-window dynamics call kept (E78's hook).
2. At 3,400 cells the kept calls are rerun with the recurrent weights rebuilt for each arm. The captured weights are run first as a sanity check.
3. At 21,500 cells: each new cell copies one model cell's inputs and properties (each model cell 6 or 7 times, so each memory keeps 2% of cells), and the recurrent wiring is drawn anew by the model's rule (`recurrent_scale`). Weights per arm as at 3,400. A stand-in for a larger CA3 with the same per-cell feedforward input; declared as such.
4. For every arm the recall gain is bisected so that on average 2% of cells join (68 or 430), as in E78.
5. Measured: separation d' of recurrent input onto memory cells (thorny cells, the memory as output) against the equation; for repeats, the share of the stored memory that joins (exact-copy overlap); foils' largest overlap with any stored memory.

## Predictions

Equation: d' = 7.44 T √(N / 3,400) (E80's 5.8 f √(N / 3,400) with f = T / 0.78).

| N | T 0.23 | T 0.29 | T 0.74 |
|---|---|---|---|
| 3,400 | d' 1.71 | 2.16 | 5.50 (edge) |
| 21,500 | 4.30 | 5.42 (edge) | 13.8 |

1. **Sanity:** the captured weights at 3,400 cells reproduce E78's exact-copy overlap (0.463 and 0.422) within 0.01. If not, stop and fix the harness.
2. Measured d' within 15% of the equation in every strengthened arm.
3. At 21,500 cells, T 0.74: exact-copy overlap ≥ 0.81 (recorded CA3, `docs/sources/one_shot_completion.md`) at both levels.
4. At 21,500 cells, T 0.23 (d' 4.3, more than 0.5 below 5.4): exact-copy overlap below 0.81, and at least 0.10 below the T 0.74 arm.
5. At 3,400 cells, T 0.23 and T 0.29 (d' at most 2.2): within 0.08 of the rebuilt control.
6. Settings with d' within 0.5 of 5.4 (3,400 T 0.74; 21,500 T 0.29) are reported as at the edge, not scored.

## Reading

- If 2 and 3 hold: recorded strengthening at the human count holds a memory in the model's own dynamics. The model change follows: the step rule at recorded T and CA3 at the human input count, then the regression set against people and the lesions.
- If 2 holds and 3 fails: binding is not the blocker in the dynamics. The next link is the recall rule (the reordering found in E74 and E75), and the binding rule does not change until it is resolved.
- If 2 fails: the weights are not what the equation describes; find why before reading anything else.

Grade at best B: one list per level, synthetic scale-up by copied cells.

## Addition, 2026-11-28, written after the u0.07 arms and before any look at which cells join

At 21,500 cells every arm with recurrent input (control, T 0.23, 0.29, 0.74) gave the same fitted gain (0.5752), 430 cells joined and an overlap of exactly 0.0 with every stored memory, for repeats and foils alike; with no recurrent input the overlap was 0.477. An exact zero, not the chance level of 0.02, means the joined cells lie outside every stored memory. Only thorny cells store. A second check (`scripts/e81b_winners.py`) reruns the control arm at the fitted gain and records who joins.

Predictions: at 21,500 cells, 95% or more of joined cells are athorny, and the same cells join for every item (mean pairwise overlap between items' joined sets 0.9 or more). At 3,400 cells, under 20% of joined cells are athorny.
