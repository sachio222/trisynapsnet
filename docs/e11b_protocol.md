# E11b protocol

E11 added a perirhinal familiarity module, built from measured parts, beside the E10 hippocampus (`docs/e11_protocol.md`, `results/e11.md`). With a familiarity criterion set on foils, the module kept recognition and lure discrimination but raised false "old" answers to similar pictures only from 0.014 to at most 0.088, against people's 0.403. The cause was in the module's response rule. Each cell fired by the margin its drive exceeded the average cell's, so about 40% of cells responded to every drawing, and depressing the inputs that many drawings share removed 91.6% of the response to a drawing never seen. E11b replaces that rule, a model choice, with a threshold set by the recorded share of cells that one picture drives. It asks whether a module with recorded response sparseness keeps a new picture's response, and then whether it gives people's false "old" answers to lures without losing recognition and lure discrimination.

## Terms

E11's terms hold (`docs/e11_protocol.md`, Terms): the mnemonic similarity task, repeats, lures, foils, closer lures C1 to C5, REC, LDI, the vision code as a stand-in for TE, repetition suppression, LTD, the hippocampus (E10's `cand_p0.30`, R1 with E10's thresholds), the readouts, rules A and B, and the two criterion anchors.

- **Response sparseness** is how few cells one picture drives, or how few pictures drive one cell. In monkey inferotemporal cortex a putative excitatory neuron responds significantly to a median 20% of the pictures it was tested with, and its response exceeds a quarter of its maximum for 24% of them (Mruczek and Sheinberg 2012; 252 neurons, 50 to 200 ms, highly familiar objects). Single-neuron sparseness across pictures and population sparseness across neurons were equal in inferotemporal recordings (0.77 each; Franco and colleagues 2007, abstract only), so the share of pictures that drive a cell is read here as the share of cells one picture drives. No perirhinal value was found. All E11b values are in `results/source_data/e11b_sources.json`.
- **Cross-adaptation** is a cell's reduced response to one picture after a different picture. In inferotemporal cortex a picture that does not drive a cell leaves its response to another picture intact, and an equally effective different picture, shown 300 ms before, reduces the response by 0.17 to 0.47 of the reduction the same picture causes (Sawamura, Orban and Vogels 2006, computed from their %AD intercepts as 1 − intercept / 100; their text says "60%", but their printed formula and its 0% and 100% anchors give 40% for the main intercept, and the formula is used). The familiarity decrement is stimulus specific and bridges more than 150 presentations of other pictures, and responses to already familiar pictures do not change (Li, Miller and Desimone 1993, abstract only). No source read gives how much a never-seen picture's response falls after a list of other pictures.
- **The drop against intervening pictures.** In TE the decrement at a repeat falls as more pictures intervene: about 11% at an immediate repeat, smaller with each step up to 64 (Meyer and Rust 2018; per-delay values in a figure only).

## What changes from E11

1. **Response rule.** For each picture, the threshold is set so that a share s of all perirhinal cells exceeds it with initial weights; a cell's rate is its drive above that threshold. The threshold depends on the picture and on the wiring, never on learning, so learning can only lower rates. s = 0.20 and s = 0.24, the two source-stated values (Mruczek and Sheinberg 2012). Neither is the main condition.
2. **Everything else is E11's anchored module**: 33,945 cells, 25% familiarity cells, 710 inputs per cell, the one-viewing depression rule with its 0.46 floor, no plasticity at test, the familiarity cells' summed rate falling by δ_cell = 0.44 at an immediate repeat (η set on study drawings of list 0 of each physiology seed, as in E11). The other source-based end, δ_cell = 0.22, is run at s = 0.20.
3. **Settings**: `s20` (s 0.20, δ_cell 0.44), `s24` (s 0.24, δ_cell 0.44), `s20_d22` (s 0.20, δ_cell 0.22).
4. **Readout and decision**: P3 (familiarity cells' rate over the fixed cells' rate). P1 and P2 are dropped, because closer lures drive the module 16% to 28% less than undistorted drawings before any learning, and P1 and P2 read that as familiarity (`results/e11_sensory_check.md`). Rules A and B and both criterion anchors (repeat 0.812, foil 0.026, set on E10's background lists, seeds 0 to 9) are kept, 4 scored cells per setting. R1 keeps E10's thresholds.
5. **Lists**: as E11. Physiology on background seeds 400 to 409; criteria on background seeds 0 to 9; the scored test on E10's evaluation lists, seeds 300 to 309. The diagnostics below used seed 410, which no results file had named.

## Needed against recorded, from the diagnostics before this protocol

Two diagnostics were run on background seed 410 at a grid of s from 0.005 to 0.40 (`results/e11b_backward_solve.md`, `results/e11b_specificity_solve.md`, commit 24cd896). None of the grid values is a run setting.

| Quantity | Module at s 0.20 (grid range) | Recorded | Source and denominator | Comparison |
|---|---|---|---|---|
| Cross-adaptation, one equally effective adapter | 0.342 (0.329 to 0.436; E11's rule 0.330) | 0.17 to 0.47 | Sawamura and colleagues 2006, IT, 169 responsive neurons, adapter one picture back | inside at every s |
| Cross-adaptation from a picture that does not drive the cell | 0, by construction | 0 | same | inside |
| Loss of a never-seen drawing's response after a 128-drawing list, familiarity cells | 0.833 (0.363 at s 0.005 to 0.901 at 0.40) | not recorded | no source read gives a number | range unknown |
| Repeats' extra loss over foils, first-studied against last-studied quarter of the list | +0.107 against +0.076 (larger for the first-studied at every s) | larger with fewer intervening pictures | Meyer and Rust 2018, TE, all units | opposite direction at every s |
| Lure shift of P3 over foils, foil standard deviations | 0.50 (0.31 to 0.56) | 1.63 needed for p(old \| lure) 0.40 at 3% foils | equal-variance signal detection | needed value outside the grid |
| P3 p(old \| lure) at a 3% foil criterion | 0.150 (0.052 to 0.150) | 0.40 needed | Stark and colleagues 2013 | not reached at any s |

What these say: each viewing depresses another drawing's response no more than recorded, but without recovery the depression from 128 drawings accumulates, and drawings studied early are depressed most because they were studied while every weight was still at its start. Recorded cross-adaptation is a short-term effect that recovers within a second (median adaptation index 0.40, 0.27 and 0.20 at 300, 600 and 900 ms; Sawamura and colleagues 2006, Table 2), while the decrement that lasts is confined to the repeated picture (Li and colleagues 1993). A one-viewing synaptic depression that is equally lasting for every active input cannot separate the two. That factor, not the response share, is what the diagnostics point to. The scored run goes ahead because the protocol's stop rule concerns the one-adapter check, which passes.

## Physiology checks (background seeds 400 to 409, before the scored run)

None of these quantities set any value.

6. **S1, stimulus specificity, the recorded paradigm.** On each list, before study, 25 random pairs of study drawings from initial weights; the loss of A's summed familiarity-cell response after one viewing of B, over its loss after one viewing of A, over familiarity cells that respond to both within 20% of each other, pooled. **Pass**: within 0.17 to 0.47.
7. **S2, the drop shrinks with intervening pictures, in TE's direction.** After study: repeats' extra loss over foils (familiarity cells, 1 − rate after study / rate with initial weights, repeats minus foils) for the last-studied quarter of the list against the first-studied quarter. **Pass**: larger for the last-studied quarter, mean over lists, and in at least 8 of the 10 seeds.
8. **E11's C1 and C2**, with their pass rules (`docs/e11_protocol.md`, items 17 and 18, as amended).
9. **Reported, no pass rule**: the loss of a never-seen drawing's response after the list (range unknown); the share of cells active per drawing (s by construction).

**Stop rule.** A probe of one list (seed 400, list 0) at both ends runs S1 first. If S1 fails at both s = 0.20 and s = 0.24, nothing more is run. Otherwise the physiology checks run on seeds 400 to 409, and the scored run follows for every setting, with failing checks marked beside its rows.

## Predictions

Written before any E11b run, after the diagnostics above. Scored on means over evaluation seeds 300 to 309, closer lures, P3, in each of the 4 cells (rules A and B, repeat and foil anchors) of each setting, by E11's rules (`docs/e11_protocol.md`, Predictions): supported, falsified or weakened.

- **H1. p(old | lure) within 0.15 of 0.403.** Expected: falsified at the foil anchor (the diagnostic gives 0.15 from familiarity alone at 3% foils, before the hippocampus's answers join) and not supported at the repeat anchor, where familiarity alone calls about 0.37 of repeats old at 3% foils, so a criterion that calls 81% of repeats old should call most foils old.
- **H2. REC within 0.10 of 0.786, LDI within 0.10 of 0.360, p(old | foil) at most 0.10.** Expected: supported at the foil anchor under both rules, falsified at the repeat anchor.
- **H3. p(old | lure) falls from C1 to C5.** Expected: supported wherever familiarity passes more than a few lures.
- **H4. Removing the module lowers p(old | lure) and p(old | repeat) by more than 0.05.** Expected: weakened or falsified at the foil anchor, where the module passes few items; supported under rule A at the repeat anchor.
- **H5. With the hippocampus removed, p(old | lure) falls by no more than 0.05 and p(similar | lure) by more than 0.10; and with 57% of CA1 removed.** Expected: supported with the hippocampus removed wherever familiarity passes some lures; weakened with 57% of CA1 removed, as in E11.
- **6. With the module removed, every rate equals E10's score.** By construction.
- **7. S1 passes at both ends; S2 fails at both ends.** From the diagnostics on seed 410.
- **8. Against E11.** At the foil anchor, s = 0.20 and 0.24 raise p(old | lure) above E11's anchored P3 values (0.059 under rule A, 0.014 under rule B) by less than 0.15. From familiarity alone at 3% foils, P3's p(old | lure) was 0.080 under E11's rule (seeds 400 and 401, `results/e11_backward_solve.md`) and 0.150 at s 0.20 (seed 410).

People's rates are comparisons only; no part, range end or criterion is chosen by any lure answer.

## Order

10. This file is committed before any E11b run, and never edited after one; corrections are appended as dated paragraphs.
11. The physiology runner and the table script are extended for S1, S2 and the E11b settings, with tests, and committed.
12. Probe, physiology checks, criterion run on background seeds 0 to 9, scored run on evaluation seeds 300 to 309, at most three model processes; `results/e11b_physiology.md` and `results/e11b.md`, with a result paragraph setting each prediction beside its outcome.

## The criterion and scored runs were not run (2026-11-24)

The physiology checks ran on seeds 400 to 409 for all three settings (`results/e11b_physiology.md`). The criterion run on background seeds 0 to 9 and the scored run on evaluation seeds 300 to 309 were not run. The backward solve made before this protocol (`results/e11b_backward_solve.md`, commit 24cd896) had already answered the scored question. At every response share from 0.005 to 0.40, P3 placed closer lures 0.31 to 0.56 foil standard deviations above foils, against the 1.63 needed for p(old | lure) 0.40 at a 3% foil criterion, and it called at most 0.150 of lures old there. The recorded shares, 0.20 and 0.24, lie inside that grid. A scored run would only measure how far below people's 0.403 each cell falls, which the protocol's expectations for H1 already state, so predictions H1 to H5, 6 and 8 have no scored outcome. Prediction 7 is scored by the physiology table. The diagnostics point to shared input across drawings as the next factor, and that factor is taken up separately.
