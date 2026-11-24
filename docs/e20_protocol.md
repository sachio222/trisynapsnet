# E20 protocol: how selective the perirhinal familiarity cells must be for a picture's depression to stay with that picture

Written 2026-11-24, before any E20 arithmetic, source reading or run. This file is not edited after it is committed; later changes go below as dated additions, each written before the step it covers.

## Question

The model's perirhinal familiarity module receives entorhinal layer II's binary code (E12's picture_lo path: 20,449 units, 35.6% active per picture) through 710 random inputs per cell. One viewing at study depresses every synapse from an active input onto a responding familiarity cell by d = 0.13 or 0.21, the long-term depression measured in rat perirhinal slices (Massey and colleagues 2008, 17 ± 4%). With the hippocampus removed, lures are called "old" no more often than foils, against 0.26 more in three patients with hippocampal damage (Kirwan and colleagues 2012, Table 2, objects). This held under the margin rule (E18) and under a noisy-threshold rule taken from one recorded cell (E19). In E18 one viewing of a picture removes 0.27 as much response from an unrelated picture as from itself; in E19, 0.49. Recordings in macaque inferior temporal cortex (IT) give about 0 for an unrelated picture (E17).

The hypothesis is that the module's cells are far less selective than real perirhinal and IT cells. A real cell responds to a small share of pictures, so a picture depresses only its own responders, and a new picture's responders stay fresh.

E20 asks: what response selectivity does the module need for foils to keep their response after a list and for lures to show the patients' excess, and is that selectivity inside the recorded range?

## Measures

Each measure is computed for the module in the same unit as the recorded value it is set beside.

1. **Lifetime share:** the share of pictures a cell responds to (rate above zero, or significantly above baseline in a recording).
2. **Responder share per picture:** the share of cells responding to a given picture.
3. **Sparseness**, Rolls and Tovee's a = (Σr/n)² / (Σr²/n), over pictures for one cell (lifetime) or over cells for one picture (population), and the rescaled S = (1 − a)/(1 − 1/n) where a source uses it.
4. **Responder overlap o:** for two unrelated pictures, the share of one picture's responders that also respond to the other. With independent responder sets o equals the responder share. Where a source gives a correlation between population response vectors instead, the module's value is computed the same way.

## Targets

- **Unrelated carry-over T_u near 0.** T is the familiarity cells' loss of response to a test picture after one viewing of another picture, over their loss to that picture itself, on initial weights. IT gives about 0 for an unrelated picture at short lag (Kuravi and Vogels 2017, Fig. 2C; Sawamura and colleagues 2006). No source gives a tolerance, so "near 0" is declared as T_u ≤ 0.05, and the need is also shown at 0.10.
- **Foil response kept after a 128-drawing list near 1.** Declared as ≥ 0.90, and shown also at 0.50, E12's bound from recordings (foils lose under about half).
- **Lure excess.** With foils keeping their response, E17's arithmetic needs a lure transfer T_L of 0.19 (repeat shift 7.26 foil sd) to 0.49 (repeat shift that gives the patients' 0.80 hit rate) for lures to sit 0.26 above foils at the foil anchor.

## Arithmetic first (step 1)

1. **Formula.** For a familiarity cell that responds to a foil and to a studied picture p, p's viewing depresses the share a_sh of the foil's active synapses that are also active in p, where a_sh = a + u(1 − a), a the layer II share and u the unrelated overlap score (E12, 0.155). After a list of N = 128 drawings the foil's responder has co-responded with about oN of them. Under the margin rule one co-response silences the cell when d·a_sh exceeds its margin (2% to 3% of drive, E18), so foil kept ≈ (1 − o)^N and T_u ≈ o. Under a graded rule with elasticity ε of rate on drive (about 2 for E19's rule), foil kept ≈ (1 − ε d a_sh)^(oN) and T_u ≈ o ε d a_sh / δ_cell. Each is solved for the o that meets the targets.
2. **Responder overlap from the input.** Two pictures' drives across cells correlate by about u. For a threshold that passes a share s, o(s) is the bivariate-normal tail probability over s, computed for unrelated pictures (u) and for E8b's lure levels C1 to C5 (overlap scores 0.297 to 0.218). This gives the share s at which o meets the need, and T_L at that s.
3. **Check on synthetic codes.** E18's arithmetic setting (synthetic layer II codes with E12's overlap scores, `trisynapsnet.model.perirhinal.FixedLTD`, K = 710, 25% plastic), with the response share s set on a grid from 0.20 down to 0.001 and enough cells that the smallest share still holds at least 20 familiarity responders per picture. It reports, per s and d: the four measures, T_u, T_L at C1 to C5, foil kept after 128 drawings, and the lure excess over foils at the foil anchor (2.6% of 512 foils). This is arithmetic on synthetic codes, as in E18 step 1, not a model run, and no grid value is run in the model.
4. **What sets selectivity in the code.** The input wiring (`Perirhinal.idx`, 710 random inputs with replacement), the threshold (`threshold`, set by `response_share`) and the active share of layer II (E12's `ENDS`, picture_lo). Reported with file and line.

Script `scripts/e20_selectivity.py`, output `results/e20_selectivity.json`.

## Sources (step 2)

Order: treg first (at most $0.50 in total), then PubMed and Europe PMC. A value is used only if its full text was read; abstracts are marked so and set nothing. No Sci-Hub. For each value: species, area, preparation, stimulus set, response criterion and window, unit and denominator (which cells, how many pictures). Wanted: the share of pictures a perirhinal or IT neuron responds to; lifetime and population sparseness; the share of cells responding to one picture; the overlap of responder sets, or correlation of population vectors, for unrelated pictures; rodent perirhinal imaging with the same measures. Saved in `results/source_data/e20_sources.json`.

## Comparison (step 3)

`results/e20_needed_vs_recorded.md`: one row per measure, giving the needed value, the module's current value (E18's s20 and E19's rule), the recorded range with source and unit, and whether the need lies inside, outside or at an edge.

## Runs, only if the need lies inside the recorded range

- The module is E18's (FixedLTD, d = 0.13 and 0.21) with the response share set at the two source-stated ends of the recorded range, never at the needed value. One list on one seed first: background seed 0 (lists 0 to 7, for the foil criterion) and evaluation seed 300 list 0.
- **Stop rule: if the hippocampus-removed lure excess over foils is below 0.10 at both ends, on every readout (P1, P2, P3), stop.** Otherwise 3 evaluation seeds (300 to 302).
- At most 3 model processes at once, checked about every 5 minutes. A run whose answer is already known is stopped.

## Predictions, written before the arithmetic

- **R1.** The module's E18 setting already responds to 20% of pictures per cell, inside the recorded IT share; its unrelated responder overlap is above chance (about 0.25 to 0.30) because unrelated layer II codes overlap.
- **R2.** Under the margin rule, foils keeping 0.90 after 128 drawings needs o below about 0.001, and T_u ≤ 0.05 needs o ≤ 0.05; the list target is the tighter one, two orders of magnitude below the recorded share.
- **R3.** At the share that meets R2, the lure's responder overlap with its source is too small to give T_L 0.19, because a lure's layer II code overlaps its source (0.297) barely more than an unrelated picture does (0.155); so selectivity alone cannot give the patients' excess on this input.
- **R4.** The need lies outside the recorded range, and no model run follows.

## What is never fitted

No response share, threshold or overlap is set from p(old | lure), the lure excess or any recognition answer, and none is run at the value the solve needs.

## Addition during step 1 (2026-11-24): one extra solve, written before the comparison

The analytic part gained one solve not listed above: under the graded rule, with independent responder sets at the recorded IT shares (0.20, and 0.094 and 0.067 from Rust and DiCarlo 2012), the share a_sh of a foil's active synapses that a studied picture may also drive for foils to keep 0.90 and 0.50 after the list. It points at the next factor if the share alone is ruled out. It sets no run.
