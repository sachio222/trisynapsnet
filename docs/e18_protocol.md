# E18 protocol: perirhinal depression of the size measured in slices, confined to the synapses active at study

Written 2026-11-24, before any E18 arithmetic or run. This file is not edited after it is committed; later changes go below as dated additions, each written before the step it covers.

## Question

Kirwan and colleagues (2012, Table 2, objects) tested three patients with bilateral hippocampal damage on the mnemonic similarity task (MST). They called 0.80 of repeats, 0.54 of lures and 0.28 of foils "old", so lures sat 0.26 above foils. With its hippocampus removed, the model's perirhinal familiarity module gives 0.027 above foils in E11 (vision-code input) and about 0.001 in E12 (layer II input, picture_lo, P3, foil anchor). E12 traced this to depression shared by every drawing: after a list, a never-seen foil keeps 10.5% of the familiarity cells' response.

E18 asks: if each viewing depresses only the synapses from inputs active at study onto the familiarity cells active at study, by the size measured for perirhinal long-term depression (LTD), does the module alone give lures the patients' excess over foils?

## The rule

- Model: E12's picture_lo path (vision code, perirhinal stage, lateral entorhinal layer II stage, E11b module setting s20) with E12's hippocampus files unchanged (`results/e12_{background,evaluation}_e12_lec_picture_lo.json`). picture_lo is the only E12 end where the hippocampus was scored and kept REC.
- One viewing at study multiplies every synapse from an active layer II input onto a familiarity cell whose rate at that viewing is above zero by (1 − d). Nothing else changes: same wiring, same threshold (the drive above which 20% of cells respond with initial weights), same 25% of cells plastic, nothing changes at test.
- d is the size, not a fitted value. Massey and colleagues 2008: 5 Hz stimulation for 10 min depresses rat perirhinal field EPSPs by 17 ± 4% at 60 min (n = 10). The two ends are d = 0.13 and d = 0.21. Nothing between them is run.
- Unit check, stated before use: the 17% is one field response after 3,000 pulses, not one 2 s viewing, so per viewing it is an upper end. It is used per viewing because the question fixes it so. The solve below reports the per-viewing size this module would need for the recorded repetition decrement, beside the ends, without running it.
- E12's η and its δ_cell calibration are not used.

## Measures

- **Emergent transfer ratio T** (physiology check). On a module with initial weights, one viewing of a studied drawing A, then the familiarity cells' summed loss of response to A's closer lure at level Ck, divided by their summed loss to A itself (Sawamura, Orban and Vogels's paradigm, as E11b's check S1). Pooled over the list's drawings that have closer lures. The same ratio for a foil gives T_foil. Recorded: 0.17 to 0.74 for related pictures at short lag, about 0 for an unrelated picture (`trisynapsnet-e17/results/e17_sources_specific_depression.md`).
- **δ_cell**: drop of the familiarity cells' summed rate at an immediate repeat, against E11's 0.44.
- **Shared loss after the list**: share of initial response kept by foils, repeats and lures after study.
- **Familiarity criterion**: E11's foil anchor, θ_F set so that 2.6% of background foils pass, on readouts P1, P2 and P3 separately. Never set on lures, never on evaluation lists.
- **Hippocampus-removed lure excess**: p(old | closer lure) − p(old | foil) with the hippocampus removed, on evaluation lists.
- **Full model**: rules A and B at the foil anchor, P1 to P3: REC, LDI and p(old | lure) against people's 0.786, 0.360 and 0.403 (Stark and colleagues 2013, ages 20 to 39).

## Order and stop rules

1. Arithmetic first, on synthetic layer II codes with the measured share (0.356), unrelated overlap (score 0.155) and C1 lure overlap (0.297), K = 710 inputs per cell, threshold at 20% responding. No model run. It gives δ_cell, foil loss after 128 drawings, T and the lure excess at both ends, and solves for the per-viewing d that gives δ_cell 0.44.
2. One list on one seed: background seed 0 (lists 0 to 7, for θ_F only, 512 foils) and evaluation seed 300 list 0, both ends. **Stop rule: if the hippocampus-removed lure excess is below 0.10 at both ends on every readout, stop** and report the probe.
3. Otherwise 3 evaluation seeds (300 to 302, every list), with θ_F from background seeds 0 to 9.
4. 10 seeds only if some end's 3-seed lure excess lies within 0.10 of 0.26 (0.16 to 0.36) on some readout.

At most 3 model processes at once.

## Predictions

- **P1.** δ_cell at both ends is far above 0.44 (near 1). A responding cell fires by a margin of about one drive sd (about 2 to 3% of its drive), so a 13% to 21% loss of its active synapses silences it.
- **P2.** After a list, foils keep less than half their initial familiarity-cell response at both ends. Depression stops on a cell only once the cell falls silent, and a cell falls silent after one or two drawings, so foils lose as repeats do.
- **P3.** Emergent T at C1 lies inside 0.17 to 0.74, and T_foil lies above 0.1, against about 0 recorded.
- **P4.** The hippocampus-removed lure excess is below 0.10 at both ends, so the stop rule is met at step 2.
- **P5.** Full model at the foil anchor: REC within 0.10 of 0.786 and p(old | lure) more than 0.15 below 0.403, under both rules.

## What is never fitted

T, d and θ_F are never set from p(old | lure), the lure excess or any lure answer. d takes only the two ends. T is measured, not set.
