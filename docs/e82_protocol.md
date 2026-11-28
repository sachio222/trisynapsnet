# E82 protocol: how much more feedback inhibition must athorny CA3 cells receive for a thorny memory to win recall at the human input count? (F17 with F5)

Written 2026-11-28, before any E82 network is built. Method: backward chain and equations first (`docs/f5_binding_chain.md`, addition "what athorny cells need"). A check of one link before the model changes. Nothing in the model changes.

## The link

E81: at 21,500 cells (n 430) athorny cells take every place at recall, so no stored memory comes back at any strengthening value. The chain gives two conditions on s, the factor on an athorny cell's share of the pooled feedback inhibition (the model's `ATHORNY_INHIBITION`, 1.83):

- the memory state holds against athorny cells if s ≥ s_M = (F_a + 1.375 R_M − j_A θ_a) / (F_m + (1 + T) R_M − j_T θ_m);
- recall from silence escapes the athorny state only if s ≥ s_A = (F_a + 1.875 R_A − j_A θ_a) / (F_m + 0.50 R_A − j_T θ_m).

Where recurrent input dominates, s_A → 3.75 and s_M → 1.375 / (1 + T). The declared ends of s are 0.92 and 3.66. The feedforward and join terms by type at 21,500 cells are in no saved file.

## The check

Harness: E81's (`scripts/e81_dynamics.py`): one list per overlap level (u0.07_T0.68, u0.19_T0.68), recall from silence, every recall-window call kept, the 21,500-cell copy built as in E81 (seed 81, wiring by `recurrent_scale`). Each arm sets every athorny cell's `inh_scale` to s on the copied cells. Script `scripts/e82_inhibition.py`.

**Part a, the drive budget (one window per level, no fitting).** At E81's fitted state (21,500 cells, control arm, s 1.83, E81's gain multiplier 0.5752 and 0.5381), measure per cell group (athorny joined, athorny not joined, thorny memory cells of repeats, other thorny cells): feedforward input F (perforant, mossy averaged over the window, less feedforward inhibition), recurrent input averaged over the window split by presynaptic type, pooled inhibition times s, rheobase, and the join multiples j_T and j_A from the rate rule. From these, s_A as written above, with the median joined athorny cell and the median thorny memory cell. Sanity: E81's counts come back (430.2 and 428.0 joined, athorny share 1.00). Cost about 5 minutes.

**Part b, the declared ends.** s at 0.92 and 3.66, arms control (the model's rule) and T 0.29 (recorded adult slice ceiling), both levels: 8 arms, recall gain bisected per arm so 2% of cells join, as in E81. Cost about 2 minutes per arm.

**Part c, only if the ends bracket the need** (athorny share of joined ≥ 0.5 at 0.92 and < 0.5 at 3.66, control, u0.07): bisect s between 1.83 and 3.66 for the value s* where the athorny share of joined crosses 0.5. Five steps, about 10 minutes.

Measured in b and c: athorny share of joined cells, exact-copy overlap, share of joined cells that are stored, foils' best overlap, d' as in E81.

## Predictions

Part a:
1. In the athorny state, recurrent input from athorny cells onto athorny cells over that onto thorny cells is 3.75 within 15% (the wiring; joined athorny cells may be the ones with more athorny inputs, which would raise it).
2. Recurrent input is at least 0.7 of the excitation onto joined athorny cells (the limit applies).
3. F_m > F_a (mossy input onto thorny cells only).
4. s_A between 3.0 and 4.5.

Part b (read against part a's s_A; written now, before part a):
5. s 0.92, every arm, both levels: athorny share of joined ≥ 0.95, exact-copy overlap ≤ 0.02.
6. s 3.66: if part a gives s_A ≤ 3.3, thorny cells win (athorny share of joined ≤ 0.2, exact-copy overlap ≥ 0.40); if s_A ≥ 4.0, athorny cells still win (share ≥ 0.9, overlap ≤ 0.05); between, at the edge, not scored.
7. If thorny cells win at 3.66: T 0.29 recalls at least the control (within 0.02 or above), and below 0.81 (d' 4.8 is under the working threshold 5.4).

Part c:
8. s* within 15% of part a's s_A.

## Stop rules

- Part a sanity fails (joined counts more than 2% off E81, or athorny share under 0.95): stop, find why before part b.
- Part b at 3.66 gives athorny share ≥ 0.9 in every arm: the declared ends do not reach the need; no bisection; the result is that the need lies above double the perisomatic count, and the next step is the source value.

## What this check is not

A value of s that makes recall work is not adopted because it works. The need is compared with recorded inhibition by cell type (`docs/sources/ca3_inhibition_by_type.md`, being read). Only a recorded value changes the model.

## Addition, 2026-11-28: part a measured, before part b

Numbers in `results/e82_inhibition.json` ("budget"). Sanity held: 430.0 and 427.2 joined (E81 430.2, 428.0), athorny share 1.00.

| Overlap | R from athorny cells, onto athorny / onto thorny | R share of excitation, joined athorny | F, thorny memory / athorny joined | j_T, j_A | s_A, median (weakest tenth of joined athorny) |
|---|---|---|---|---|---|
| 0.07 | 3.92 | 0.98 | 176 / 57 | 4.43, 1.0 | 3.13 (3.02) |
| 0.19 | 3.92 | 0.98 | 184 / 55 | 4.43, 1.0 | 3.10 (2.98) |

Predictions 1 to 4 held. The athorny state's recurrent ratio is 3.92, slightly above the wiring's 3.75 because the joined athorny cells have more athorny inputs. Feedforward input favours thorny memory cells (mossy input), which lowers s_A from the limit 3.92 to about 3.1.

One limit of the budget: excitation is averaged over the window, while the pooled inhibition is the value at the window's end, after the athorny burst. So I is not used in s_A, and net input over rheobase at the end (about −830 and −340) is not read.

Since s_A ≤ 3.3, prediction 6 applies in its first branch: at s 3.66 thorny cells win (athorny share of joined ≤ 0.2, exact-copy overlap ≥ 0.40). Prediction 8: if part c runs, s* lies between 2.65 and 3.59 (3.12 ± 15%).
