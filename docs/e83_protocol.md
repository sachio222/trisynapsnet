# E83 protocol: does the athorny takeover at the human input count go away under the other recorded CA3 wiring? (F17 with F5)

Written 2026-11-28, before any E83 network is built. Chain: `docs/f5_binding_chain.md`, addition "the need under the other recorded wiring". A check of one link; nothing in the model changes.

## The link

E82: under Sammons 2024 rates, thorny memory cells win recall at 21,500 cells only from an athorny inhibition factor s* = 2.26, outside the functional recordings (0.52 to 0.91). Watson 2025's local connection rates give athorny cells about the same recurrent input as thorny cells and a loop one third as strong (e_AA 0.618 against 1.875). Scaling the race need by e_AA gives s* ≈ 0.74.

## The check

E82's harness (`scripts/e82_inhibition.py`, mode `watson`): the same lists, the same 21,500-cell copy, with the recurrent wiring drawn by `recurrent_scale` with `WATSON_RATES` in place of the model's rates. Athorny share 24% as in the model (Watson estimates 10% to 20%; a smaller share would only weaken the athorny loop). Recall gain bisected per arm so 2% of cells join.

Arms: s 1.83 (the model), control and T 0.29, both levels (4 arms); and control at overlap 0.07 with s 0.52 and 0.91 (the functional recorded ends). Cost about 30 minutes.

## Predictions

1. s 1.83, all four arms: athorny share of joined ≤ 0.2 and exact-copy overlap ≥ 0.35.
2. s 0.91: athorny share ≤ 0.2 (0.91 is 23% above the predicted need).
3. s 0.52: athorny share ≥ 0.8 (30% below the predicted need).
4. T 0.29 recalls at least the control (within 0.02), and below 0.81.

## Stop rule

If prediction 1 fails (athorny share ≥ 0.8 at s 1.83), the scaling by e_AA is wrong; stop and work out the race before anything else.
