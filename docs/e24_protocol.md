# E24 protocol: is the TE stand-in's spread of responses across units inside the recorded IT range, and would a code matched to that range give the patients' separation?

Written before any computation. Not edited afterwards.

## Background

The model's perirhinal familiarity module weakens, at each viewing, the synapses from active inputs onto its familiarity cells. Its input is a stand-in for inferotemporal area TE: the model's vision code on Omniglot drawings, with each drawing's most active share a of units kept (a = 0.067 or 0.24, the recorded IT shares of pictures per neuron). Three patients with hippocampal damage called 0.80 of repeated objects, 0.54 of similar lures and 0.28 of unrelated foils "old" (Kirwan and colleagues 2012, Table 2), so repeats must sit z_R* = 1.42 and lures z_L* = 0.68 foil standard deviations (sd) above foils.

E23 showed that, to first order in the depression per viewing d, a foil x loses d S(x), with S(x) = Σ_p a_sh(p, x) over the L studied pictures and a_sh(p, x) the share of x's active units also active in p. Over foils,

Var_x[S] = L σ² + L (L − 1) c̄,

and repeats sit z_R = (1 − ā_u) / sd_x[S] foil sd above foils, ā_u the mean shared share of unrelated pairs. Lures sit z_L = T z_R, with T = (a_sh,L − ā_u) / (1 − ā_u) the lure's transfer. On the stand-in, 98% of the variance is in the covariance term, and z_R is 0.13 (a = 0.067) and 0.08 (a = 0.24) at L = 128. Each unit's count of responses over the 128 studied pictures has sd 15.1 at a = 0.067, against 2.8 for units responding independently at rate a.

## Question

1. Is the stand-in's distribution, across units, of the share of pictures each unit responds to (and of lifetime sparseness) inside the recorded IT distribution across neurons?
2. Would a code whose units follow the recorded distribution reach z_R* and z_L*, at L = 30 (Kirwan's study block) and L = 128, with independent units and with the recorded correlation between IT neurons?

## Recorded values to use (full text read)

- Share of pictures per neuron, over half of the neuron's peak, 142 IT neurons, 300 natural images (Rust and DiCarlo 2012, Results and Fig. 4): mean 0.094 ± 0.01 SEM, median 0.067. The SEM is printed rounded to 1%, so the sd across neurons computed from it, SEM × √142, lies between 0.060 (SEM 0.5%) and 0.179 (SEM 1.5%), central 0.119.
- Same measure, looser criteria (Mruczek and Sheinberg 2012): median 0.20 (significant against spontaneous) and 0.24 (over 25% of baseline-to-peak), 252 putative excitatory neurons.
- Lifetime sparseness S (Rolls and Tovee, rescaled) across IT neurons: mean 0.376 ± 0.017 SEM over 142 neurons, so sd 0.20 (Rust and DiCarlo 2012); median 0.29 over 197 visually responsive neurons with raw rates and 0.74 with baseline subtracted, 100 stimuli (Tamura, Mori and Kaneko 2014); range 0.05 to 0.94 over 94 neurons (Zoccolan and colleagues 2007).
- Signal correlation (Pearson r between two neurons' mean responses over 100 stimuli), 4,191 IT pairs within 1.4 mm, anaesthetised macaques (Tamura, Mori and Kaneko 2014): median 0.07; adjacent pairs (same tetrode) median 0.24; pairs 0.4 mm or more apart below 0.1. Noise correlation: median 0.02; adjacent 0.09.

## Predictions

1. The stand-in's per-unit share has mean a by construction, so at a = 0.067 its mean sits at the recorded median, below the recorded mean 0.094. Its sd across units, 15.1/128 = 0.118, lies inside the recorded 0.060 to 0.179. Its median lies below the recorded median 0.067, and about a third of its units respond to no picture. So on mean and sd the stand-in is inside the recorded range, and the shape (a large silent share and a tail of units responding to most pictures) is the only possible departure; the recorded histogram's tail is in a figure only, so the tail itself cannot be compared beyond the sd.
2. At a = 0.24 the stand-in's per-unit sd (27.5/128 = 0.21) lies above the Rust and DiCarlo range; the Mruczek and Sheinberg medians give no sd.
3. The stand-in's units correlate more than recorded IT neurons: the median Pearson correlation between two units' graded responses across pictures is above 0.07, and above 0.24 for the binary codes' latent equivalent.
4. Shuffling each stand-in unit's responses across pictures (same per-unit shares, no correlation between units) cuts the foil spread by more than three times, so the correlation between units, not the per-unit distribution, makes most of the spread.
5. A synthetic code with the recorded per-unit distribution, 20,449 independent units (the stand-in's count), reaches z_R* and z_L* at L = 30 and at L = 128, at both ends of the recorded sd.
6. With every pair of units correlated at the recorded median signal correlation (0.07), the spread stops falling with unit count, and z_R falls below z_R* at L = 128; at L = 30 it reaches z_R*. At the adjacent-pair value (0.24) neither list length reaches it.
7. Verdict: the stand-in's per-unit distribution is inside the recorded range at a = 0.067; the stand-in fails because its units are more correlated than recorded IT neurons. A recorded-matched code reaches the patients' separation at Kirwan's list length only if correlations between TE inputs to perirhinal cortex are near the recorded median or lower.

## Method

Arithmetic only. No module run, no study loop.

- Stand-in, Omniglot: E22's cached binary codes (evaluation seed 300, list 0; 128 studied, 64 foils, 64 repeats, 64 list lures, 320 closer lures). Per-unit share over the 192 unrelated pictures (studied plus foils), its mean, median, sd, quantiles and silent share; lifetime sparseness S = (1 − a_RT)/(1 − 1/n) on the binary codes. The graded activations behind the codes (E22's dense vision code before the top-share step, rebuilt by the same functions) give S, the share over half of each unit's peak, and the Pearson signal correlation over pairs, for comparison with the recorded measures, which are on firing rates.
- Stand-in, photographs: ResNet-50 (ImageNet weights) layer3, layer4 and pooled layer on E16's 30 foils and the first image of each of 30 lure pairs, the same measures at a = 0.067 and 0.24. With these 60 pictures, the E23 identity at L = 30: the 30 pair images studied, the 30 foils as foils, the second image of each pair as its lure.
- Shuffle control: each unit's responses permuted across pictures independently, per-picture counts no longer fixed; spread and z_R at L = 30 and 128.
- Synthetic codes: per-unit shares p_j drawn from distributions matched to the recorded values. Ends: a beta distribution with mean 0.094 and sd 0.060, and one with sd 0.179; a beta and a log-normal matched to mean 0.094 and median 0.067 (their sd reported beside the recorded range); and, for the looser criteria, a beta with median 0.24 and the same concentration as the mean-median beta. Each picture's unit j is active when a latent Gaussian z_j = √ρ g + √(1 − ρ) e_j exceeds Φ⁻¹(1 − p_j), with g shared by all units for that picture. ρ = 0 (independent), 0.07 and 0.24. Because the recorded r is on rates and the code is binary, the latent ρ is set two ways: equal to r, and chosen so that the mean binary phi equals r; both are reported. Noise correlation, 0.02 and 0.09, enters as a second shared factor drawn fresh at each viewing, so a repeat differs from its studied viewing only by that factor.
- Lures: each unit copies its source picture's bit with probability q and otherwise takes the bit of a fresh unrelated picture, q = 0.58 and 0.61, the closest-lure transfers measured on the stand-in (E22). This lure similarity comes from the stand-in, not from a recording.
- Separations: z_R and z_L to first order, and at all orders with plastic drive F(x) = Σ_j x_j (1 − d)^(n_j) / Σ_j x_j, at the derived ends d = 0.0011 and 0.385, and the best d inside that range (as in E23). L = 30 and 128; 1,000 foils, 1,000 lures and the L studied pictures as repeats per list; 5 lists per condition; mean and sd over lists. M = 20,449 units throughout, with the independent-unit result also given at other M because its spread falls with M.

## Stop rule and decision

- If the recorded-matched code fails z_R* at L = 30 at an end of the recorded per-unit range with independent units, the per-unit distribution is not the fix and no TE stand-in matched to it would help.
- If it passes with independent units and fails at the recorded median correlation, the next part to set beside recordings is the correlation between TE neurons that project to perirhinal cortex, over the whole population rather than within 1.4 mm.
- If it passes at L = 30 at every recorded end and correlation, the next step is a module run on a recorded-matched TE code. That run is not part of E24.

## Outputs

Script `scripts/e24_te_unit_stats.py`, output `results/e24_te_unit_stats.json`, sources `results/source_data/e24_sources.json`, write-up `results/e24.md`.
