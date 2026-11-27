# What the hippocampus model has: built and matched, built and not matched, known and not built

Checklist as of 2026-11-27, after E65. Each line names where the evidence sits. Grades on outside findings: A strong, B usable with a caveat, C weak (`docs/sources/`).

How to read the marks:

- **[x] Matched**: built, and an outcome the model produces agrees with a recording or patient that was not used to set it.
- **[~] Built, not checked**: the value comes from a recording, but no outcome has been checked against an independent one. Most of the model is here.
- **[!] Not matched**: built, and either the value is contradicted by recordings or an outcome disagrees.
- **[ ] Not built**: known from recordings or anatomy, absent from the model.

"In direction" means the change goes the recorded way but its size was not matched.

## Debug order

One item at a time, each by the backward chain on saved results first, range tests allowed, a run only to check a named link with predictions written first. After any fix, the nine matched items are rerun as a regression check before the next item.

1. CA3 completion (recurrent synapses, inhibition, pattern size, plateau probability). The varied-repeat failure ends here. Started: `results/e66.md`.
2. Repeats as varied presentations, once CA3 completes.
3. CA1 output noise and the CA1 lesion.
4. Partial DG lesion and the DG's repeat reliability.
5. Lure similarity across bins (the per-pair similarity from the vision network).
6. Familiarity from a perirhinal module in place of patients' numbers.
7. Unit and preparation mismatches (mossy, timing) as each item reaches them.

## Summary

| Region | Matched | Built, not checked | Not matched | Not built |
|---|---|---|---|---|
| Entorhinal input | 0 | 4 | 3 | 4 |
| Dentate gyrus | 2 | 4 | 4 | 5 |
| Mossy fibres | 0 | 5 | 3 | 1 |
| Perforant path to CA3 | 1 | 3 | 1 | 0 |
| CA3 cells | 1 | 6 | 1 | 1 |
| CA3 recurrent synapses | 2 | 4 | 3 | 1 |
| CA3 inhibition | 0 | 3 | 2 | 4 |
| Timing and brain state | 0 | 3 | 1 | 3 |
| CA1 | 1 | 3 | 4 | 3 |
| Beyond the hippocampus | 0 | 0 | 2 | 4 |
| Behaviour | 2 | 0 | 5 | 0 |

The pattern: most parts are built from recorded values, few outcomes have been checked part by part, and the checks that failed cluster in two places, CA3 completion and CA1's output.

## Entorhinal input

- [~] Overlap between unrelated pictures, 0.07 and 0.19 (ledger 2.4; Arc counts over minutes, used per picture).
- [~] Lure similarity, mean keep 0.59 and 0.68, and its spread across pairs (ledger 2.5, 2.6; recorded in monkey IT, used as entorhinal).
- [~] Lure bins from people's answers (ledger 2.9).
- [~] Share of units active, 6.2% (ledger 2.2; inside a recorded per-125 ms range).
- [!] Repeats shown as exact copies of the studied code (ledger 2.10). Recorded entorhinal input to the DG repeats at 0.18 to 0.40 run to run and 0.67 over five-run averages (Cholvin 2021, 2026; B). With repeats at 0.8 the lure match is lost (`results/e60.md`).
- [!] Which lure pair counts as most similar, from a vision network: it orders the MST bins at 0.20 of a full ordering (`results/e51.md`).
- [!] One code feeds DG, CA3 and CA1 (ledger 2.12); layers II and III send separate codes.
- [ ] Separate layer II (to DG and CA3) and layer III (to CA1) codes.
- [ ] Lateral and medial entorhinal cortex as separate inputs (lateral input repeats less reliably, 0.11 to 0.22 run to run; Cholvin 2026, B).
- [ ] Trial-to-trial noise in the entorhinal code.
- [ ] Perirhinal cortex as the source of object input (`results/source_data/perirhinal.md`, e10 branch).

## Dentate gyrus

- [x] Removing the whole DG moves lures from "similar" to "old" with repeats and foils kept, as patient BL does: in direction (`results/e52.md`, `e53.md`; BL in Baker 2016 and Mitchnick 2024, B). Size not matched: the model's ratio of old to similar is far above his 6.0.
- [x] The DG keeps lures apart: a lure shares 0.18 to 0.21 of its source's selected CA3 cells; human CA3/DG responds to a lure almost as to a new picture (Lacy 2011, B; Bakker 2008): in direction.
- [~] 2% of granule cells active per picture (ledger 1.4; a count over a session, used per event).
- [~] Feedback inhibition that levels off at 4% active (ledger 3.4; Braganza 2020).
- [~] 65% of firing events are bursts (ledger 3.8).
- [~] Cell count kept in proportion to CA3 and CA1 (ledger 1.1).
- [!] Half the DG removed changes nothing; graded evidence says lure discrimination falls with DG volume (Hanert 2019, Dillon 2017, B; `results/e54.md` to `e57.md`). The surviving cells fire in place of the lost ones.
- [!] The DG lowers how reliably a repeat comes back (input 0.8, output 0.59); recorded granule cells raise it (input 0.67 to 0.8, output 0.77 to 0.9; Cholvin 2021, 2026, B) (`results/e62.md`).
- [!] Wiring from entorhinal cortex: every unit to every granule cell, fixed random weights (ledger 3.1, assumed).
- [!] No dynamics: the active set is computed in one step (ledger 3.7, assumed).
- [ ] Hilar mossy cells and their loop. Read: potentiation at their synapses does not need the granule cell to fire, net effect on granule cells is inhibitory at rest, axons go mainly to distant granule cells (`docs/sources/dg_mossy_cell_loop.md`, A in slices, B for animals).
- [ ] Hilar interneurons, and their loss after ischaemia (Mody 1995, abstract only, C).
- [ ] Adult-born granule cells: removing them as well as the older cells delays discrimination of similar contexts (Nakashiba 2012, A).
- [ ] Learning at entorhinal-to-granule-cell synapses. Range-tested on paper: plain potentiation steadies repeats without sharpening them; with depression of silent inputs it never sharpens (`results/e61.md`, `e64.md`). No recorded value in the notes.
- [ ] Lateral rather than recurrent inhibition, as measured in the DG (Espinoza 2018, in `docs/sources/gamma_wta.md`).

## Mossy fibres (DG to CA3)

- [~] Only thorny CA3 cells receive them (ledger 4.2; Zheng 2026).
- [~] Facilitation over a granule cell burst (ledger 4.5).
- [~] Feedforward inhibition: delay 2.2 ms, duration 78.4 ms, thorny cells only (ledger 4.7 to 4.10).
- [~] Weakened to 0.756 by acetylcholine at study (ledger 10.2).
- [~] Spread of weights (ledger 4.4, assumed, no source).
- [!] 280 inputs per CA3 cell: about 500 times a human's connection probability (ledger 4.1).
- [!] 9.6 mV per input: a slice value with inhibition blocked, used in a living animal (ledger 4.3).
- [!] Drive at recall × 0.2: the largest cut under a drug, used as the normal recall drive (ledger 4.12).
- [ ] Plasticity at mossy fibre synapses onto CA3 cells and interneurons (search results only, not read).

## Perforant path to CA3

- [x] CA3 keeps 0.89 to 1.05 of the lure similarity that IT units keep, inside the recorded 0.72 to 1.23 (`results/e47.md`; Jannuzi 2026).
- [~] 3,750 synapses per CA3 cell, the rat's count (ledger change, E47).
- [~] Potentiation × 1.567 (ledger change, E47).
- [~] Feedforward inhibition at 0.85 of the mean input, reduced to 0.68 at recall (ledger 5.7, 5.9; Robert 2025).
- [!] Unpotentiated synapse 0.34 mV is a model's prediction (ledger 5.3); a recording gives 0.3 ± 0.1 mV, so the value agrees but the cited basis is wrong.

## CA3 cells

- [x] Athorny cells take no part in DG-driven stored patterns, as their recorded lack of mossy input implies (e10 diagnostic 2a01a34; Zheng 2026).
- [~] Thorny 76%, athorny 24% (ledger 6.1).
- [~] Thresholds and their spread by type (ledger 6.2 to 6.4).
- [~] Membrane time constant 50 ms (ledger 6.5).
- [~] Firing rate rule and highest rates (ledger 6.6, 6.8).
- [~] Athorny onset burst and its 500 ms rearm (ledger 6.10, 6.11).
- [~] Output window 54.4 ms (ledger 6.13).
- [!] Stored pattern of 2% of cells: recorded per-event shares are about 1% (mouse) and 0.54% (human) (ledger 1.5).
- [ ] Athorny cells leading sharp-wave bursts (Hunt 2018): no sharp waves in the model.

## CA3 recurrent synapses

- [x] Without the DG, CA3 still gives distinct patterns for unrelated inputs (Hu 2025, C) with fewer cells active (Sasaki 2018, A) (`results/e44.md`).
- [x] A circuit-readable "this is the stored picture" signal exists with the DG and vanishes without it (`results/e49.md`): matches the direction of the DG patient's error.
- [~] Connection rates by type pair (ledger 7.1; Sammons 2024).
- [~] Unpotentiated synapse 0.56 mV (ledger 7.3).
- [~] Potentiation × 1.78 (ledger 7.4; 300 pairings in a slice, used for one viewing).
- [~] Plateau rule (ledger 7.6).
- [!] Plateau probability 0.30, above the recorded 0.05 to 0.09 (ledger 7.7).
- [!] Recall does not complete: an exact copy brings back 0.41 of its stored pattern, a repeat at 0.8 brings back 0.35, and recall rises evenly with similarity (`results/e65.md`). Recorded: a second visit to a box gives a CA3 overlap of 0.81 after one 6-minute exposure; 70% of monkey hippocampal units that answered a picture answer its repeat (`docs/sources/one_shot_completion.md`). This is the part the current chain ends at.
- [!] Without the DG, similar contexts should overlap in CA3 as much as one context seen twice (Niibori 2012, B); in the model they stay apart (`results/e44.md`).
- [ ] Sharp-wave replay after study.

## CA3 inhibition

- [~] Delay 2 ms, decay 6.9 ms (ledger 8.2, 8.3).
- [~] Athorny cells receive 1.83 times the inhibition (ledger 8.6; synapse counts used as strength).
- [~] Gains fitted to the stored pattern size (ledger 8.4, 8.5).
- [!] One pooled, linear inhibition for every cell (ledger 8.1, assumed).
- [!] Inhibition per firing cell is 1.6 times recurrent excitation; recordings give 1.4 to 5 (mouse) and 20 to 70 (rat) (`results/e44.md`).
- [ ] Interneuron types: basket, axo-axonic and dendrite-targeting cells (`docs/sources/ca3_inhibition_circuit.md`).
- [ ] Whether CA3 inhibition is lateral or recurrent: unmeasured in CA3 (same file).
- [ ] Winner selection by the timing of inhibition within a gamma cycle (`docs/sources/gamma_wta.md`).
- [ ] Silent cells receiving twice the inhibition of firing cells during sharp waves (Hájos 2013).

## Timing and brain state

- [~] 2 ms step and 8.7 ms decay of excitatory currents (ledger 9.1, 9.2).
- [~] Acetylcholine factors at study (ledger 10.1 to 10.7).
- [~] Study and recall windows of 56 ms (ledger 9.3).
- [!] A 56 ms window, one theta half-cycle of a running rat, stands for a 2 s viewing by a person (ledger 9.3).
- [ ] Theta and gamma rhythms (ledger 9.4).
- [ ] Sharp-wave ripples and consolidation after study.
- [ ] Carry-over from one picture to the next (ledger 9.6).

## CA1

- [x] CA1's returned signal grades with how similar a lure is to its source (`results/e39_arms.md`); human CA1 responds in a graded way (Lacy 2011: repeat −0.50, high-similarity lure −0.40, low −0.21, new +0.03; B): in direction.
- [~] At recall CA3 alone fires CA1 (ledger 11.6; Takahashi and Magee 2009).
- [~] Plateau gain × 1.30 (ledger 11.7; Bittner 2015).
- [~] 0.5% of cells active (ledger 1.6).
- [!] 57% of CA1 removed changes nothing; patient BR, with CA1 about 57% smaller, calls 42% of repeats and 68% of lures "new" (`results/e58.md`; Mitchnick 2024, B).
- [!] CA1 output carries no noise: losing 57% of cells costs lures 4% of their discriminability, against 42% in BR (`results/e59.md`).
- [!] CA1 with CA3 removed fires from entorhinal input alone, against the model's own rule and recordings (ledger 11.9).
- [!] CA3-to-CA1 connection probability 0.6 and an unbounded return path, both from a model (ledger 11.4, 11.8).
- [ ] Trial-to-trial variability of CA1 cells.
- [ ] CA1 inhibition.
- [ ] What the direct entorhinal input adds: lesioning it widens CA1 place fields by 41% and cuts spatial information by 34% (`docs/sources/ca1_direct_route.md`).

## Beyond the hippocampus

- [!] Familiarity is computed from patients' behaviour, independent of recall (ledger 12.5 to 12.7); its rule for lures is contradicted at repeats (1.00 against 1.42; `results/e51.md`).
- [!] The decision rule (recalled, then old or similar) is assumed and its criteria fitted (ledger changes, E52). The CA1 patient supports its order: with her perirhinal cortex intact, familiarity did not rescue the repeats she failed to recall (`results/e58.md`).
- [ ] Perirhinal cortex: signals a picture seen once by weaker firing, through long-term depression; its damage lowers familiarity and leaves recollection (`results/source_data/perirhinal.md`).
- [ ] Lateral prefrontal cortex: lesions lower familiarity estimates by 17% to 30% (`docs/sources/decision_stage.md`).
- [ ] Parietal decision signals: step-like recollection in angular gyrus, graded familiarity in intraparietal sulcus (same file).
- [ ] CA2 and subiculum.

## Behaviour (Mnemonic Similarity Task)

- [x] People's answers predicted on 320 unseen lists at four conditions, 16 of 16 predictions held (`results/e52.md`, `e53.md`). Holds only with repeats as exact copies (`results/e60.md`).
- [x] Removing the DG gives the DG patient's error in direction (see Dentate gyrus).
- [!] Repeats are never called "new" (0.00 against people's 0.04).
- [!] Lures called old do not fall with similarity: 0.43 to 0.40 across bins, people 0.66 to 0.18 (`results/e52.md`).
- [!] Half-DG and CA1 lesions do not match their patients (see above).
- [!] The DG patient calls foils old 17% of the time against 4% in controls; the model without the DG gives 0% to 5%.
- [!] At high overlap and low lure similarity, a quarter of lures come out "new" against people's 0.08 (`results/e53.md`).

## Lesions against patients

| Lesion | Patient or animal | Status |
|---|---|---|
| Whole DG | BL, about half the DG; rats with 74% to 95% loss | Matched in direction |
| Half the DG | BL; 15 patients with DG 16% smaller | Not matched |
| CA1, 57% | BR | Not matched; cause named (CA1 output without noise) |
| CA3 recurrent synapses | none read | Not tested under the current rule |
| CA3 removed | none read | Arm contradicted (ledger 11.9) |
| Hippocampus removed | Kirwan 2012 patients | Familiarity alone answers by construction; not a test |
