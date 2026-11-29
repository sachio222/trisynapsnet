# E88 protocol: with repeats as variable as recorded, does CA3 at the human input count keep the recorded lure similarity and still recall at the recorded level? (F5 with F1)

Written 2026-11-28, before any E88 network is built. A check of one link; nothing in the model changes.

## The link

E87: CA3's lure keep is set by its inputs, as one sparse threshold must set it (ratio 0.44 by arithmetic, 0.37 to 0.47 measured), and the harness since E81 shows repeats as exact copies of the studied code (ledger 2.10, contradicted). E71 gave repeats the recorded variability: a repeat keeps R × (1 + 0.197 z) of its studied code and a lure T × R, R at the recorded ends 0.67 and 0.8 (`scripts/e71_run.py`, `docs/e71_protocol.md`).

Arithmetic (Monte Carlo, entorhinal share 0.0621, CA3 share 0.02, T 0.681): repeat drive correlation q_R = R(1 − p) + p, lure q_L = T R (1 − p) + p; normalised CA3 keep = overlap(q_L) / overlap(q_R).

| R | 1 (E86) | 0.8 | 0.67 |
|---|---|---|---|
| Keep ratio | 0.44 | 0.68 | 0.75 |
| Change against R 1 | × 1 | × 1.54 | × 1.69 |
| Feedforward repeat overlap | 1.00 | 0.43 | 0.29 |

Recall falls with R: the cue reaching CA3 overlaps the stored pattern less. The loop completes repeats (E87: × 1.12 to 1.42 on φ repeat from feedforward), so exact copies fall less than the feedforward overlap. The recorded 0.81 (Vazdarjanova and Guzowski 2004) was itself measured across two visits, with recorded variability in it.

## The check

E85's harness with E71's input class (`scripts/e82_inhibition.py watson e88 <level> <R>`): mossy × 1 at recall, s 1.83, both levels, R 0.8 and 0.67, arms T 0.74 and the model rule, gain fitted so 2% join. Eight arms, four processes at most three at a time, about 1 hour. Study is unchanged (the studied codes are the same; only test repeats and lures vary).

## Predictions

1. Keep ratio × 1.35 to × 1.75 of E86's at the same level and arm (× 1 mossy), at both R: 0.53 to 0.70 at overlap 0.07, 0.63 to 0.83 at 0.19.
2. Keep ratio at R 0.67 above R 0.8 in every arm.
3. Exact copies at T 0.74: 0.60 to 0.85 at R 0.8, 0.50 to 0.80 at R 0.67, below E85's 0.88 and 0.85.
4. Foils' best overlap ≤ 0.15; athorny share ≤ 0.2.

CA3 counts as matching both recordings if, in one arm at one R, the keep ratio is 0.72 or more and exact copies 0.75 or more. That would rest on T 0.74 (grade C) and R at a recorded end; reported as at the edge, not adopted.
