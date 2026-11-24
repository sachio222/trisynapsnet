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

## Addition before any model run (2026-11-24): the candidate whose need lies inside its range, its ends and the run

The arithmetic (`results/e19_arithmetic.json`, `results/e19_gauss_rect.json`) and the sources (`results/source_data/e19_sources.json`) are set side by side in `results/e19_needed_vs_recorded.md`. One candidate was added after the sources were read, because the one perirhinal-adjacent in-vivo intracellular description of the input-to-firing rule found in full text is neither of the three rules above:

4. **Gaussian rectification** (Carandini 2004, cat V1, anaesthetized, 22 cells). Firing follows the instantaneous potential, R = k [V − V_thresh]+^n, and the potential is Gaussian around its stimulus mean with sd σ. Its values are recorded: V_thresh − V_rest = 8.0 ± 4.2 mV and n = 1.1 ± 0.6 over the population; for one example cell, 5.1 mV, n = 1.2, σ 2.8 to 4.0 mV (3.3 mV at rest), and stimulus mean potentials 6.4 and 10.4 mV above rest. With those values the drop after a 13% to 21% depression is 0.22 to 0.44, and over the population ends 0.15 to 0.74, against δ_cell 0.44 (0.29 to 0.69 over E11's f ends). The need lies inside the recorded range, so this candidate is run. Rules 1 to 3 are not run: rule 1's need lies far outside what the module can reach, and rules 2 and 3 have no recorded range for an exponent of rate on synaptic drive.

**How the rule enters the module.** For picture x and cell i, the evoked depolarization is ΔV_i = ΔV_end × E_i / Ē(x), with Ē(x) the mean drive of all cells with initial weights, and the rate is E[(V − D)+^n] with V ~ N(ΔV_i, σ). D = 5.1 mV, n = 1.2, σ = 3.3 mV, all from the example cell, so the values come from one recorded cell together. The module's subtractive threshold is dropped. Depression is E18's: every synapse from an active input onto a familiarity cell whose rate is above zero is multiplied by 1 − d. Under Gaussian noise every cell has a rate above zero, so every familiarity cell's active synapses are depressed at every viewing; that is the E18 rule applied as written, not a choice made for this run.

**Ends.** ΔV_end = 6.4 mV and 10.4 mV, the example cell's two stimulus mean potentials stated in the source, each at d = 0.13 and 0.21. No value between them is run.

**Run.** `scripts/e19_run.py`, E18's pipeline otherwise unchanged: background seed 0 (lists 0 to 7, criterion only) and evaluation seed 300 list 0, four settings, at most 3 processes at once. Stop rule as above: hippocampus-removed lure excess below 0.10 at both ends of ΔV, on every readout and both values of d, means stop.

**Prediction Q4.** Each depressed cell keeps responding at an immediate repeat (δ_cell 0.25 to 0.40, from the arithmetic), so the silencing E18 found is gone. Because every familiarity cell responds to every drawing and the layer II code is dense (share 0.356), each synapse is depressed about 45 times over a 128-drawing list; foils keep under 1% of their response, and the lure excess stays below 0.10, so the stop rule is met. The synthetic list probe in `results/e19_arithmetic.json` (power-law and pool rules, every cell responding) gave foils keeping 1.4% or less and a lure excess of 0 to 0.10.

## Addition during the probe (2026-11-24), before the ΔV = 10.4 mV runs start

The first evaluation list at ΔV = 6.4 mV, d = 0.13 is done (`results/e19_fam_evaluation_dv6.4_d0.13_probe.json`). δ_cell is 0.258, every familiarity cell responds at every study viewing, the familiarity cells' mean weight after the list is 0.047, and repeats, foils and lures keep the same share of their initial familiarity response (0.0389, 0.0388, 0.0392). With no difference left between repeats and foils, no criterion can call lures "old" more often than foils, so the answer at this end is already known. The ΔV = 10.4 mV end uses the same eligibility (every cell has a rate above zero) and the arithmetic gives the same δ_cell (0.25 and 0.39), so its answer is known too.

Change: the ΔV = 6.4 mV jobs already running finish and are scored as written. At ΔV = 10.4 mV only the two evaluation lists run (no background lists, so no criterion and no score); they report δ_cell, T and the share of response kept by repeats, foils and lures. If repeats keep more than 1.5 times the foils' share at ΔV = 10.4 mV, its background lists run and it is scored as written.
