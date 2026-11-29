# E86 protocol: with the dentate input at full strength at recall, does CA3 still keep the recorded share of lure similarity? (F2 with F5)

Written 2026-11-28, before any E86 network is built. A check of one link; nothing in the model changes.

## The link

E85: at 21,500 cells (Watson wiring, s 1.83), the mossy drive at recall × 1 instead of × 0.2 raises exact copies to 0.88 and 0.85 at T 0.74 (recorded 0.81). But × 0.2 was set in E37 together with the fitted entorhinal strengthening × 3 so that CA3 keeps the recorded share of lure similarity: hippocampal units (CA3 and dentate, not told apart) keep 0.72 to 1.23 of what inferior temporal units keep (Jannuzi and colleagues 2026, ledger 5.5). E47 measured 1.04 and 0.94 at 3,400 cells (S47, mossy × 0.2).

The measure (as `scripts/e37_score.py`): CA3 keep = (mean φ(lure, source) − mean φ(foil, reference)) / (mean φ(repeat, source) − mean φ(foil, reference)), φ the pair score of the joined cells against a stored pattern; the keep ratio is CA3 keep over the input keep (0.681 at both levels, E47, same input lists).

Arithmetic from saved results. E68 (static competition, 3,400 cells) moved the share of a source's pattern a lure brings back, from × 0.2 to × 1, from 0.24 to 0.11 (lures keeping 0.5 to 0.6), 0.33 to 0.17 (0.6 to 0.7) and 0.44 to 0.30 (0.76 to 0.84), with exact copies 0.58 to 0.67 and chance about 0.02. Above chance, lures keep 0.41, 0.48 and 0.67 of what they kept at × 0.2, while exact copies rise, so the keep ratio falls by a factor of about 0.4 to 0.6 (the lure term falls and the repeat term rises). From E47's 0.94 to 1.04 that gives 0.38 to 0.62, below the recorded 0.72.

Two effects at 21,500 cells and T 0.74 are not in that arithmetic: the dynamics amplified the dentate effect on repeats (E85, three to four times E68's), which would lower the lure term further; and the stronger stored weights (d' 8.8) complete lures toward their source, which would raise it.

## The check

E85's harness with lures scored (`scripts/e82_inhibition.py watson e86 <level>`, one results file per level). Arms: mossy at recall × 0.2 and × 1, each at T 0.74 and the model rule; both levels; Watson wiring, s 1.83, gain fitted so 2% join. Eight arms, two processes, about 40 minutes. The × 0.2 arms repeat E84 and E83 and serve as the sanity check (exact copies within 0.01 of 0.563, 0.441, 0.482, 0.387).

## Predictions

1. × 0.2 arms: keep ratio 0.8 to 1.2 (E47 carried to 21,500 cells).
2. × 1 arms: keep ratio 0.35 to 0.7 times the × 0.2 arm at the same T and level.
3. × 1 arms: keep ratio below 0.72 in all four.
4. Sanity: × 0.2 exact copies within 0.01 of E84 and E83.

## What follows

- If prediction 3 holds: full dentate input recalls stored memories at the recorded level but separates lures more than recorded hippocampal units do. The two recordings then constrain the pair (dentate drive at recall, entorhinal strengthening) jointly; the next link solves the entorhinal strengthening the keep ratio needs at × 1 against the recorded range for that synapse (every measured value at or below about × 2).
- If the × 1 ratio stays inside 0.72 to 1.23: × 1 is adopted as the recall drive (no drug cut, both recordings met), and the × 3 fit is re-examined.
