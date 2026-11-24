# E30 protocol: E29's perirhinal familiarity cells with the shared noise recorded among IT neurons

Written after the noise-correlation measurement (`scripts/e30_noise_correlation.py`, `results/e30_noise_correlation.json`) and the fail-fast arithmetic (`scripts/e30_arithmetic.py`, `results/e30_arithmetic.json`), before any model run. Not edited after any run; additions are appended with a date.

## Background

The mnemonic similarity task (MST) shows pictures once, then tests exact repeats, similar lures and unrelated foils, each answered "old", "similar" or "new". Young adults score REC (p(old | repeat) − p(old | foil)) 0.786, LDI (p(similar | lure) − p(similar | foil)) 0.360 and p(old | lure) 0.403 (Stark and colleagues 2013). Three patients with hippocampal damage called 0.80 of repeated objects, 0.54 of lures and 0.28 of foils "old" (Kirwan and colleagues 2012): a familiarity separation of 1.42 foil standard deviations (sd) for repeats and 0.68 for lures.

E29 built perirhinal familiarity cells from recorded values: 33,945 cells reading the model's TE stand-in, a share f of them (0.09 or 0.03) losing 50% of their count for a studied picture and T × 50% for its lure (T 0.29 or 0.41), IT spike counts and Fano factor, a shared multiplicative gain (sd 0.0648), and otherwise independent trial noise. Three readouts: P1, minus the mean count of all cells; P2, minus the mean of decrementing cells; P3, 1 − (decrementing mean)/(other mean). Familiarity answers under rule B (the hippocampus's "old" and "similar" answers stand; familiarity decides only what the hippocampus calls "new"), with the criterion set so that familiarity alone calls 2.6% of background foils old. Under P2 and P3 the repeat separation was 7 to 56 sd, and with the hippocampus removed every repeat and lure was called old. E29 left one part untested: noise shared among the cells.

## Recorded noise correlations (step 1, done before this protocol)

**Jannuzi and colleagues 2026, IT, within session.** Each image was seen once as novel and once as an exact repeat; units of a session were recorded together. The difference between a unit's novel and repeat counts, centred over images, removes the image signal; its correlation over images between two units is their noise correlation. 300 to 500 ms counts, units with at least 0.5 spikes:

| | Monkey 1 | Monkey 2 |
|---|---|---|
| Pairs | 8,552 | 9,792 |
| Mean (median) pairwise noise correlation | 0.043 (0.038) | 0.048 (0.040) |
| Session means, range | 0.015 to 0.096 | 0.003 to 0.131 |
| Shuffled images, mean | 0.000 | 0.000 |
| One-factor fit: shared share of each unit's variance, mean | 0.067 | 0.074 |
| One-factor fit: implied mean pairwise correlation | 0.043 | 0.036 |
| Variance of the summed z-scored noise over the sum of variances | 2.79 | 2.64 |
| 0 to 500 ms counts, mean | 0.044 | 0.072 |
| Pre-stimulus 300 ms, mean | 0.075 | 0.123 |

- **Tuning and rate.** Correlation rises weakly with the pair's geometric mean count (0.040 to 0.048 and 0.035 to 0.057 over rate quartiles) and is highest for the most selective units (lowest sparseness quartile 0.063 and 0.062, against 0.034 and 0.037 for the broadest). Against signal correlation it shows no monotonic trend (quartile means 0.034 to 0.062).
- **Suppression.** Units ranked within their session by repetition suppression (1 − repeat/novel count): in monkey 1, pairs of top-quartile units correlate 0.074, mixed pairs 0.049 and other pairs 0.036; in monkey 2, 0.043, 0.045 and 0.051. A one-factor model with loading λ_d on strongly suppressed units and λ_o on the others gives r_dd = λ_d², r_oo = λ_o², r_do = λ_d λ_o; the recorded triples fit it (predicted r_do 0.052 and 0.047 against 0.049 and 0.045), with loading ratio k = λ_d/λ_o = 1.42 (monkey 1) and 0.92 (monkey 2). In monkey 1 the same ordering holds before the image appears (0.113, 0.079, 0.069), so it is a property of the noise, not of image-by-image variation in suppression.

**Published values, full text read.** IT: Tamura and colleagues 2014, 4,191 single-unit pairs, 500 ms counts, median 0.02; adjacent pairs median 0.09, pairs 0.4 mm or more apart below 0.025. Hung, Cui, Chen, Lin and Levine 2014, IT multi-unit sites, 100 to 200 ms counts: 0.13 for sites with strongly correlated tuning, 0.04 for the middle band (0.16 and 0.06 for pairs 0.6 mm or more apart at similar drive). No full-text perirhinal noise correlation was found; perirhinal cells take IT's values.

## The change to E29

On each test trial, cell i's count is

g (μ_i + √(F μ_i) (√(1 − λ_i²) ξ_i + λ_i z)),

with E29's mean μ_i, Fano factor F = 1.05, independent noise ξ_i (E29's draws, item for item) and shared gain g, plus one shared factor z per trial. λ_i = √r for cells that do not decrement and k√r for decrementing cells. Each cell's noise variance stays F μ_i. Code: `prr.loadings` and `prr.shared_trial` in `trisynapsnet/model/perirhinal_recorded.py`; runs `scripts/e30_run.py`, which imports everything else from `scripts/e29_run.py`. Nothing else changes: wiring, response shares s (0.051, 0.24), decrementing shares f (0.09, 0.03), 50% decrement, persistence, T (0.29, 0.41), windows (a, 200 ms; b, sustained 2 s), readouts, rule B and the foil-anchored criterion.

## Noise ends (`results/e30_noise_ends.json`)

Both ends are run; no value between them.

- **Low end.** r = 0.02 (Tamura 2014 median over all pairs), k = 0.92 (Jannuzi monkey 2).
- **High end.** r = 0.13 (Hung 2014, strongly tuning-correlated IT sites; the highest Jannuzi session mean is 0.131), k = 1.42 (Jannuzi monkey 1).

The same r serves both windows: the recorded correlation does not fall with a longer count (0.043 at 200 ms and 0.044 at 500 ms in monkey 1; 0.048 and 0.072 in monkey 2). The Jannuzi within-session means, 0.043 to 0.048, lie between the ends.

## Arithmetic before any run (step 3)

Gaussian, P3 linearised; reproduces E29's separations without shared noise (P3 28.4 against E29's 28.5 to 28.8 at 9%, window a; P2 7.47 against 7.54; P1 0.69 against 0.70). Ranges over f, s and T.

| End, window | Readout | Repeats, foil sd | Lures, foil sd | Hippocampus removed: p(old) repeat / lure | Intact p(old \| lure) | C1 → C5 |
|---|---|---|---|---|---|---|
| Low, a | P1 | 0.11 to 0.34 | 0.03 to 0.14 | 0.03 to 0.05 / 0.03 | 0.03 | 0.07 → 0.02 |
| | P2 | 3.9 | 1.1 to 1.6 | 1.00 / 0.18 to 0.35 | 0.09 to 0.16 | 0.09–0.12 → 0.12–0.24 |
| | P3 | 16 to 25 | 4.7 to 10 | 1.00 / 1.00 | 0.416 | 0.20 → 0.67 |
| Low, b | P1 | 0.20 to 0.60 | 0.06 to 0.25 | 0.04 to 0.08 / 0.03 to 0.04 | 0.03 | 0.07 → 0.02 |
| | P2 | 6.7 to 6.8 | 1.9 to 2.8 | 1.00 / 0.50 to 0.85 | 0.21 to 0.36 | 0.14–0.18 → 0.33–0.57 |
| | P3 | 32 to 52 | 9 to 21 | 1.00 / 1.00 | 0.416 | 0.20 → 0.67 |
| High, a | P1 | 0.05 to 0.14 | 0.01 to 0.06 | 0.03 / 0.03 | 0.02 to 0.03 | 0.07 → 0.02 |
| | P2 | 1.16 to 1.17 | 0.34 to 0.48 | 0.13 to 0.14 / 0.04 to 0.05 | 0.03 | 0.07 → 0.03 |
| | P3 | 3.9 to 4.0 | 1.1 to 1.6 | 0.95 to 0.96 / 0.23 to 0.39 | 0.11 to 0.17 | 0.10–0.12 → 0.15–0.26 |
| High, b | P1 | 0.13 to 0.38 | 0.04 to 0.16 | 0.03 to 0.05 / 0.03 | 0.03 | 0.07 → 0.02 |
| | P2 | 3.3 to 3.4 | 1.0 to 1.4 | 0.98 / 0.14 to 0.26 | 0.07 to 0.12 | 0.09–0.10 → 0.09–0.17 |
| | P3 | 12 | 3.4 to 5.1 | 1.00 / 0.92 to 1.00 | 0.38 to 0.42 | 0.19–0.20 → 0.61–0.66 |
| Patients / people | | 1.42 | 0.68 | 0.80 / 0.54 (foils 0.28) | 0.403 | falls |

REC stays 0.73 and LDI 0.336 at every end (rule B cannot move them with E10's hippocampus, which calls no repeat "new").

Why: a factor shared equally by all cells moves the decrementing and other means together, so P3, a ratio of the two, cancels it as it cancels the gain; only the difference in loadings, (k − 1)√r, reaches P3. P1 and P2 sum one group and keep the whole shared variance.

**Needed values, reported and not run.** P3 reaches the patients' 1.42 at window a only at k = 2.9 (r 0.13) or 4.0 (r 0.02), against the recorded 0.92 to 1.42; at window b no k reaches it. P2 reaches 1.42 at window a at r = 0.09 (k 1.42) to 0.20 (k 0.92), inside or near the published range; at window b no r up to 1 brings P2 down to 1.42 at k 0.92. P1 is below 1.42 at r = 0.

## Rule-B lure bins (step 5 diagnosis, arithmetic on E29's scores)

E10's hippocampus calls 0.132, 0.254, 0.418, 0.542 and 0.666 of lures "new" from C1 (most similar) to C5, and 0.069, 0, 0, 0, 0 "old". Under rule B, p(old | lure, level) = p_h(old) + p_h(new) × p(pass). E29's P3 passes every lure (hippocampus-removed p(old | lure) 1.000), so rule B predicts 0.20, 0.25, 0.42, 0.54, 0.67, exactly E29's P3 bins at every end. The rise is the hippocampus's rising "new" share relabelled "old". A level-flat familiarity under rule A (old if either says old) would give p_h(old) + (1 − p_h(old)) p(pass), flat. Rule B and the combination rule in general are model choices that no recording measures; the rule is reported, not changed.

## Predictions

1. Low end: P3 unchanged from E29 within 15% in repeat separation; every hippocampus-removed repeat and lure old under P3; intact p(old | lure) 0.416.
2. High end, window a: P3 repeats 3 to 5 sd, hippocampus-removed p(old) 0.90 to 1.00 for repeats and 0.15 to 0.45 for lures; intact p(old | lure) 0.08 to 0.20.
3. High end, window b: P3 still calls 0.85 or more of lures old with the hippocampus removed.
4. P2: repeats 3 to 5 sd at the low end (window a), 1.0 to 1.4 at the high end (window a); P1 below 0.7 everywhere.
5. No end gives the patients' repeat and lure rates together under any readout.
6. Intact REC 0.72 to 0.75 and LDI 0.336 everywhere; p(old | foil) 0.015 to 0.035.
7. Lure bins rise from C1 to C5 wherever familiarity passes more than the foil rate, under every readout and end, because rule B adds p_h(new) × p(pass) and p_h(new) rises with distance. Under P1 they fall (0.07 to 0.02), following the hippocampus's own "old" answers.

## Fail-fast steps and stop rules

1. Step 1 (done) and the arithmetic (done).
2. **One list, one seed, both noise ends** (evaluation seed 300 list 0; criterion from background seed 0's eight lists). Score the hippocampus-removed arm against the patients first, then the intact model. **Stop rule:** if the hippocampus-removed p(old | lure) − p(old | foil) is below 0.10 at both noise ends under every readout, stop and report.
3. Otherwise **three seeds** (evaluation 300 to 302; criterion from background seeds 0 to 9). Then **ten seeds** (300 to 309) only for noise ends near the band: under some readout and window, hippocampus-removed p(old | repeat) within 0.15 of 0.80 and p(old | lure) within 0.15 of 0.54, or intact p(old | lure) within 0.15 of 0.403.
4. A run whose answer is already known from the previous step is stopped. At most three model processes at once.
5. Model checks on the first list, as E29: mean count 1.49 ± 0.05, pooled ρ within a factor of 1.5 of 4.4, P2 decrement 0.50 ± 0.02, P1 at IT's decrement over 1,024 cells within 0.3 of 1.13. These use E29's independent noise and are unchanged by the shared factor.

## What no run here can decide

- Whether perirhinal noise correlations match IT's; none were found in full text.
- Whether decrementing perirhinal cells share more noise with each other than with other cells beyond the IT ordering measured here, and whether a downstream reader can single them out (P2, P3).
- The combination rule.

## Addition, 2026-11-24, before any run

- **Correction to the needed values.** At the high end (r 0.13), P3 reaches the patients' 1.42 at window a at k = 2.2, not 2.9; 2.9 came from a draft end. `results/e30_arithmetic.json` (`needed_k_for_patients_repeat_z_p3`) holds the committed value. The recorded k is 0.92 to 1.42.

## Addition, 2026-11-24, after the one-list probe

- **Step 2 result** (evaluation seed 300 list 0, criterion from background seed 0's eight lists; `results/e30_probe_scores.json`). Model checks reproduce E29's exactly (mean count 1.490; P2 decrement 0.500; P1 at IT's decrement over 1,024 cells 1.33 and 1.34). Hippocampus-removed p(old | lure) − p(old | foil): low end, P2 0.20 to 0.88 and P3 0.95 to 1.00; high end, window a, at most 0.10 under every readout (P3 0.04 to 0.10); high end, window b, P2 0.08 to 0.29 and P3 0.81 to 1.00. The stop rule is not met, so step 3 follows at both ends.
- **The arithmetic's P3 at the high end was wrong.** At window a it predicted hippocampus-removed repeats 0.95 to 0.96; the probe gives 0.14 to 0.84, and a direct simulation of the model's own counts and readouts with random responder sets gives 0.31 (f 0.09, s 0.051, 2,000 trials). The Gaussian arithmetic linearised P3, a ratio of two population means; at r 0.13 the other cells' mean moves by about 30% of itself on each trial, so the ratio has heavy tails and the foil sd is 0.34, not 0.13. P1 and P2 are sums and were not linearised. `scripts/e30_montecarlo.py` replaces the linearised P3 with that simulation for every end; predictions 1 to 7 stand as written and are scored as written.

## Addition, 2026-11-24, after the three-seed scores and before this test is scored: the patients' foil rate

- **Test.** High noise end, 200 ms window, hippocampus removed, P1, P2 and P3, ten evaluation seeds (300 to 309). The familiarity criterion is set on background foils alone (seeds 0 to 9) so that familiarity calls 0.28 of them old, the patients' foil rate (Kirwan 2012), in place of people's 0.026. Repeats and lures are not used to set it. Script: `scripts/e30_patient_anchor.py`.
- **Prediction** (arithmetic, `results/e30_patient_anchor_prediction.json`): each setting's three-seed separation at the 2.6% anchor, d = Φ⁻¹(p(old | repeat or lure)) − Φ⁻¹(p(old | foil)), carried to the new criterion as p = Φ(d + Φ⁻¹(0.28)), which assumes equal-variance Gaussian signals. Ranges over s, T and f:
  - P1: repeats 0.30 to 0.33, lures 0.28 to 0.30.
  - P2: repeats 0.59 to 0.65, lures 0.33 to 0.44.
  - P3: repeats 0.82 to 0.87, lures 0.38 to 0.52.
  - Patients: 0.80 and 0.54.
- **Expected error.** P3's foil distribution has heavy tails at r 0.13 (addition after the probe), so the Gaussian transfer from the 2.6% tail to the 28% point is least reliable for P3. A scored rate within 0.10 of the predicted range counts as agreement.
