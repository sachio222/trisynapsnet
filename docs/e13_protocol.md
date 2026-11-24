# E13 protocol: does a measured CA3 property make CA3 complete similar drawings as fully as recorded CA3 does?

Written on 2026-11-24, before any E13 run. This file is never edited after the first run; later changes are appended as dated additions.

E10's hippocampus (`cand_p0.30`) answers the mnemonic similarity task close to people on two of three measures and far from them on the third. E12 ruled out three explanations for the third: perirhinal familiarity, raising the overlap between a lure and its studied drawing, and lowering the "old" threshold (`results/e12.md`). What is left is the signal. CA3 returns a similar drawing's stored pattern only weakly: a C1 lure's final CA3 state overlaps its studied drawing's stored pattern by 0.31, against 0.55 for a repeat (`results/e12_completion_solve.md`). E13 asks whether one CA3 part, set at a value a source reports, closes that gap while keeping the other two measures.

## Terms

- **Mnemonic similarity task (MST).** People study pictures, then answer "old", "similar" or "new" to repeats, lures (similar pictures) and foils (new pictures). REC = p(old | repeat) − p(old | foil). LDI = p(similar | lure) − p(similar | foil). Young adults score REC 0.786 and LDI 0.360, and call 40.3% of lures old (Stark and colleagues 2013, Table 2, ages 20 to 39; p(old | repeat) 0.812, p(old | foil) 0.026).
- **E10's hippocampus.** `cand_p0.30`, as scored in E10 (twenty-fifth amendment): evaluation seeds 300 to 309 give REC 0.75, LDI 0.34 and p(old | lure) 0.015. Its entorhinal input is the vision network's code; no layer II stage is installed (`foundations.LAYER2 = None`).
- **R1.** The cosine between the code CA1 returns and the test drawing's own code. "Old" above the old threshold, "new" below the new threshold, both set on background lists to people's p(old | repeat) 0.812 and p(new | foil) 0.820.
- **Closer lures C1 to C5.** Distorted copies of a studied drawing at five levels, C1 the most similar (E8b). **Other-drawer lures** are other people's drawings of a studied character.
- **Overlap score.** E10's Arc similarity score, (ratio − 1) / (1/p − 1), where ratio is the share of cells two patterns have in common over chance and p is the active share: 0 for independent patterns, 1 for identical ones (Vazdarjanova and Guzowski 2004).
- **CA3 completion.** The symmetric overlap |A ∩ B| / max(|A|, |B|) of a test drawing's final CA3 state with its studied drawing's stored pattern. With 2% of CA3 active it is within 0.02 of the overlap score.
- **Normalised completion.** (completion of the changed input − completion of an unrelated input) / (completion of the same input − completion of an unrelated input). For recorded Arc data the three are the A/A′, A/B and A/A scores; for the model they are the lure's completion, chance (the share of CA3 active, 0.02) and the median repeat's completion.
- **Normalised input overlap.** The same ratio for the input: (overlap of the changed input with the original − overlap of unrelated inputs) / (1 − overlap of unrelated inputs). In the model the input is the vision code (unrelated drawings 0.373 on background seed 410).
- **Lure signal, M2.** (mean R1 of closer lures − mean R1 of foils) / sd of R1 over closer lures. E10 gives 0.87 on evaluation lists. People's rates imply z(0.403) − z(0.026) = 1.69 at the old criterion, with lure and foil spreads taken as equal.
- **Repeat signal, M3.** (mean R1 of repeats − mean R1 of foils) / sd of R1 over foils. People's rates imply z(0.812) − z(0.026) = 2.83.
- **Lure-to-repeat gap, M4.** (mean R1 of repeats − mean R1 of closer lures) / sd of R1 over closer lures. People's rates imply z(0.812) − z(0.403) = 1.13. A model whose lures complete as fully as repeats loses LDI, so M4 bounds M2 from above.

## Step 0. Baseline: E10 reproduces exactly

1. The E13 branch (`e13-ca3-completion`) is cut from `e12-entorhinal` at 7c9a3ca. E10's runner is run with no layer II stage: `python scripts/e10_scored.py --run evaluation --arm 1 --seeds 1 --lists 1 --out results/logs/e13_baseline`, which is evaluation seed 300, list 0, every arm, `cand_p0.30`'s rules and gains.
2. **Check.** Every readout of every arm (`signal`) and every CA3 log (`ca3`) for the list's items equals the first items of seed 300 in `results/e10_evaluation_n128_d1_cand_p0.30.json`, value for value. Script: `scripts/e13_baseline_check.py`; result `results/e13_baseline.json`.
3. **Stop rule.** Any difference stops E13 until its cause is found and fixed.

## Step 1. The input change matched before CA3 is compared (arithmetic)

4. **Recorded side.** For each recorded CA3 completion source, the input change between its two conditions in the model's units, beside CA3's own change in the same study: Vazdarjanova and Guzowski 2004 (Arc, A/A, A/A′, A/B); Lee, Yoganarasimha, Rao and Knierim 2004 and Neunuebel and Knierim 2014 (local and global cue rotation, CA3 against CA1 and DG); Leutgeb and colleagues 2004 and 2007 (rooms, box shapes and morphs); Guzowski, Knierim and Moser 2004 (review of CA3 and CA1 against input change). Values already read are in `results/source_data/e12_sources.json` (group `ca3_completion`); the input side is collected into `results/source_data/e13_sources_inputs.json`. A row's input overlap is a number a read source reports, or a number computed from a source's own numbers with the arithmetic shown. Where no source gives the input change, the row says "unknown" and gives only the bounds the sources allow.
5. **Proxy row, declared now.** If Guzowski, Knierim and Moser 2004 describe CA1's output as changing roughly in proportion to its input, CA1's normalised overlap in the same animals is reported as a proxy for the input change, and labelled a proxy. It is never the only row a verdict rests on.
6. **Model side.** From E10's scored evaluation files (seeds 300 to 309, every list, intact arm), each closer lure's and other-drawer lure's normalised vision-code overlap with its studied drawing is paired with its CA3 completion, and the curve of normalised completion against normalised input overlap is tabulated in bins. The vision codes are rebuilt with E10's own list and lure generators; no model is run. DG's overlap (`dg_paired_overlap`) is reported beside it. Repeats give the point at input 1.
7. **Needed against recorded.** One row per source: recorded normalised CA3 completion, recorded input change (or its bounds), the model's normalised completion at that input, and the difference. Script `scripts/e13_matched_input.py`; result `results/e13_matched_input.md`.
8. **Stop rule.** If, for every source whose input change is known or bounded, the model's normalised completion at that input lies at or above the recorded value less its stated reading error, the model does not under-complete against the record, and steps 2 to 4 are not run.

## Step 2. Which measured CA3 part sets completion (work backwards)

9. Each part below is set at both ends of its source-stated range, one part at a time, on the full `cand_p0.30` model. Every other part keeps E10's value. A value inside a range is never run; where the probe curve between the ends crosses the needed lure signal, the crossing is reported as the needed value beside the range.

| Part | E10 value | Ends run | Source of the ends |
|---|---|---|---|
| Recurrent unitary weight | 0.56 mV (rat, about 22 °C) | × 0.482 (0.27 mV, rat at about 34 °C) and × 1.554 (0.87 mV, mouse) | Guzman and colleagues 2016, Table S1; Watson and colleagues 2025 (preprint), mouse 0.87 ± 0.14 mV, human 0.80 ± 0.16 mV |
| Recurrent connection probability | about 61 connected active partners (0.92%) | × 1.0 (0.92%, measured) and × 1.598 (1.47%, corrected) | Guzman and colleagues 2016; Watson and colleagues 2025, "corrected connection probability was 1.47%" |
| Recurrent connections by type | Sammons and colleagues 2024 rates | Watson, Vargas-Barroso and Jonas 2025 rates (`rates_watson`) | both multipatch studies (E10 change 6) |
| Recurrent one-shot potentiation | × 1.78 | × 1.55 and × 3.19 | Mishra and colleagues 2016; Debanne, Gähwiler and Thompson 1998 (E10 `ltp_low`, `ltp_high`) |
| Perforant potentiation (retrieval drive) | × 1.567 | × 1.321 | McMahon and Barrionuevo 2002 (E10 `ltp_low`) |
| Feedback inhibition onto athorny cells | × 1.83 of a thorny cell | half and twice | Zheng and colleagues 2026 perisomatic synapse counts (E10 `apool_half`, `apool_double`) |
| Feedback inhibition at recall | recall gain set to the 68-cell target | study gain / 0.86 | Humphries 2023, perisomatic IPSC cut by 13.98% under acetylcholine (E10 `inh0.86`) |
| DG against perforant drive at retrieval | mossy input at recall as at study, facilitated over the burst | ends from `results/source_data/e13_sources_parts.json` (group `mossy_at_retrieval`), stated in an addition before the probe runs; if the sources give only silencing with retrieval intact, the low end is mossy input and its feedforward inhibition at 0 at recall | Lassalle, Bataille and Halley 2000; Lee and Kesner 2004; others the collection finds |
| CA3 threshold spread | log-sd 0.727 (thorny), 0.814 (athorny), from interquartile ranges | 0.558 and 0.421, from standard deviations (`spread_watson`) | Linaro, Levy and Hunt 2022; Watson, Vargas-Barroso and Jonas 2025 (E10 change on spread) |

10. The recurrent weight and the connection probability act on the same product, the expected recurrent input. Both are applied by scaling the recurrent wiring scale (`foundations.recurrent_scale`) at study and at recall alike.
11. A last probe sets every part at the end that raised M2 in its own probe, all at once. It bounds what the listed parts can do together.

## Step 3. Probes on one list, then a few seeds

12. **Probe list.** Background seed 9, list 0, with closer lures: E10's timed list, used by no gain and no score. Arm: intact. For each probe the CA3 study and recall gains are set again on background seed 0, list 0, to E10's targets (68 stored cells at study; 68 cells at recall without the encoding state), as `scripts/e10_candidate.py --probe` does. The baseline probe is run twice: with E10's own gains and with gains set this way, so the effect of the one-list gain setting is visible.
13. **Measures per probe.** CA3 completion of the median repeat and the mean closer lure by level; normalised C1 completion; cells active at recall; M2, M3 and M4.
14. **Stop rule for one part.** A probe goes on to the few-seed check only if M2 ≥ 1.39, M4 ≥ 0.83 (each within 0.30 of people's implied value), and M3 is at least 80% of the baseline probe's M3. A part whose two ends both move M2 by less than 0.10 from the baseline probe is reported as not setting completion in this model, and is left out of the combined probe.
15. **Stop rule for the combined probe.** If the combined probe of item 11 gives M2 below 1.39, no combination of the listed parts at source-stated ends closes the lure signal; step 4 is not run, and E13 reports the shortfall in lure sd.
16. **Few seeds.** For a probe that passes item 14: R1 thresholds set on background seed 0, lists 0 and 1, with E10's young-adult targets, and scored on evaluation seed 300, lists 0 and 1 (closer lures). It goes on to full seeds only if p(old | lure) ≥ 0.253 (E10's H4 limit) and REC and LDI are within 0.10 of people's.
17. **Full seeds.** Background seeds 0 to 9 (R1 thresholds), evaluation seeds 300 to 309, every E10 arm, scored by E10's table code against people's REC, LDI and p(old | lure).
18. At most three model processes at once. A run whose answer the stop rules already give is stopped.

## Step 4. The familiarity module's shared depression

19. In E12's module a never-seen foil keeps 10.5% of its response after a list, because homosynaptic depression on a dense input weakens synapses that every drawing shares (`results/e12_lure_overlap_solve.md`, section 5). Every recorded bound read puts the shared loss under about half. The module is changed only if a read source gives a recorded mechanism that confines the depression to the repeated stimulus, and both ends of a recorded range for the shared loss (`results/source_data/e13_sources_parts.json`, group `stimulus_specific_depression`). The change is then run at both ends with E12's picture_lo module on the same lists. Otherwise it is recorded as open in `results/e13.md`, with what was searched.

## Predictions (made before any E13 run)

- **Q0.** The baseline check passes with every value equal.
- **Q1.** For Vazdarjanova and Guzowski's A/A′, the model's normalised CA3 completion at the matched input lies more than 0.10 below the recorded 0.73 if CA1's change is taken as the input change, and the row without the proxy can only be bounded.
- **Q2.** No single part at either end reaches M2 ≥ 1.39 on the probe list.
- **Q3.** Of the parts, the DG against perforant drive at retrieval moves M2 the most.
- **Q4.** The combined probe raises M2 above the baseline probe but either stays below 1.39 or drops M3 below 80% of the baseline's.
- **Q5.** The module's shared depression stays open: no read source gives both a confining mechanism and both ends of the shared loss.

## Addition 1, 2026-11-24, after the baseline, the model curve and eleven single-part probes

What was seen before this was written: the baseline check passed (`results/e13_baseline.json`); the model curve is in `results/e13_model_curve.json`; on the probe list the baseline probe gives M2 0.76, and the recurrent weight at both ends, the corrected connection probability, both ends of recurrent potentiation, the low end of perforant potentiation and half the athorny feedback inhibition each move M2 by less than 0.03. The remaining single-part probes were still running.

20. **Plateau share, added to the table of item 9.** E10's one-shot rule potentiates every eligible input of a stored cell that has a plateau, with probability p per drawing; `cand_p0.30` uses p = 0.30, above the recorded 0.05 to 0.09 (Li and colleagues 2024; Balind and colleagues 2026; Dong, Madar and Sheffield 2021; E10 change 27). Run: p = 0.05 and 0.09, the recorded ends. Run as a bound and labelled as one, never as a candidate: p = 1, every stored cell potentiating every eligible input, the largest one-shot change the rule allows. A bound that leaves M2 below 1.39 rules out the one-shot size as the fix.
21. **The encoding state at recall, added to the table of item 9 under the DG against perforant balance.** E10's measured cholinergic factors (recurrent × 0.424, mossy × 0.756, perforant × 0.645) act at study only; E10 declared the same factors at recall as well as a range (`ach_recall`, E10 eighth amendment). Run once, with recall at the study gain as E10 does for that range.
22. The mossy drive at retrieval (item 9) is still run only after its ends are stated in a further addition.

## Addition 2, 2026-11-24, the mossy drive at retrieval, before it runs

What was seen before this was written: every single-part probe of item 9 and addition 1 except this one has run; on the probe list none moves M2 by more than 0.04 from the baseline probe's 0.76, including the plateau-share bound p = 1 (0.77). Sources: `results/source_data/e13_sources_parts.json`, group `mossy_at_retrieval`.

23. No source read measures a weaker dentate drive at retrieval than at encoding in an intact animal; granule cells were less active in a novel than a familiar context (Hainmueller and Bartos 2018, direction only). Retrieval is recorded intact while dentate output is cut: pharmacogenetic silencing of granule cells lowered the mossy-relayed CA3 field potential by about 80% (8-OH-DPAT) or about 60% (Npy1r agonist), with the direct entorhinal component unchanged, and trace fear recall was intact (Madroñal and colleagues 2016, mouse). So the ends run are mossy excitation and its feedforward inhibition at recall × 0.2 and × 0.4, with E10's × 1 as the other end. The × 0 of item 9 is replaced by × 0.2: a source gives the size of the cut. The recall gain is set again with that drive (item 12).
