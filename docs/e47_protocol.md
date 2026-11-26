# E47 protocol: the perforant path to CA3 at measured values only (the rat's synapse count and the measured potentiation), in place of the fitted potentiation

Written 2026-11-26, after the probes in `results/e46.md` and before any list named below is run.

## Question

Through E46 the model held one fitted value: entorhinal (perforant) synapses onto CA3 that potentiate were strengthened × 3, solved in E36 so that CA3 keeps the recorded share of lure similarity (hippocampal units keep 0.72 to 1.23 of what inferior temporal units keep; Jannuzi and colleagues 2026). That fit was made with 710 perforant synapses per CA3 cell, the rat's share of entorhinal cells applied to the model's smaller entorhinal layer. A rat CA3 cell has about 3,750 (Amaral and colleagues 1990, as quoted by Treves and Rolls 1992). On two probe lists, 3,750 synapses with the measured potentiation (× 1.567; McMahon and Barrionuevo 2002) recalled as well as the fitted setting. Does the model with both measured values keep the recorded share of lure similarity in CA3, and answer the task as the fitted model did, in all four input conditions and with the lesion arms?

## What changes from E38

| Part | E38 | E47 | Status |
|---|---|---|---|
| Perforant synapses per CA3 cell | 710 | 3,750 | Measured (rat). Keeping the count and not the share is a scaling choice: two model cells share 18% of their inputs where two rat cells share 3.5% |
| Potentiation of perforant synapses onto CA3 | × 3, fitted | × 1.567 | Measured (rat slices, field potential with mossy pairing; a lower bound for one synapse) |
| CA3 study and recall gains | set by search at 710 | set again by the same search | Fitted to the model's activity targets, as before |

Everything else is E38's: dentate drive at recall × 0.2, recurrent potentiation × 1.78, plateau rule `cand_p0.30`, lure spread across pairs, entorhinal overlap 0.07 and 0.19, mean lure keep 0.59 and 0.68, repeats as exact copies of the studied code (assumed, contradicted by recordings; unchanged here so that one thing changes at a time).

## Runs

Gains per overlap on background seeds 0 to 3, list 0. Background: seeds 0 to 4, 8 lists each, per overlap (thresholds). Evaluation: seeds 300 to 309, 8 lists each, 80 lists in each of four conditions. Seed 300 runs first as the short run. Arms: intact, no recurrent synapses, no CA3, no DG, 57% of CA1 removed. Two scorings, both written before these runs: the hippocampal signal R1 with the rule of E38, and the retrieval-strength readout B with the rule of E40 (lesion arms at intact thresholds). Script `scripts/e47_score.py`.

## What was seen before this was written

Two evaluation-type lists at overlap 0.07, keep 0.68, arms intact and no DG (`results/e46_pp_n3750_L1.567.json`): CA3 own-pattern overlap 0.41 (repeat) and 0.30 (lure); B medians 0.41 / 0.29 / 0.14; lures at the intact "old" level 0.20; no DG: B 0.28 / 0.22 / 0.09, nothing at the intact "old" level; the recall gain search stopped at 66.5 cells against 68.

## Predictions

1. **CA3 keep ratio** (the recording the fitted value was fitted to) inside 0.72 to 1.23 in all four conditions. Arithmetic from the probe: (0.30 − u) / (0.41 − u) over an input keep of 0.68, with u the unrelated overlap in CA3 of about 0.02 to 0.05, gives about 1.0 to 1.1 at overlap 0.07, keep 0.68.
2. **R1 scoring, intact:** REC 0.76 to 0.82 and foils old 0.02 to 0.04 (set by the scoring); at overlap 0.07, lures new at most 0.05 and old 0.30 to 0.42; at overlap 0.19, lures new at most 0.25.
3. **B scoring, intact:** REC 0.76 to 0.82; lures old 0.28 to 0.50 and new at most 0.20 at overlap 0.07; LDI 0.20 to 0.50 in all four conditions.
4. **Lesions under B, intact thresholds:** without the DG and without recurrent synapses REC falls by at least 0.10, and lures called new rise. Without the DG lures are not called old more often than similar (the DG patient's pattern is not expected).
5. **Lure bins:** 1 − p(old | lure) rises by less than 0.15 from bin 1 to bin 5 under both scorings.

## Stop rules

- S1: after seed 300 at overlap 0.07, if the CA3 keep ratio lies outside 0.6 to 1.4 at either keep, or REC under the R1 scoring is below 0.6, the remaining seeds stop and the failure is reported.
- S2: a gain that misses its target by more than 3% is reported with the run; the run goes on.
- S3: nothing is changed after seeing evaluation lists.

## Limits declared now

- Rat synapse count and rat slice potentiation in a model sized from human cell counts; no human values in hand.
- The readout B and both decision rules are assumed; familiarity is drawn at patients' strength.
- Repeats are exact copies.
- The no-CA3 arm lets entorhinal input alone fire CA1, against the model's own rule for intact CA1 (`results/e39_arms.md` section 6); it is reported and not used to judge the circuit.

## Addition, 2026-11-26 (after the protocol was committed, before any evaluation list was scored)

A correction to the status table, from the value ledger (`docs/ledger.md`, row 5.3). The size of one perforant synapse onto CA3 (0.607 units, 0.34 mV) is a model's prediction (Baker and colleagues 2011, Table 4; `dgrecall.PERFORANT_EPSP_MV`), not a recording. So the perforant path in this protocol holds two measured values (synapse count, potentiation) and one predicted value (unit size), and the title's "measured values only" overstates it. Nothing in the runs or predictions changes.
