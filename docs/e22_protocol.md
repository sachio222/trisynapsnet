# E22 protocol: the depression one viewing leaves, and the separation the patients' data need

Written 2026-11-24, before any E22 computation. This file is not edited after it is committed; later changes go below as dated additions, each written before the step it covers.

## Question

The model's perirhinal familiarity module weakens, at each viewing, the synapses from active inputs onto its familiarity cells. Since E18 the size of that weakening per viewing, d, has been the long-term depression (LTD) measured in rat perirhinal slices, 13% to 21% (Massey and colleagues 2008). Since E21 the module can be fed from a stand-in for area TE, as the anatomy says. With E19's firing rule and the TE stand-in, a lure keeps a recorded-range share of a repeat's loss (0.17 to 0.75), but after 128 pictures foils keep at most 0.26 of their response, because every viewing depresses a share of every foil's synapses.

E22 asks two things.

1. **Denominator.** Slice LTD follows a protocol of hundreds or thousands of pulses. One viewing gives a synapse only as many presynaptic spikes as a TE cell fires during the picture. What per-viewing depression do the sources' own numbers give?
2. **Target.** E20 and E21 required foils to keep 0.90 of their response. Is that what the patients' data require, or do they require only a separation between lures, repeats and foils?

## Target

Kirwan and colleagues 2012 (Table 2, objects), three patients with bilateral hippocampal damage: p(old | repeat) 0.80, p(old | lure) 0.54, p(old | foil) 0.28. With one criterion set on foils and equal-variance Gaussian familiarity, the needed separations in foil standard deviations are

- z_R* = Φ⁻¹(0.80) − Φ⁻¹(0.28) for repeats,
- z_L* = Φ⁻¹(0.54) − Φ⁻¹(0.28) for lures,
- and their ratio T* = z_L*/z_R*, the share of a repeat's familiarity a lure must carry.

These are computed, not chosen.

## Part 1: per-viewing depression from the sources

1. **Protocols.** From each perirhinal LTD source read in full text: the number of pulses P, their frequency, the recording (field or whole-cell, holding potential), and the depression D as a fraction of baseline, with its spread. Any data on depression against pulse number or during induction (a dose-response or a time course during conditioning) are recorded as given. At least Massey and colleagues 2008 (5 Hz for 10 min) and Griffiths and colleagues 2008 (200 stimuli at 1 Hz, paired with −40 mV).
2. **Spikes per viewing.** From recordings in macaque TE or inferior temporal cortex (IT): the firing rate of responsive cells to a picture, in spikes/s, with the window it is measured in; the viewing time t from the patients' task (Kirwan and colleagues 2012, Methods) or, if not stated there, 2 s as in the model. n = rate × t presynaptic spikes per synapse per viewing.
3. **Derivation.** Two accumulation forms, both shown:
   - geometric (each pulse multiplies the weight by the same factor): d_v = 1 − (1 − D)^(n/P);
   - linear: d_v = D × n/P.
   If a source gives depression against pulse number, d_v is read from that curve instead at n pulses, and a reported pulse count below which no depression appears sets the low end at 0.
   The low end is the smallest d_v over sources, D's stated spread and the rate's stated ends; the high end is the largest. No correction for frequency, temperature or holding potential is applied; any such difference between protocol and viewing is listed beside the range.
4. **Beside the range, not run:** E18's needed value 0.014 (the d at which the margin-rule module gives a 0.44 drop at an immediate repeat).
5. **Check against repetition suppression.** Meyer and Rust 2018 recorded an 11% grand-mean drop at an immediate repeat in IT, falling with the number of intervening pictures. For each end, the module's predicted grand-mean drop at 1-back under E19's rule is 0.25 × g(d), with g E19's Gaussian-rectification drop (ΔV 6.4 and 10.4 mV) and 0.25 the share of familiarity cells. Lasting LTD predicts no recovery with lag; the recorded decline with lag is set beside it from the paper's text or tables (figure-only values are named as such and not read off).

## Part 2: the corrected need

Familiarity is read from the familiarity cells' summed rate (E11's P2; P1 and P3 reported too), signed so that lower rates mean more familiar. After a list, let a foil's mean rate be K_f times its initial rate. A repeat's and a lure's means are lower by Δ_R and Δ_L, and foils spread with standard deviation σ_f across foils. The need is

- z_R = Δ_R/σ_f near z_R* and z_L = Δ_L/σ_f ≥ z_L*, so T_L = Δ_L/Δ_R near T*.

K_f enters Δ_R, Δ_L and σ_f alike, so to first order it cancels: absolute foil retention is not required. What the shared input does instead is spread the foils: each foil loses a different amount to the studied pictures that share its input. For E19's rule, where every familiarity cell is depressed at every viewing, every plastic synapse from input unit j ends the list at weight (1 − d)^(n_j), with n_j the number of studied pictures in which j is active. To first order in d,

- a foil's background loss is d Σ_p a_sh(p, x), summed over studied pictures p;
- a repeat loses d more than that on its own units, and a lure d a_sh(source, lure) more;
- so T_L ≈ (a_sh,L − a_sh,u)/(1 − a_sh,u), and z_R ≈ d(1 − a_sh,u) / √(σ_0² + d² Var_x[Σ_p a_sh(p, x)]), with σ_0 the foils' initial spread in drive units.

The re-solved needs are therefore (i) the lure's shared share above the unrelated one, a_sh,L − a_sh,u, set by T*; (ii) the spread across foils of their summed shared share, sd_x[Σ_p a_sh(p, x)] ≤ (1 − a_sh,u)/z_R* (the cap on z_R as d grows); and (iii) the d that gives z_R* given σ_0. These replace E20's and E21's "a_sh,u ≤ 0.009 to 0.015".

**Probe (exact for E19's rule, no study loop).** Because every familiarity cell is eligible at every viewing under E19's rule (its rate is above zero for any drive), the module's weights after the list follow from n_j alone. `scripts/e22_arithmetic.py` builds E19's module on the TE stand-in codes (E21's vision code with all filters and the interest filter, top share a = 0.067 and 0.24, evaluation seed 300 list 0), sets the plastic weights to (1 − d)^(n_j), and reads z_R, z_L, T_L and K_f for P1 to P3 at both ΔV ends and both derived d ends, with the first-order terms above beside them. The d at which z_R = z_R* is solved and shown as a needed value; it is not run.

## Decision

- The derived range **meets** the corrected need if, for some density a and ΔV end, z_R* and z_L* lie between the values at the two derived d ends, or both ends give z_L ≥ z_L* with z_R within the range the two ends span around z_R*. Otherwise it does not, and no model run follows.
- **Only if it meets:** run E19's module (GaussRectLTD) with input wired from the TE stand-in, at both derived ends: background seed 0 (8 lists) for the criterion and evaluation seed 300 list 0. Score with the hippocampus removed (familiarity alone, criterion on foils) and intact (E18's rules A and B against E12's picture_lo hippocampus): REC, LDI and p(old | lure). Lure excess with the hippocampus removed is read at E18's foil anchor (2.6% of background foils) and at a criterion passing 0.28 of background foils, the patients' foil rate, where the patients' 0.26 applies.
- **Stop rule:** a hippocampus-removed lure excess below 0.10 at both ends (at the 0.28-foil criterion, every readout) means stop. Otherwise run evaluation seeds 300 to 302.
- At most 3 model processes at once.

## Prediction, before any number

Linear division of slice LTD by its pulse count gives a per-viewing depression of order 10⁻³ for field LTD and of order 10⁻¹ for pairing LTD, so the range is wide and likely brackets 0.014. The corrected need will be looser than foils keeping 0.90, and will be set mainly by the spread of the foils' summed shared share and by σ_0. The repetition-suppression check is expected to put the low end far below the recorded 11% and the high end near or above it.

## Not in E22

- No change to the hippocampus, its input, the firing rule's recorded values or the TE stand-in's densities.
- No value of d set from the 0.014 need, from z_R* or from any other target.
