# E85 protocol: at the human input count, does the dentate input at full strength at recall bring a stored memory back to the recorded level? (F2 with F5)

Written 2026-11-28, before any E85 network is built. Chain: `docs/f5_binding_chain.md` (addition "what recall needs from the dynamics"). A check of one link; nothing in the model changes.

## The link

E84: at 21,500 cells, Watson wiring, s 1.83, exact copies come back at 0.56 and 0.44 (T 0.74), with 0.46 and 0.41 of joined cells stored. Recorded CA3: 0.81.

What recall needs. With n = 430 stored and k = 430 joined of N = 21,500, a stored share of joined cells q needs stored cells to cross threshold with probability q and others with (1 − q) k / (N − n). On normal curves the separation is d'_rec = z(1 − (1 − q) k / (N − n)) − z(1 − q):

| q | 0.41 | 0.46 | 0.55 | 0.81 |
|---|---|---|---|---|
| d'_rec | 2.03 | 2.19 | 2.48 | 3.54 |

So recall needs d'_rec 3.54 and has 2.0 to 2.2. A cell joins if ln(net input) − ln θ > ln j, so d'_rec = (gap in ln net input, stored against other) / √(σ_θ² + σ_input²), with σ_θ = 0.73 (rheobase log-sd, slices). The source read of in vivo threshold spread and in-field depolarization is open (`docs/sources/ca3_excitability_in_vivo.md`, being read).

The one recall-only value under suspicion: the mossy drive at recall is × 0.2 (`scripts/e37_run.py`, ledger 4.12), the largest cut recorded under a drug (Madroñal and colleagues 2016), used as the normal drive. No source measures a weaker dentate drive at retrieval than at encoding in an intact animal (`docs/e13_protocol.md` item 23). The dentate input points at stored cells because it chose them at study. Earlier estimates of × 1 at 3,400 cells: exact copies + 0.09 (E68, static competition, 0.58 to 0.67) and + 0.09 to + 0.12 (E76, time-weighted ranking, 0.42 to 0.51 and 0.40 to 0.52).

Correction to the chain, noted here: adaptation is off at study because the cholinergic encoding state is on there (Madison, Lancaster and Nicoll 1987, `docs/e10_protocol.md`), so it is not without basis; what is unmeasured is acetylcholine high at study and low at recall. It changes the stored pattern and is not isolated by this check.

## The check

E84's harness (`scripts/e82_inhibition.py watson e85 [level]`, one results file per level): Watson wiring, s 1.83, both levels, gain fitted so 2% join. On the copied recall calls the mossy excitation (burst and single) and its feedforward inhibition are multiplied by 5, so the mossy drive at recall is × 1, as at study before the cholinergic factor. Arms: T 0.74 (E84's best) and the model rule (control). Four arms, two processes (one per level), about 40 minutes.

## Predictions

1. Athorny share of joined ≤ 0.2 in all arms (mossy input reaches thorny cells only).
2. T 0.74: exact copies 0.63 to 0.69 (overlap 0.07) and 0.51 to 0.57 (0.19): E84 plus 0.07 to 0.13.
3. Control: exact copies 0.55 to 0.61 and 0.46 to 0.52: E83 plus 0.07 to 0.13.
4. Stored share of joined below 0.81 in every arm, so d'_rec below 3.54: the dentate input at full strength is part of the gap, not all of it.
5. Foils' best overlap ≤ 0.15.

## Stop rules

- Athorny share ≥ 0.5 in the first arm: stop, find why.
- Exact copies at or below E84 in both T 0.74 arms: the earlier estimates do not carry to the dynamics at 21,500 cells; report, no further dentate arms.

## What this check is not

× 1 is not adopted because it recalls more. It is the drive with no drug cut; adopting it as the model's recall drive rests on the absence of any recorded cut in an intact animal, and is decided after the result, against that source state.
