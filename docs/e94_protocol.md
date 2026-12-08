# E94 protocol: Full-scale (`N = 21,500`) unseen MST evaluation and graded lamellar DG lesion curve

Written 2026-12-07, before any E94 run. Directly tests whether E93's `u = 0.19` MST collapse (`77.1%–80.4%` lures called "new" at scaled-down `N = 3,400`) is a finite-size scaling artifact or a genuine upper bound on unrelated overlap, and evaluates the full combined E91 + E92 + E93 model at mouse CA3 input count (`N = 21,500`, ~430 active cells per item, Watson wiring) on unseen MST lists and the graded 10-lamella DG lesion curve.

## 1. Exact architecture and zero-behaviour-fit calibration

1. **EC + DG:** Amended E92 `ColumnarInputs` (`D = 2,048` co-tuned EC feature assemblies, independent per-neuron trial noise matched to `u ∈ {0.07, 0.19}`, `R = 0.80`, `T = 0.681`) feeding `dg_4x10_s1.0_D2048` (30,000 granule cells, 4 EC assemblies × 10 positive log-normal synapses, $\sigma_{\ln w} = 1.0$, per-cell homeostatic weight normalization; zero negative weights, zero learning), 10-lamella local feedback inhibition (2% target per lamella), 10-lamella mossy topography, and E91 drive-determined 65% granule bursting (calling the live `fd.dg_responses` hook so all 600 active lamellar granule cells participate in the 65% burst mask, fixing a stale-closure bug caught on a 1-list dry run where only ~6.5% bursted and stored sparsity dropped to `266.5` cells instead of `434.7`).
2. **Lamella-preserving lift to `N = 21,500`:** Each of the 10 septotemporal lamellae (`340` cells in `n0 = 3,400`) is lifted uniformly to `2,150` CA3 cells (`21,500` total), preserving contiguous lamellar topography (`[lam*2150 : (lam+1)*2150]`). Recurrent CA3 wiring `S` is drawn globally across all `21,500` cells from `WATSON_RATES` (preserving longitudinal CA3 association fibers across lamellae), with `s = 1.828` (`S_MODEL`) and `mossy_recall = 1.0`.
3. **Recall dynamics (MPS `fp32` exact match to CPU `step_dynamics`):**
   - `burst_only_control` (`56 ms` window, `control` plateau/LTP weights `p = 0.30, f = 0.0785`): pure `N = 3,400 → 21,500` scaling control matching E93's exact recall window and weights.
   - `burst_win150_control` (`150 ms` settled window, `count_from = 94 ms`, `control` weights): full theta-scale dynamics with strictly physiological potentiation (no grade-C `T = 0.74`).
   - `burst_win150_0.74` (`150 ms` settled window, `count_from = 94 ms`, `0.74` weights): E92's joint-target winner.
4. **Zero-behaviour-fit recall gain:** On 1 background list (`seed 0, list 0`), bisect the single recall gain multiplier `m` on `intact` so mean joined CA3 cells equals mean stored cells (`~430`, 2% of 21,500). Hold `m` fixed across all 16 background lists (`seeds 0..3`, 4 lists/seed), all 40 unseen evaluation lists (`seeds 600..609`, 4 lists/seed = 7,680 test trials per condition), and all 6 lamellar lesion arms.
5. **Graded lamellar DG silencing at recall:** On the exact same stored memory and recurrent matrix `W`, silence `0` (`intact`), `2` (`lesion_20`), `3` (`lesion_30`), `5` (`half_dg`), `7` (`lesion_70`), and `10` (`no_dg`) of 10 lamellae by zeroing `mossy`, `mossy_single`, and mossy `ffi` on cells `[cut:]` (`cut = (10 - n_les) * 2150`). `support` is computed on the corresponding feedforward-selected CA3 assembly (`intact` mossy pattern on `[:cut]`, perforant `kwta` on `[cut:]`).
6. **Decision rule & diagnostics:** Primary score uses the exact E52/E71/E93 two-question rule with `n` and `s` locked solely on the 16 `intact` background lists and applied unchanged to all 40 unseen evaluation lists and all lesion arms. Secondary criterion-free diagnostics (`AUC` of `B_lure` vs `B_foil` and `B_rep` vs `B_foil`, plus `B_mean`, `sup_mean`, `joined_mean`, `athorny_share`) are also logged per arm.

## 2. Core conditions run (M5 Pro MPS GPU)

1. `u0.19_T0.68`, `R = 0.80`, `burst_only_control` (pure `N` scaling check vs E93)
2. `u0.19_T0.68`, `R = 0.80`, `burst_win150_control` (theta window + physiological weights)
3. `u0.19_T0.68`, `R = 0.80`, `burst_win150_0.74` (E92 joint-target winner at `u = 0.19`)
4. `u0.07_T0.68`, `R = 0.80`, `burst_win150_control` (full-scale `u = 0.07` physiological weights)
5. `u0.07_T0.68`, `R = 0.80`, `burst_win150_0.74` (full-scale `u = 0.07` E92 winner)

## 3. Predictions (written before any run)

1. **P1 (`u = 0.19` rescue at `N = 21,500`):** Moving from `N = 3,400` (E93: `77.1%` lures called "new", `LDI = -0.039`) to `N = 21,500` rescues `u = 0.19, R = 0.80`, cutting lures called "new" to `≤ 0.25` in `burst_win150_0.74` (and by more than half in `burst_only_control` / `burst_win150_control`), with `LDI ≥ 0.15` and intact foil rejection `≥ 0.80`.
2. **P2 (`u = 0.07` full-scale preservation):** `u = 0.07, R = 0.80` at `N = 21,500` preserves young-adult intact MST (`lure old 0.30–0.50`, `lure similar 0.35–0.55`, `lure new ≤ 0.20`, `foil new ≥ 0.82`) and a monotonic similarity-bin gradient across MST bins 1–5.
3. **P3 (Graded lamellar Patient BL curve at `N = 21,500`):** Silencing `20%–50%` of DG lamellae shifts lures strongly toward "old" (`+0.20` to `+0.45`, bracketing patient BL's `0.750`) and collapses "similar" calls (`≤ 0.25`) across both `u = 0.07` and `u = 0.19`, while keeping athorny share `≤ 0.01`.
4. **P4 (Foil false-alarm test under fixed criterion):** Holding intact `n` fixed under partial lamellar silencing will still raise foil false alarms at `N = 21,500` (confirming that foil protection under lesion requires a downstream comparator or criterion shift rather than larger `N`), or if `N = 21,500` suppresses `B_foil` enough to keep foils mostly "new" (`≥ 0.70`), that falsifies our CA3-only limitation hypothesis.
