# E53 protocol: the two-question rule at the lower lure similarity

Written 2026-11-27, before any E53 run. E52 tested the rule at lure keep 0.68. This repeats it at lure keep 0.59, the other declared end, so all four conditions are covered.

Model, rule, familiarity rules and criteria procedure: exactly as `docs/e52_protocol.md`. Conditions u0.07_T0.59 and u0.19_T0.59. Criteria from background seeds 0 and 1 (16 lists per condition); answers on evaluation seeds 400 to 409 (80 lists per condition), unused at this lure keep. Arms intact and no DG. Stop if any list fails.

## Predictions

From `scripts/e53_predict.py` on E47's saved lists at this lure keep (`results/e53_predict.json`), which hold CA3's overlap but not the support signal; DG agreement is taken from E49 and E52 (0.584 of repeats and no lure or foil with the DG; every recalled item without it). Shares old / similar / new.

1. Intact, lures old: 0.35 to 0.44 at u 0.07; 0.28 to 0.37 at u 0.19 (people 0.40).
2. Intact, lures similar: 0.50 to 0.60 at u 0.07; 0.39 to 0.49 at u 0.19 (people 0.48).
3. Intact, lures new: 0.02 to 0.09 at u 0.07; 0.18 to 0.28 at u 0.19. The second is a predicted miss against people (0.08): at high overlap and low lure keep, a quarter of lures are not recalled.
4. Intact, foils: old at most 0.05, new 0.81 to 0.89.
5. Intact, repeats: old 0.84 to 0.90, new at most 0.02 (predicted miss against people, exact copies).
6. No DG, lures: similar at most 0.03; old at least 0.80 at u 0.07 and 0.50 to 0.70 at u 0.19.
7. No DG, foils new at least 0.85; repeats old at least 0.85.
8. Intact, lure-old range across bins at most 0.12 (predicted miss against people).
