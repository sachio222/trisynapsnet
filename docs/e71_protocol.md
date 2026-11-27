# E71 protocol: background input in a run (F1)

Written 2026-11-27, before any E71 list is run. Method: backward chain, step F1 of the sweep in `docs/tracker.md`.

## What changes

Design rule 1 (`docs/tracker.md`): every presentation carries varying background input. A repeat keeps R × (1 + 0.197 z) of its studied entorhinal code (capped at 0.99), and a lure keeps T × R, because the recorded lure keep is a share of a repeat's similarity (`results/e25.md`; `results/e67.md`). Built with E39's input class (`scripts/e39_probe.py`, `NoisyInputs`), which already used T × r, with the spread added. Everything else is state S52 (`docs/tracker.md`, Model states): E47's model, the two-question rule, criteria from background lists.

R at both ends of its recorded range: 0.67 and 0.8 (entorhinal input to the dentate gyrus on a repeated track, five-run and day averages; `docs/sources/repeat_reliability.md`, grade B). R is not tuned to behaviour. Background memories in the list (the second half of F1) are not added: no recorded value for their number is in hand.

## Lists

Overlap 0.07 and 0.19, lure keep 0.68. Background lists seeds 0 and 1 (16), evaluation seeds 500 to 509 (80 per condition; no earlier experiment used them). One list first; stop if a list fails or if repeats' retrieval strength B falls below foils'.

## Predictions (from E67's resampling, `results/e67_background.json`), each within ± 0.07

| | R 0.8, overlap 0.07 | R 0.67, overlap 0.07 | R 0.8, overlap 0.19 |
|---|---|---|---|
| Repeats old / similar / new | 0.88 / 0.12 / 0.01 | 0.85 / 0.13 / 0.03 | 0.84 / 0.10 / 0.06 |
| Lures | 0.47 / 0.47 / 0.07 | 0.50 / 0.35 / 0.15 | 0.36 / 0.31 / 0.33 |
| Foils | 0.04 / 0.13 / 0.83 | 0.07 / 0.11 / 0.83 | 0.04 / 0.11 / 0.86 |
| Lures, no DG | 0.85 / 0.00 / 0.16 | 0.71 / 0.00 / 0.29 | 0.52 / 0.00 / 0.48 |

At R 0.67, overlap 0.19: repeats 0.75 / 0.10 / 0.15, lures 0.31 / 0.18 / 0.52.

1. The overlap 0.07 predictions hold within ± 0.07.
2. At overlap 0.19 lures called "new" exceed 0.25 at both R (a predicted miss against people's 0.08; it points to CA3 completion, F5).
3. Lures old across bins stay flat (range at most 0.12): the pair similarity (F4) is unchanged here.

If prediction 1 fails, E67's resampling (an item at keep k behaves the same whatever its type) is wrong, and E67 and E70 are reopened.
