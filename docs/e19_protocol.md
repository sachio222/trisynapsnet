# E19 protocol: the rule that turns a perirhinal cell's synaptic drive into firing

Written 2026-11-24, before any E19 arithmetic, source reading or run. This file is not edited after it is committed; later changes go below as dated additions, each written before the step it covers.

## Question

The model's perirhinal familiarity module turns a cell's synaptic drive u into a rate by r = max(0, u − θ), with θ either the drive of an average cell (E11, `docs/e11_protocol.md` item 6) or the drive above which 20% of cells respond with initial weights (E11b setting s20, used in E18). Either way a responding cell fires only by the margin its drive exceeds θ, about 2% to 3% of its drive. E18 gave the module synapse-specific depression of the size measured in rat perirhinal slices, d = 0.13 and 0.21 (Massey and colleagues 2008, 17 ± 4%). One viewing then silences every depressed cell: the familiarity cells' response at an immediate repeat drops by 1.00. Recordings give a drop of about 11% of the grand-mean response in inferior temporal cortex (IT) at 1-back (Meyer and Rust 2018). With the hippocampus removed, lures sit 0 above foils, against 0.26 in three patients with hippocampal damage (Kirwan and colleagues 2012, Table 2, objects: 0.54 of lures and 0.28 of foils called "old").

E19 asks two things. Is the margin-over-threshold rule supported by recordings? If not, which rule, with its values set from recordings, turns a 13% to 21% synaptic depression into the recorded response drop?

## Target

- **Grand-mean drop at an immediate repeat, δ = 0.11** (Meyer and Rust 2018, IT, 1-back). It is the drop of all recorded cells' mean rate.
- The module lets only familiarity cells change. With a share f of familiarity cells, and the other cells unchanged, the familiarity cells must drop by δ_cell ≈ δ / f. E11's f = 25% gives δ_cell = 0.44, its declared ends 16% and 38% give 0.69 and 0.29. If every cell were plastic (f = 1), δ_cell = 0.11. All four targets are carried.

## Candidate rules

Each rule is written for one cell whose excitatory synaptic drive E comes only through synapses that the depression scales by (1 − d). For each, the arithmetic solves for the value that gives δ_cell, holding d at 0.13 and 0.21.

1. **Margin over threshold (the module's rule).** r = [E − θ]+. A cell's drop is d E / (E − θ), so the needed margin is (E − θ)/E = d / δ_cell. Written in the units the brief asks for, the margin in drive sd is (d / δ_cell) / c, with c the drive's coefficient of variation across cells. The module's c and margin are computed from its synthetic codes (E18's arithmetic setting: 20,449 binary inputs at share 0.356, K = 710, threshold at 20% responding). The recorded counterpart is the in-vivo membrane potential: the fraction of a responding cell's stimulus-evoked depolarization that lies above its spike threshold, (ΔV − D)/ΔV, with D the threshold's distance from the potential without the stimulus.
2. **Power law of depolarization.** r = k [V − V₀]+^p, the form fitted to in-vivo intracellular recordings in visual cortex. If the evoked depolarization V − V₀ scales with the excitatory drive, the drop is 1 − (1 − d)^p, so the needed exponent is p = ln(1 − δ_cell) / ln(1 − d).
3. **Divisive normalisation.** r = E^n / (σ^n + P), with P the pooled activity of nearby cells. If the pool does not change, the need is the same exponent as rule 2. If the pool shares the depression (a share f of pool cells lose 1 − (1 − d)^n), the need is larger; both bounds are computed.

The arithmetic also reports, for rules 2 and 3 on synthetic codes, what each would do to a list: the share of familiarity cells that respond, the share of response kept by foils after 128 drawings, and the lure excess over foils at E18's foil anchor (2.6% of 512 foils). This is arithmetic on synthetic codes, as in E18, and not a model run.

## Sources

Order: treg (Google Scholar through it, at most $0.50 in total), then PubMed and Europe PMC. A value is used only if its full text was read; abstracts only are marked so and set nothing. For each value the preparation, species, state (awake, anaesthetized, slice), unit and denominator are recorded in `results/source_data/e19_sources.json`. Wanted: in-vivo resting or pre-stimulus potential, spike threshold, stimulus-evoked depolarization and its sd across stimuli in perirhinal cortex or IT, else the nearest cortex with in-vivo intracellular data, stated as borrowed; the exponent of the potential-to-rate power law; any exponent of divisive normalisation measured in IT or perirhinal cortex.

## Comparison

`results/e19_needed_vs_recorded.md`: one row per candidate, giving the needed value at each target, the recorded range with source and unit, and whether the need lies inside, outside or at an edge.

## Runs, only if a need lies inside its recorded range

- The candidate is implemented as a new subclass of `trisynapsnet.model.perirhinal.Perirhinal` with E18's depression (every synapse from an active input onto a responding familiarity cell multiplied by 1 − d, d = 0.13 and 0.21), and the rest of E18's pipeline unchanged.
- It is run at both source-stated ends of that candidate's recorded range, never at the needed value. One list on one seed first: background seed 0 (lists 0 to 7, for the foil criterion only) and evaluation seed 300 list 0, both values of d.
- **Stop rule: if the hippocampus-removed lure excess over foils is below 0.10 at both ends of the range, on every readout (P1, P2, P3), stop** and report the probe.
- Otherwise 3 evaluation seeds (300 to 302), with the criterion from background seeds 0 to 9.
- At most 3 model processes at once. A run whose answer is already known is stopped.

## Predictions, written before the arithmetic

- **Q1.** The margin over threshold needed for δ_cell 0.44 is 30% to 48% of the drive, about ten times the module's 2% to 3%, and outside the module's reach at any response share near the recorded selectivity.
- **Q2.** The exponent needed for δ_cell 0.44 lies between 2 and 5.
- **Q3.** If a power-law rule is applied to the module's dense layer II input, almost every familiarity cell responds to every drawing, foils keep little of their response after a list, and the lure excess stays below 0.10.

## What is never fitted

No exponent, threshold or margin is set from p(old | lure), the lure excess or any recognition answer, and none is set at the value the solve needs.
