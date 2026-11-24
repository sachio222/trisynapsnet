# Familiarity needs similar drawings to stay similar, and the measured layer II keeps too little of it

Built by `scripts/e12_lure_overlap_solve.py` on files already written; no model run. Written on 2026-11-24, after the picture_lo scored run and before any event_lo or event_hi score was read.

At picture_lo the module called 0.4% to 2.3% of closer lures old in every foil-anchored cell (people 40.3%). Layer II lowered the overlap between unrelated drawings from the vision code's 0.373 to 0.155, but it also lowered a C1 lure's overlap with its studied drawing from 0.698 to 0.297. This file works out how much lure overlap the module would need, what the per-cycle code will give, and which part of the chain removes it.

## 1. The lure overlap the module needs

For each evaluation seed, the familiarity signal of each closer-lure level is expressed as a shift from the foils' mean in foil standard deviations. A line is fitted through foils (at the unrelated overlap, shift 0), the five lure levels (at their layer II overlaps from the two-stage solve) and repeats (overlap 1). The needed shift is the one at which 40% of a lure distribution shaped like the foils passes the foil-anchored criterion (2.6% of foils old).

| Readout | Needed shift (foil sd) | C1 shift now | Repeat shift | Needed layer II lure overlap, mean ± sd over seeds |
|---|---|---|---|---|
| P1 | 2.10 | -0.10 | 0.27 | 5.309 ± 0.828 |
| P2 | 1.43 | -0.44 | 2.80 | 0.691 ± 0.024 |
| P3 | 1.34 | -0.47 | 3.11 | 0.636 ± 0.018 |

| Familiarity cells' mean rate | repeat | foil | C1 lure | C5 lure |
|---|---|---|---|---|
| initial weights | 1.469 | 1.466 | 1.471 | 1.471 |
| after the list | 0.075 | 0.154 | 0.167 | 0.173 |

After one list, a never-seen foil keeps only 11% of its initial response. Repeats keep 5%. Closer lures keep slightly more than foils, so the module rates them less familiar than drawings never seen (C1 shift −0.47 foil sd in P3). Most of the depression is shared by every drawing, as E11b found with the vision code, and it is larger here. An item's loss then tracks how much it overlaps the whole studied list more than how much it overlaps its own source. The distorted lures share less of that common part. The line in the table above takes the lure levels at face value, so its needed overlap mixes the two effects: overlap with the source and overlap with the whole list.

C1 lures now overlap their studied drawing by 0.297 in layer II. With the unrelated overlap held at 0.155, the module would need about 0.64 (P3). That is about two thirds of the way from unrelated drawings to an exact repeat, against the vision code's 0.70 at a 0.37 unrelated overlap.

## 2. Prediction for event_lo and event_hi, before their scores

| Condition | Per-event unrelated overlap | Per-event lure overlap C1 / C5 | Union unrelated overlap (K1) |
|---|---|---|---|
| event_lo | 0.027 | 0.082 / 0.045 | 0.155 |
| event_hi | 0.047 | 0.126 / 0.075 | 0.148 |

The per-cycle code decorrelates lures as much as the picture code does, and more. Its C1 lure overlap, 0.08 to 0.13, is about three times its unrelated overlap but far below the needed value. Prediction, written before the event scores: in the foil-anchored cells p(old | lure) stays below 0.10 at both event conditions, and H1 is falsified there.

## 3. The threshold map against the simulated stages

| Case | Input overlap | Shares | Arithmetic | Simulated |
|---|---|---|---|---|
| single stage, 7.5%, k 400 | 0.373 | 0.075 | 0.153 | 0.165 |
| single stage, 7.5%, k 400, C1 lure | 0.698 | 0.075 | 0.387 | 0.358 |
| two stages, picture_lo | 0.373 | 0.417, 0.356 | 0.150 | 0.155 |
| two stages, picture_lo, C1 lure | 0.698 | 0.417, 0.356 | 0.318 | 0.297 |
| two stages, cycle_lo | 0.373 | 0.034, 0.028 | 0.021 | 0.027 |
| two stages, cycle_lo, C1 lure | 0.698 | 0.034, 0.028 | 0.087 | 0.082 |

The map uses only the pair overlap and the share. It tracks the simulations closely enough to rank the causes below.

## 4. One row per candidate cause

| Candidate | What it would need | Value in the model | Recorded range |
|---|---|---|---|
| The vision code's own lure overlap (both stages kept) | C1 lure overlap 0.971 in the vision code | 0.698 | see `e12_sources.json` addendum (similarity preservation) |
| No perirhinal stage (one stage from the vision code) | lure overlap 0.64 | one stage at share 0.075 gives unrelated 0.155 and C1 lure 0.387 (arithmetic) | TE projects to entorhinal cortex mainly through perirhinal cortex (Suzuki and Amaral 1994b) |
| In-degree of a random stage | lure overlap 0.64 at unrelated 0.155 | C1 lure 0.32 (k 10), 0.34 (k 25), 0.33 (k 50), 0.34 (k 100), 0.35 (k 200), 0.36 (k 400), 0.35 (k 800), 0.35 (k 1600) across 10 to 1,600 inputs (one stage, simulated) | no recorded in-degree (`e12_sources.json`, not found) |
| Random wiring itself: a stage that keeps more of a pair's drive correlation | drive correlation 0.846 between a lure and its source entering layer II | the perirhinal stage passes on 0.490 (arithmetic) | see addendum |

Reading the rows: in-degree barely moves the lure overlap, and dropping the perirhinal stage, which anatomy does not allow, would not reach the need either. What would reach it is a vision code whose lures overlap their sources far more than 0.70, or relay stages whose wiring keeps similar inputs on the same cells instead of drawing inputs at random. The next step is the recorded similarity preservation in perirhinal cortex, TE and LEC (source search running), not a run.

<!-- shared depression: begin -->

## 5. A fifth candidate: depression shared by every drawing

Built by `scripts/e12_shared_depression_solve.py`, arithmetic on the picture_lo evaluation files.

In the module, homosynaptic depression weakens a synapse whenever its input and its cell are both active during a studied drawing. With a dense input, a never-seen drawing uses synapses that earlier drawings already weakened, so it loses response too. After one list the familiarity cells keep, of their initial rate: repeats 5.1%, foils 10.5%, C1 lures 11.3%, C5 lures 11.8%. The foils' rates also spread more after the list: their coefficient of variation is 0.061 with initial weights and 0.183 after.

**Chance arithmetic.** The share of a never-seen drawing's active synapses onto responding cells that a 128-drawing list has already depressed at least once is 1 − (1 − a × 0.20)^128:

| Input | Share active a | Share already depressed |
|---|---|---|
| vision code (units with a positive value) | 0.062 | 0.798 |
| cycle_lo | 0.028 | 0.506 |
| cycle_hi | 0.075 | 0.856 |
| picture_lo | 0.356 | 1.000 |
| picture_hi | 0.699 | 1.000 |

At the picture shares, nearly every synapse a foil uses has been depressed. Even per cycle, half or more have. So with homosynaptic depression and a list of 128 drawings, most of the loss is shared at any recorded share, and the denser the input, the more of it is shared.

**Picture-specific depression.** If a viewing lowered only the response to that drawing, and to others in proportion to their overlap with it above chance, foils would keep their initial rates and spread. With δ = 0.44 at test, a repeat would then shift by 7.3 ± 0.3 foil sd (initial foil spread of each seed). A lure at overlap o would shift by that much × (o − u)/(1 − u), with u = 0.155.

| | Value (mean ± sd over seeds) |
|---|---|
| p(old \| lure), C1 at the current overlap 0.297 | 0.233 ± 0.015 |
| p(old \| lure), C5 at 0.218 | 0.080 ± 0.003 |
| lure overlap needed for p(old \| lure) 0.40 | 0.352 ± 0.008 |
| event_lo (initial spread assumed equal to picture_lo's), C1 at 0.082 | p(old \| lure) 0.062 |
| event_hi (initial spread assumed equal to picture_lo's), C1 at 0.126 | p(old \| lure) 0.090 |

So with shared depression removed, the current layer II lure overlap (0.30) would come close. Picture-specific depression needs 0.35, against the 0.64 that the fitted line asks for with shared depression in place. Of the five candidates, this one moves the outcome furthest at the current overlap. Two limits:

- δ at test after a whole list is taken at the immediate-repeat value, 0.44, which is an upper end. Meyer and Rust 2018 show the decrement falling with the number of intervening images only in a figure, so the lower end is unknown until it is read.
- A rule that depresses only picture-specific responses is not yet a measured synaptic rule. Its basis has to come from recorded responses to never-seen images late in a session (Koyano and colleagues 2023: a new set introduced mid-session "initially elicited strong sustained responses"; Li, Miller and Desimone 1993: the decrement "was stimulus specific"). It also needs a mechanism that keeps it picture-specific with dense input.

**Recorded bounds on the shared loss** (`e12_sources.json`, group novel_response_session):

- No source read reports the response to never-seen images by their position in a session.
- The decrement is stimulus-specific: "The decrement in response with familiarity was stimulus specific and bridged > 150 presentations of other stimuli ... There was no significant change in response to stimuli that were already familiar" (Li, Miller and Desimone 1993, abstract only).
- New novel sets introduced late "initially elicited strong sustained responses", while responses to familiar images did not change over 4 weeks (P = 0.25) (Koyano and colleagues 2023; values in a supplement not read).
- Meyer and Rust 2018 kept a session only if the grand mean rate changed less than 2-fold across it, and 34 of 37 sessions passed, with about 300 to 500 novel images shown twice each. That is an inclusion rule, not a measurement, so it bounds the shared loss loosely, at under about half.
- Mohan and colleagues 2024 (preprint) report rates to highly familiar images "near-constant" over about 25 repetitions, an 11% decline by their fit. Those fit numbers were read through a summary, not verbatim, and need a recheck against the PDF.

Every recorded bound puts a never-seen picture's loss over a session at under about half. Most put it far lower. The module's 89% lies outside all of them, so this cause is real. But no source gives a mechanism or two stated ends for the shared part. And at the most favourable end, fully picture-specific depression with δ 0.44, the arithmetic gives p(old | lure) 0.23 at the current overlap. That is below 0.253, the lower edge of E11's H1 band, and any δ below 0.44 lowers it further. By the cheapest-check rule this candidate is not run: even its best case falls short at the current overlap. It would need the lure overlap raised as well, to 0.35 at δ 0.44.

<!-- shared depression: end -->

<!-- similarity rows: begin -->

## 6. Recorded similarity preservation against the need

Values from `results/source_data/e12_sources.json`, group similarity_preservation. No paper read prints, for the same monkey perirhinal or TE cells, a population similarity for similar pairs beside one for different pairs.

| Recording | Measure and window | Similar pair | Different pair |
|---|---|---|---|
| Rat perirhinal cortex, Arc catFISH; two distinct images in one 5-min epoch, morphs 75% the same in the other (Ross and colleagues 2026) | similarity score (Vazdarjanova and Guzowski), cells active in each epoch | "mean < 0.4" in every group; by eye 0.20 to 0.29 (young), 0.14 to 0.32 (aged) | no same-image or unrelated control in this experiment |
| Rat perirhinal and LEC units (Keene and colleagues 2016) | z-scored population-vector r, by eye | same object, odd against even trials: PRC 0.59, LEC 0.48 | different object, same position: PRC −0.03, LEC −0.05 |
| Rat perirhinal units, object morphs (Ahn and Lee 2015) | r between population rastergrams with timing, by eye | 0.49 to 0.67 across ambiguity levels | not given |
| Mouse LEC (Huang and colleagues 2023) | population-vector r, context-selective cells only | within context 0.60 to 0.73 | across contexts 0.23 to 0.38 |

The model's layer II code at picture_lo gives a C1 lure (the most similar) an overlap of 0.30 with its source and unrelated drawings 0.16. The one recorded ensemble overlap in the model's units is Ross and colleagues' perirhinal Arc score for images 75% alike: 0.14 to 0.32. That range contains the model's lure overlap and lies far below the 0.64 the module would need with its shared depression.

Two limits:
- A 75% morph and a distorted Omniglot drawing are not matched in similarity.
- The correlation measures (Keene, Ahn and Lee, Huang) are on another scale: they subtract each cell's mean and include timing, so they cannot be compared with the overlap score directly.

**Reading.** On the one recording in the same units, perirhinal cortex keeps similar images about as similar as the model's layer II does. So raising the lure overlap toward 0.64 has no recorded basis, and neither the vision code's lure overlap nor the wiring of the relay stages is the cause to change. The candidate left is the module's shared depression (section 5). Its most favourable version gives p(old | lure) 0.23 at the current overlap, just below E11's H1 band, and nothing recorded yet gives two ends for it.

<!-- similarity rows: end -->
