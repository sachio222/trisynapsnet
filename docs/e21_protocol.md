# E21 protocol: the perirhinal familiarity module fed from a stand-in for area TE

Written 2026-11-24, before any E21 computation. This file is not edited after it is committed; later changes go below as dated additions, each written before the step it covers.

## Question

The model's perirhinal familiarity module depresses, at each viewing, the synapses from active inputs onto the familiarity cells that respond (E18: by 13% or 21%, the long-term depression Massey and colleagues 2008 measured in rat perirhinal slices). With the hippocampus removed it calls lures "old" no more often than foils, against 0.26 more in three patients with hippocampal damage (Kirwan and colleagues 2012, Table 2, objects). E20 traced this to the module's input. Since E12 the module reads the code of lateral entorhinal layer II over a 2 s picture, 35.6% active, so any studied picture drives 46% of a foil's active inputs (the shared share a_sh), against 1% to 5% needed for foils to keep 90% of their response after a 128-picture list. A lure's layer II code overlaps its source (score 0.297) barely more than an unrelated picture's does (0.155).

In the recorded anatomy perirhinal cortex receives its visual input mainly from inferotemporal area TE and projects to layers II and III of lateral entorhinal cortex (`results/source_data/perirhinal.md`: Villard and colleagues 2024 after Suzuki and Amaral 1994; Doan and colleagues 2019). E12's path (`scripts/e12_run.py`, `fam_codes`; used by `scripts/e18_run.py` and `scripts/e19_run.py`) feeds the module from layer II, downstream of the stage that stands for perirhinal cortex, so the module's input runs opposite to the recorded direction. E11 fed it from the vision code, its TE stand-in.

E21 asks: fed from a TE stand-in at a recorded IT or TE response density, what are the shared share for unrelated pictures and the lure-against-foil overlap, and do they meet E20's need?

## Inputs

1. **Densities.** The active share a of the input code is set from recorded IT response density, both ends of the range E20 lists: a = 0.067 (median share of pictures driving an IT neuron above half its peak, Rust and DiCarlo 2012) and a = 0.24 (share over 25% of maximum, Mruczek and Sheinberg 2012). No other value is run.
2. **Omniglot stand-in: the model's vision code.** The frozen vision network (121 filters, interest filter, 4 × 4 max pooling, 20,449 units). Its own code keeps 4 winners per position and is about 6.2% active; it is reported as it is. For the two ends each drawing's code is the pooled filter responses with no winner limit (all 121 filters per position, interest filter kept), made binary by keeping the drawing's top share a of units (`entorhinal.top_share`). If a drawing has fewer than a × 20,449 positive units, that end is marked not reachable with the interest filter and is computed again without it, both reported. Drawings: evaluation seed 300, list 0 (E18's and E19's scored list): pairs of its studied drawings (different characters) are unrelated pairs, and its 64 lure sources with their closer lures C1 to C5 (E8b's distortion levels, built by E12's generator) are lure pairs.
3. **Photo stand-in: ResNet-50.** Torchvision ResNet-50 with ImageNet weights, labelled as a stand-in for object-selective cortex, on E16's photographs (`results/source_data/e16_image_urls.json`): 30 lure kinds with two web photographs each and 30 foils. Layers layer3, layer4 and the pooled output are each read and made binary by each image's top share a. Unrelated pairs are the 435 foil pairs; lure pairs are the 30 web pairs, with mirror and hue-rotated pairs reported.

## Measures (per stand-in, layer, end)

- **Shared share** a_sh: for a pair (studied, test), the share of the test picture's active units that are also active in the studied picture; median and mean over unrelated pairs (a_sh,u) and over lure pairs (a_sh,L).
- **Overlap score**: E10's Arc score (`entorhinal.pair_score`), the phi coefficient of two binary patterns; unrelated u, lure c_L, and the lure's position (c_L − u)/(1 − u).
- **Lure and foil transfer** by E20's formulas (`scripts/e20_selectivity.py`): with each cell sampling its inputs at random, two pictures' drives across cells correlate by their score, so the module's responder overlap at response share s is o(s, ρ) = Φ2(z_s, z_s; ρ)/s. Margin rule (E18): T = o. Graded rule (E19's recorded cell, ΔV 6.4 and 10.4 mV): T_L = o(s, c_L) g(d a_sh,L)/g(d), and the same for foils, at d = 0.13 and 0.21. Computed at s = 0.20 (E18's module) and s = 0.067 (the low IT end).
- **Foil kept after 128 pictures** under the graded rule: (1 − g(d a_sh,u))^(o(s,u) N).

## Need (from E20, not changed here)

- Shared share for unrelated pictures, graded rule, foils keeping 0.90 after the list: a_sh,u ≤ 0.009 to 0.015 at s = 0.20 and ≤ 0.027 to 0.046 at s = 0.067 (`results/e20_analytic.json`, `a_shared_needed_graded`). Shown also for foils keeping 0.50 (0.059 to 0.10 and 0.17 to 0.29).
- Lure transfer T_L between 0.19 and 0.49 (E17).
- A stand-in is **inside** at an end if, for at least one of its layers, the median a_sh,u is at most the 0.90 need at some module share s (0.20 or 0.067) and T_L at that s, under some rule, lies within 0.19 to 0.49 for the closest lures (C1 for Omniglot, web pairs for photos).

## Prediction, before the arithmetic

A binary code at density a shares a share a of another picture's active units by chance, and more if the pictures resemble each other. So a_sh,u ≥ a ≥ 0.067 at both ends, above the largest 0.90 need (0.046), for every stand-in whose unrelated score is not negative. Expected: outside at both ends for both stand-ins, and the stop rule met. At a = 0.067 the 0.50 need at s = 0.067 (0.17 to 0.29) may be met; that is reported and does not trigger a run.

## Steps

1. **Arithmetic** (`scripts/e21_te_input.py`, `results/e21_te_input.json`). Compute every measure above for both stand-ins at both ends and set each beside the need. **Stop rule:** if both stand-ins sit outside the need at both ends, stop and report; no model run.
2. **Only if a stand-in is inside at an end**, run the module (E18's FixedLTD at d = 0.13 and 0.21, and E19's Gaussian-rectification rule) on that input, one list and one seed first; a hippocampus-removed lure excess below 0.10 means stop; otherwise 3 seeds. For photos the hippocampus-removed arm needs no hippocampus: old/new comes from familiarity alone with the criterion set on foils (2.6% pass), and lure-minus-foil "old" is compared with the patients' 0.26 and repeat "old" with their 0.80. Any such run gets a dated addition here before it starts.

## Not in E21

- No change to the hippocampus or to its input.
- No value of a, d or s chosen to meet a target.
