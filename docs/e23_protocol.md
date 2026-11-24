# E23 protocol: which factor could narrow the spread of shared depression across foils

Written before any computation. Not edited afterwards.

## Background

The model's perirhinal familiarity module weakens, at each viewing, the synapses from active inputs onto its familiarity cells (E18, E19). E22 fed it from a stand-in for inferotemporal area TE (E21's vision code on Omniglot drawings, each drawing's most active share a of units kept) and set its depression per viewing from perirhinal LTD protocols and IT firing, d = 0.0011 to 0.385.

Three patients with hippocampal damage called 0.80 of repeated objects, 0.54 of similar lures and 0.28 of unrelated foils "old" (Kirwan and colleagues 2012, Table 2). With the criterion set on foils, repeats sit z_R* = 1.42 and lures 0.68 foil standard deviations (sd) above foils.

E22 found that, to first order in d, a foil x loses d S(x) of its drive, with S(x) = Σ_p a_sh(p, x) summed over the studied pictures p, and a_sh(p, x) the share of x's active inputs also active in p. A repeat loses d (1 − ā_u) more than a foil, ā_u the mean of a_sh over unrelated pairs. So repeats can sit at most (1 − ā_u) / sd_x[S] foil sd above foils. The spread sd_x[S] is 5.5 at a = 0.067 and 7.4 at a = 0.24, against a need of at most 0.51 and 0.40.

## Question

Which factor could bring the spread, or the separation it allows, to the patients' need, with the others held at the model's values: input share a, inputs per cell K, number of familiarity cells N, list length L, or the readout?

## Formula to verify

Variance of a sum over the list, over foils x:

Var_x[S] = L σ² + L (L − 1) c̄,

with σ² the mean over studied pictures of Var_x[a_sh(p, x)], and c̄ the mean over pairs of different studied pictures of Cov_x[a_sh(p, x), a_sh(p′, x)]. This is an identity on one list. The first-order separation is z_R = (1 − ā_u) / sd_x[S].

How the module enters: the summed readout over familiarity cells reads input unit j with weight v_j, the number of familiarity-cell synapses from j. With K inputs per cell drawn at random from M units, v_j has mean N K / M and relative sd about (M / (N K))^½. The readout's S is Σ_j v_j x_j n_j / Σ_j v_j x_j, n_j the number of studied pictures in which j is active. N and K change only the scatter of v_j around its mean.

## Predictions

1. The identity reproduces E22's 5.5 and 7.4 and its first-order separations 0.13 and 0.08 exactly, and most of the variance (above 95%) is in the covariance term L (L − 1) c̄, not in L σ².
2. With the module's own v_j in place of equal weights, the spread changes by under 5%. N and K drop out of the first-order separation, and random wiring only adds scatter, so no N or K reaches the need. Needed value: none.
3. List length: holding σ² and c̄, the need sd ≤ 0.51 is met only for lists of about 10 pictures or fewer at a = 0.067, and fewer at a = 0.24. Kirwan and colleagues' study block is 30 objects, so the need lies outside the recorded list.
4. Input share: the separation rises as a falls between the two recorded densities, but no a at or above 0.067 reaches z_R* on this stand-in. Recorded TE densities are per picture (response windows of 50 to 400 ms after onset), and no source read gives a per-theta-cycle share for TE input to perirhinal cortex, so that row's range is unknown.
5. Readout: the model's summed readout is the equal-weight spike-count readout of Meyer and Rust 2018. Their better-fitting readout weights each unit by its own repetition d′, and its weights, criterion and population size are fitted. A per-cell weighting on randomly wired cells cannot remove the shared-input direction, so it stays far from the need. An input-level linear readout fitted to the list's own foils could reach the need, but nothing in the recordings sets its weights.
6. Verdict: no single factor reaches the need inside its recorded range.

## Method

Arithmetic only, on the TE stand-in codes E22 cached for evaluation seed 300, list 0 (128 studied, 64 foils). No module run, no study loop, no new codes. Script `scripts/e23_foil_spread.py`, output `results/e23_foil_spread.json`, write-up `results/e23.md`.

For L, sub-lists of the 128 studied pictures (first L) give S at each L directly, set beside the formula. For a, only the two cached densities are used; intermediate densities would need new codes and are not computed.

Sources: only papers read in full text. Kirwan and colleagues 2012 (PMC3411917) for list length and viewing time; Meyer and Rust 2018 (PMC5843407) for the readout; Villard and colleagues 2024 for perirhinal neuron numbers (read for an earlier entry, `results/source_data/perirhinal.json`); Rust and DiCarlo 2012 and Mruczek and Sheinberg 2012 for the TE density window (read for E20, `results/source_data/e20_sources.json`).

## Stop rule

If a factor's needed value lies inside its recorded range, that factor is named as the next part to build and is not run here. If none does, the result says so and names the part the arithmetic points to.
