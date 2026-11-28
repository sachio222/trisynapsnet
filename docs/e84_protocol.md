# E84 protocol: at the human input count, with the better-supported CA3 wiring, does recorded strengthening bring a stored memory back to the recorded level? (F5 with F17)

Written 2026-11-28, before any E84 network is built. Chain: `docs/f5_binding_chain.md`. A check of one link; nothing in the model changes.

## The link

E83 (overlap 0.07): with the recurrent wiring drawn from Watson 2025 rates, which three of four recorded datasets support over Sammons 2024 (`docs/sources/ca3_recurrent_wiring_by_type.md`), thorny memory cells win recall at 21,500 cells at the model's own athorny inhibition (1.83), and exact copies come back at 0.48 to 0.49. Recorded CA3: 0.81. The binding chain says a memory holds 0.9 or more under k-winners when d' ≥ 5.4. Measured d' at 21,500 cells: 4.6 (model rule), 4.79 (T 0.29), 8.82 and 7.77 (T 0.74, E81). So only the upper recorded end of one-viewing strengthening meets the condition.

## The check

E83's arms (`scripts/e82_inhibition.py watson e84`): Watson wiring, s 1.83, the declared ends of recorded adult strengthening, T 0.74 (in vivo, Ballesteros 2012, grade C) and T 0.23 (slices, Yang 2013, grade B), both levels, gain fitted so 2% join. Cost about 1 hour (thorny-winning arms take 10 to 16 minutes each).

## Predictions

1. Athorny share of joined ≤ 0.2 in all four arms.
2. T 0.74: exact-copy overlap ≥ 0.70 at both levels (d' 8.8 and 7.8, well above 5.4; the dynamics lost up to half of the static gain in E73, so not the full 0.9).
3. T 0.23: within 0.03 of E83's control (0.482 at overlap 0.07).
4. Foils' best overlap ≤ 0.15 in all arms.

CA3 counts as matching the recording if exact copies reach 0.75 or more (within 0.06 of 0.81) at T 0.74. That would rest on a grade C strengthening value and on the wiring choice, so it would be reported as at the edge, not as fixed.
