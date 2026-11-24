# E25 protocol: do broadly responsive IT neurons respond together, and does the recorded IT matrix, used as the familiarity module's input, give the patients' separation?

Written before any computation. Not edited afterwards; additions go below, dated.

## Background

The model's perirhinal familiarity module weakens, at each viewing, the synapses from active inputs onto its familiarity cells. Its input stands in for area TE of inferior temporal cortex (IT). Three patients with hippocampal damage, shown 30 objects per study block, called 0.80 of repeated objects, 0.54 of similar lures and 0.28 of unrelated foils "old" (Kirwan and colleagues 2012, Table 2), so repeats must sit z_R* = 1.42 and lures z_L* = 0.68 foil standard deviations (sd) above foils.

E23 showed that, to first order in the depression per viewing d, a foil x loses d S(x), S(x) = Σ_p a_sh(p, x) over the L studied pictures, a_sh(p, x) the share of x's active units also active in p, and that Var_x[S] = L σ² + L (L − 1) c̄. Repeats sit z_R = (1 − ā_u) / sd_x[S] above foils. At all orders a picture's plastic drive is F(x) = Σ_j x_j (1 − d)^(n_j) / Σ_j x_j, n_j the number of studied pictures in which unit j is active; E22 derived d = 0.0011 to 0.385 per viewing.

E24 found that a code matched to recorded per-unit shares reaches both needs at L = 30 when its units are independent, and fails when its correlation sits on the broad units, as the TE stand-in's does (stand-in: r = −0.12 between a pair's mean lifetime sparseness and its signal correlation, mean binary correlation 0.022 among the broadest tenth of units, sd across pictures of the mean share of a picture's active units 0.040). The only recorded relation read is Tamura, Mori and Kaneko 2014: r = +0.07 between pair sparseness and signal correlation (sparser pairs slightly more correlated), median signal correlation 0.07, adjacent pairs 0.24, all within 1.4 mm.

## Data

- **Triple-N** (Li and colleagues 2026, CC BY 4.0): the Brain-Score static assembly `Li2026` (version jJWOONfWTN3pbp6clmE3Ea8eQ9ZZb_D6, sha1 bb59217628132183a57ef10bb9017d857816ed53), mean firing rate 70 to 170 ms after onset, averaged over 4 to 8 repeats, 1,000 NSD natural scenes × 47,503 units. Units carry `region`, `unittype` (SU single unit, MUA multi-unit, NonSom non-somatic) and `reliability_window` (split-half Spearman-Brown reliability at 70 to 170 ms). Structure read before this protocol: 37,481 IT units, 7,314 IT single units, 4,171 of them with reliability_window > 0.4 (the Brain-Score selection), 10,415 reliable IT MUA, 6,473 reliable IT NonSom; 21,059 reliable IT units in all.
- The static matrix holds no trial-level responses and no baseline, so "significantly above baseline" cannot be computed from it. Only the half-of-peak share is computed. This is stated, not worked around.
- **Jannuzi and colleagues 2026** (CC BY 4.0), only if step 2 passes for repeats.

## Unit sets

Main: IT single units with reliability_window > 0.4. Reported separately: reliable IT MUA; all reliable IT units pooled (21,059, close to the stand-in's 20,449 units); units in anterior-labelled patches (labels starting with A, the TE end); all IT single units without the reliability cut.

## Step 1: share, sparseness and correlation against breadth

- Share per unit: fraction of the 1,000 images on which the unit's mean rate exceeds half its peak (over the 1,000). Mean, median, sd, quantiles, against Rust and DiCarlo 2012 (mean 0.094, median 0.067, sd 0.060 to 0.179).
- Lifetime sparseness S on rates, against Rust and DiCarlo (mean 0.376) and Tamura (median 0.29 raw).
- Signal correlation: Pearson r between two units' mean rates over the 1,000 images, all pairs. Because the rates are means over 4 to 8 repeats, residual trial noise lowers r; a corrected value r / √(rel_i rel_j) is reported beside it. Within-session pairs (recorded together) are reported separately as the closest analogue of Tamura's within-1.4 mm pairs.
- Correlation against breadth: (a) r between a pair's mean S and its signal correlation (Tamura's measure; stand-in −0.12, Tamura +0.07); (b) mean signal correlation by decile of share for both units of the pair; (c) mean binary correlation (phi) of the half-peak codes among the broadest tenth of units against all units; (d) sd across images of the mean share of an image's active units (stand-in 0.040).

## Step 2: the recorded matrix as the module's input

- Code: unit j is active on image i when its mean rate exceeds half its peak. Images play the pictures.
- Lists: L = 30 (20 lists) and L = 128 (10 lists) drawn at random from the 1,000 images. Repeats are the studied images themselves. Foils are all remaining images except each studied image's lure.
- Lures: Triple-N has no designed lures. Each studied image's lure is the non-studied image with the highest Pearson correlation of population vectors over the unit set's z-scored rates. This is a rough check only, labelled "nearest-neighbour lure"; it is chosen by the same responses it is scored on, so it overstates lure similarity relative to a designed lure.
- Separations: z_R and z_L to first order and at all orders at d = 0.0011 and 0.385, mean and sd over lists; E23's terms σ², c̄ and the share of variance in the covariance term; measured lure transfer T = (a_sh,L − ā_u) / (1 − ā_u).
- Controls: each unit's responses shuffled across images (keeps every unit's share, removes all correlation), and random subsets of units (1,000, 2,000, 4,171) to show whether the spread falls with unit count (independent units) or stays (shared factor).
- Trial noise check: the matrix holds means, so a repeat is identical to its study viewing. A check adds independent Gaussian noise to each unit at each viewing with single-trial variance n × var_signal × (1 − rel) / rel, rel the unit's reliability_window and n = 4 and 8 (the repeat range), before thresholding. Gaussian noise on rates is an approximation.

## Step 3 (only if step 2 passes for repeats)

Jannuzi and colleagues 2026: per IT unit, for the mnemonic similarity task's lure pairs, the similarity of the unit's response to a lure and to its source image, set beside the 0.19 to 0.49 lure transfer the separation needs (E17) and beside T* = z_L*/z_R (E22). Its units come from separate sessions, so per-unit lure-versus-source similarity is used, not population vectors. Exact measure fixed in a dated addition after reading the file structure, before computing.

## Predictions

1. Recorded single units respond to more images than the stand-in: median half-peak share above 0.067 (natural scenes with several objects), sd inside or above 0.060 to 0.179; lifetime sparseness below 0.5.
2. Mean signal correlation between IT single units, all pairs, lies above Tamura's 0.07 (natural scenes share contrast and clutter, which drive many units together), and within-session pairs above across-session pairs.
3. Broad pairs are more correlated than narrow pairs: r between pair mean sparseness and signal correlation is negative, the sign of the stand-in, not Tamura's +0.07. The broadest tenth's mean phi exceeds the all-unit mean.
4. The sd across images of the mean share of active units is at or above the stand-in's 0.040.
5. With the recorded code as input, repeats at L = 30 stay below 1.0 foil sd at both ends of d, so the stop rule ends E25 at step 2. Shuffling raises repeats several times. Subsets of units change the separation little.
6. Nearest-neighbour lures carry transfer above 0.19 but their z_L is below 0.68 because z_R is low.

## Stop rule and decision

- If repeats stay below 1.0 foil sd at both ends of d at L = 30 on the main unit set, report and stop: step 3 is not run, and a perirhinal module fed by recorded IT at the recorded half-peak threshold does not give the patients' separation under the depression rule of E19 to E23.
- If repeats reach 1.0 at either end at L = 30, run step 3.
- If repeats reach 1.42 and nearest-neighbour lures 0.68 at L = 30, the next step after E25 is a module run on the recorded code; not part of E25.

## Outputs

Script `scripts/e25_recorded_it.py` (data paths passed as arguments; data never committed), output `results/e25_recorded_it.json`, write-up `results/e25.md`.

## Addition, 2026-11-24 (after steps 1 and 2 ran)

- The stop rule did not end E25: on the main unit set, repeats at L = 30 reach 2.79 foil sd at d = 0.385 (0.82 at d = 0.0011), so step 3 is due.
- Step 3 could not be run. The Jannuzi and colleagues figshare files (doi 10.6084/m9.figshare.30813176) return HTTP 403 on the storage redirect and HTTP 202 with no content from the alternate download address, for an automated client. The folder made for them is empty. Step 3 waits until the IT lure files (`procData_Lure_FR_IT_Final.mat`, `procData_Lure_FV_IT_Final.mat`, `procData_Lure_VE_IT_Final.mat`, with `README_procData.txt` and `count_spikes.m`) are downloaded by hand into that folder.
- One check added before writing up, not in the method above: the half-peak share with the peak taken over random 300-image subsets (Rust and DiCarlo's image count), because a peak over 1,000 images is higher and lowers every share. Script `scripts/e25_share_300.py`, output `results/e25_share_300.json`.

## Addition, 2026-11-24 (before step 3 is computed)

The Jannuzi and colleagues 2026 files were downloaded by hand (sizes match figshare): `procData_Lure_{FR,VE,FV}_{IT,HC}_Final.mat`, `README_procData.txt`, `count_spikes.m`. Structure read before this addition, no measure computed: each file holds, per unit, spike times and spike counts to a novel source image and, later in the session, its lure, one trial each; columns are lure pairs, ordered within each session by CORnet IT similarity, with per-pair CORnet correlation (`CORnet_IT_RSI`). The stored counts equal counts from 150 to 500 ms after onset. Monkey 1 (FR): 429 IT and 433 HC units over 133 pairs per session; monkey 2 (VE): 595 IT units over 80 pairs; FV pools both at 80 pairs. Image IDs code the session, not the source database, so the mnemonic similarity task's own pairs cannot be picked out of these files; the paper states that most images came from Ecoset.

Step 3 measures, per monkey file (FR, VE), on all lure pairs and on the most similar third by CORnet correlation:

- **Graded similarity per unit.** r_L, Pearson r over the session's pairs between the unit's count to each source and to its own lure; r_U, the mean r with lures mismatched to other pairs (all circular shifts). Without exact-repeat files a repeat ceiling r_R is estimated per unit from Poisson count noise, (var − mean)/var of its source counts, labelled an estimate. Normalised lure similarity N = (r_L − r_U)/(r_R − r_U), reported as the ratio of unit means and as the median over units with r_R > 0.1.
- **Binary transfer, as in the model.** Each unit is active on an image when its count exceeds half its peak count over the session's sources. Pooled over units, a_sh,L is the share of source-active (unit, pair) cases also active on the lure, ā_u the same with mismatched lures, and T = (a_sh,L − ā_u)/(1 − ā_u). A repeat would also score below 1 under single-trial noise, so T is set beside the need both raw and divided by a Poisson-simulated repeat T (two Poisson draws at each source count).
- **Window check:** 200 to 500 ms, the paper's analysis window.
- **Needs:** 0.19 to 0.49 (E17), and z_L*/z_R from step 2: 0.68/2.79 = 0.24 at d = 0.385 without trial noise, 0.68/1.32 to 0.68/1.02 = 0.52 to 0.67 with it.
- **Extra, labelled:** the same measures on the HC files (CA3 and dentate gyrus together), set beside the model's normalised lure-source overlap for closer lures C1 (E13: vision input 0.49, DG 0.73, CA3 completion 0.56; E12: entorhinal layer II transfer (0.297 − 0.155)/(1 − 0.155) = 0.17). Model lures are Omniglot drawings and recorded lures are MST-style photograph pairs, so the comparison is direct in measure, not in stimulus.

Prediction: IT normalised lure similarity N lies inside 0.19 to 0.49 for the most similar third and below it over all pairs; binary T is lower than N; HC N is below IT N (pattern separation), and below the model's CA3 0.56.

## Addition, 2026-11-24 (correction after step 3 ran)

The addition above gives monkey 1's HC file as 433 units; the file holds 422 (monkey 2's HC file holds 325). The IT counts above are as read. No measure or prediction changes.
