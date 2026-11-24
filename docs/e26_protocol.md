# E26 protocol: how much does one viewing suppress recorded IT responses, how noisy is a single trial, and does that suppression give the patients' separation?

Written before any computation. Not edited afterwards; additions go below, dated.

## Background

The model's perirhinal familiarity module weakens, at each viewing, the synapses from active inputs onto its familiarity cells by a fraction d per viewing. Its input stands in for area TE of inferior temporal cortex (IT). Three patients with hippocampal damage, shown 30 objects per study block, called 0.80 of repeated objects, 0.54 of similar lures and 0.28 of unrelated foils "old" (Kirwan and colleagues 2012, Table 2), so repeats must sit z_R* = 1.42 and lures z_L* = 0.68 foil standard deviations (sd) above foils.

E22 derived d from perirhinal slice long-term depression and IT spike counts: 0.0011 to 0.385 per viewing. E25 fed the module with recorded IT (Triple-N, 4,171 reliable single units, half-peak code): at a list of L = 30, repeats reach 0.82 foil sd at d = 0.0011 and 2.79 at d = 0.385; trial noise estimated from each neuron's reliability lowers the high end to 1.02 to 1.32. On designed lures (Jannuzi and colleagues 2026), an IT unit's lure keeps T = 0.29 to 0.41 of a repeat's binary similarity, so z_L ≈ T z_R. The open number is the in-vivo size of single-exposure suppression and its trial-to-trial noise.

## Data

Jannuzi BGL, Rust NC and colleagues 2026 (J Neurosci, doi 10.1523/JNEUROSCI.0833-25.2025), data doi 10.6084/m9.figshare.30813176, CC BY 4.0. Read from where they were downloaded (md5 checked against figshare's: Fam FR a49ee2b9…, VE d7447922…, FV 54442e14…), never committed.

- `procData_Fam_{FR,VE,FV}_IT_Final.mat`: per unit and image, spike times (microseconds from image onset) to an image's novel presentation (`novelST`) and its exact repeat (`familiarST`); behaviour per session and image (`novelBeh`, `familiarBeh`: 1 when the report was correct); `nback` per image column; `numUnitPerSess`. Structure read before this protocol: monkey 1 (FR) 429 IT units in 10 sessions × 213 images, n-back 23 to 26; monkey 2 (VE) 595 units in 14 sessions × 142 images, n-back 7 to 10; pooled (FV) 1,024 units × 142 images.
- `procData_Lure_{FR,VE,FV}_IT_Final.mat`: the same for a novel image and, about N trials later, its first-seen similar lure (`lureST`, `lureBeh`), 133 (FR) and 80 (VE) pairs, columns ordered by CORnet-S similarity within a session (E25).
- Paper methods read before this protocol: each trial shows one image for 500 ms during fixation, then the monkey saccades to report novel or repeated. Repeats and lures follow their source after about 24 (monkey 1) or 8 (monkey 2) intervening images. Lures were rewarded as novel. The paper counts spikes 300 to 500 ms after onset for its analyses ("RS increased in strength over the 500 ms") and matches populations at 200 to 500 ms. The paper's unit d′ (novel minus repeat over the mean sd, 300 to 500 ms) has mean 0.082 in IT.
- Triple-N (Brain-Score `Li2026`, as in E25), for the step 2 model calculation only.

Within a session, the units were recorded at the same time with the same images. Across sessions the images differ; the pooled population aligns image columns across sessions without regard to image (the paper's pseudopopulation), which assumes no correlation between sessions.

## Step 1: single-exposure suppression and single-trial noise (Fam IT files)

Window: 300 to 500 ms (main); 200 to 500 ms and 150 to 500 ms beside it.

- **d_vivo per unit** = 1 − mean repeat count / mean novel count over images. Distribution (median, quartiles, 5th and 95th percentiles) over units with mean novel count ≥ 0.5 spikes in the window, and over all units with a nonzero novel mean.
- **d_vivo pooled** = 1 − total repeat spikes / total novel spikes, per monkey and pooled, with a 95% bootstrap interval over images (resampling image columns).
- **Lag**: d_pooled at each n-back value within each monkey, and between monkeys (7 to 10 against 23 to 26 back).
- **Single-trial noise**: each image was seen once as novel and once as repeat, so per unit the image-driven (signal) variance is Cov_images(N, R) and the trial noise variance is (Var N + Var R)/2 − Cov(N, R). Reported: noise Fano factor (noise variance / mean count), noise-to-signal ratio ρ = noise variance / signal variance, and the coefficient of variation of novel counts.
- **Population separation, single trials, no fitted weights**: each image's summed count over units (equal weights). z_pop = (mean novel sum − mean repeat sum) / sd of novel sums, in novel sd. Within each session (simultaneous units, mean over sessions) and over the pooled population (pseudopopulation), and against the number of units (random subsets). A second no-fit variant sums each unit's count divided by that unit's novel sd.
- **Fitted readout, labelled as fitted**: a cross-validated linear discriminant (Fisher, shrinkage covariance) trained on novel against repeat, 10-fold over images, z on held-out images in novel sd.

## Step 2: d_vivo in the E23/E25 separation calculation

The module's d is the fraction by which one viewing lowers a repeat's plastic drive. d_vivo is the fraction by which one viewing lowers a repeat's IT response, so d = d_vivo is the direct identification; it is a choice, stated as one. Run on the Triple-N reliable single-unit half-peak code with E25's lists (seed 25; 20 lists of 30, 10 of 128), with E25's all-order formula, at d = d_vivo pooled (main, per monkey and pooled) and at the ends of its bootstrap interval:

- noiseless means;
- with recorded single-trial noise: Gaussian noise added to each Triple-N unit's mean rate with variance ρ × that unit's variance over images, ρ the median recorded noise-to-signal ratio (main) and its quartiles (beside), at study and at test, as E25 did with reliability-based noise.
- Lures: z_L = T z_R with T = 0.29 to 0.41 from E25.

Compare with z_R* = 1.42 and z_L* = 0.68 at L = 30 and L = 128.

## Step 3: lures recorded directly (Lure IT files)

Same readout as step 1: z_L,pop = (mean novel sum − mean lure sum) / sd of novel sums, equal weights, within session and pooled, all pairs and by CORnet similarity third (first third of columns most similar). Lure suppression 1 − lure/novel pooled. Compare with 0.68. Fitted LDA beside it, labelled.

## Step 4: the monkeys' own behaviour

From the same files: hit rate on repeats (familiarBeh), false-alarm rate on novel images (1 − novelBeh, from both file types), false-alarm rate on lures (1 − lureBeh), overall and by similarity third, and the behavioural separations Φ⁻¹(hit) − Φ⁻¹(FA novel) and Φ⁻¹(FA lure) − Φ⁻¹(FA novel). Labelled as monkey behaviour, set beside the neural separations, and used to fit nothing.

## Predictions

1. d_vivo pooled at 300 to 500 ms lies between 0.04 and 0.20 in each monkey, inside the slice-derived range 0.0011 to 0.385 and below E22's needed 0.24 for an 11% immediate-repeat drop (Meyer and Rust 2018, 150 to 400 ms). It is larger at 300 to 500 ms than at 150 to 500 ms.
2. Per-unit d_vivo is spread widely: interquartile range wider than 0.2, with at least 20% of units below zero.
3. No lag trend is detectable within a monkey over four adjacent n-back values (bootstrap intervals overlap).
4. Single-trial noise dominates image signal: median ρ above 1, noise Fano factor between 0.8 and 2.
5. Equal-weight population separation: within a session (about 40 to 50 units) z_pop between 0.2 and 0.7; pooled pseudopopulation (429 or 595 units) between 0.8 and 2.0, rising with unit count. The fitted LDA is no better than the equal-weight sum on held-out images.
6. Step 2: at d = d_vivo, L = 30, noiseless repeats lie between E25's 0.82 and 2.79 and below 2.0; with recorded noise, repeats fall below 1.42 and lures below 0.68. At L = 128 both fall short.
7. Step 3: recorded lures sit between 0.0 and 0.5 novel sd from novel images on the pooled equal-weight readout, below 0.68, and highest for the most similar third.
8. Step 4: the monkeys' repeat hit rates above 0.9 and novel false-alarm rates below 0.1, so the behavioural repeat separation exceeds 2.5 and is far above the equal-weight neural separation within a session; lure false alarms rise with lure similarity.

## Stop rules

- If the pooled bootstrap interval of d_vivo includes zero in a monkey, that monkey's d_vivo is reported as not measured and is not fed into step 2.
- Step 2 is arithmetic on cached data and runs whatever d_vivo is. A module run follows only if, with recorded noise, repeats reach 1.42 and lures 0.68 at L = 30.
- If the within-session equal-weight separation and the pooled one disagree in sign, the pooled value is not reported as a result.
