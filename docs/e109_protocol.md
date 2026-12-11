# E109 Protocol — Frozen-Gain Check Across Plasticity Rules (`p = 0.30` gains applied unchanged to `p = 0.80` and uniform `+25%`)

**Branch:** `e37-fitted-potentiation`
**Pre-registered before writing `scripts/e109_frozen_gain_check.py`.**

## 1. Scientific Motivation

In Experiments E107 and E108, inhibitory recall gains `(gt_r, ga_r)` were recalibrated per plasticity rule on each network's background list (`bg0`) to hold the recall ensemble at `364` thorny + `66` athorny (`430` total cells). Between `p = 0.30` and `p = 0.80`, this refit raised `gt_r` from `4.22` to `4.95` (`u = 0.07, R = 0.80`) and from `4.59` to `5.32` (`u = 0.19, R = 0.67`).

That raises a direct mechanistic question: how much of the non-plateau stored-cell dropout observed in E108 (`rep_nonplateau`: `0.39–0.52` at `p = 0.30` down to `0.18–0.27` at `p = 0.80`) is driven by **dynamic feedback inhibition** (`I_PV = g_T * O_T` rising automatically as more plateau cells fire strongly), versus by the **per-rule gain refit** holding total activity fixed at `430` cells? And does uniform `+25%` still beat `p = 0.30` on repeat recall when both rules share the exact same frozen `p = 0.30` gains?

## 2. Exact Design

- **Circuit & inputs:** Exact two-layer Watson-segregated CA3 (`N = 21,500`, `LOAD = 128`, `150 ms` recall, `94–150 ms` spike count window, smooth `20 ms` cue onset ramp, `0.56x` athorny perforant scaling) from E107/E108.
- **Corners (2):**
  1. `u = 0.07, R = 0.80` (`u0.07_T0.68`, `R = 0.80`)
  2. `u = 0.19, R = 0.67` (`u0.19_T0.68`, `R = 0.67`)
- **Seeds & splits:** `5` independent networks (`s = 0..4`) × `2` lists (`bg0`, held-out `eval0`).
- **Frozen-gain protocol:** For each `(corner, seed)`:
  1. Calibrate study gains `(gt_st, ga_st)` on `bg0` (identical to E108).
  2. Calibrate recall gains `(gt_r, ga_r)` **once** under `p = 0.30` on `bg0` (targeting `364` thorny, `66` athorny).
  3. Freeze `(gt_r, ga_r)` unchanged (zero refit) and evaluate all three rules on both `bg0` and `eval0`:
     - `p0.30` (baseline verification against E108)
     - `p0.80` (frozen `p0.30` gains)
     - `u0.25` (uniform `+25%`, frozen `p0.30` gains)
- **Total runs:** `2 corners × 5 seeds × 3 rules × 2 lists = 60` runs (`40` new frozen-gain evaluations + `20` `p0.30` baseline checks).
- **Logged metrics per run:** `exact_copy_overlap` (`rep`), `rep_T`, `rep_A`, `joined_all` (mean active cells across all test trials), `joined_rep`, `joined_lure`, `joined_foil`, `joined_T`, `joined_A`, `rep_plateau`, `rep_nonplateau`, `rep_plateau_T`, `rep_nonplateau_T`, `keep_ratio_act`, `keep_ratio_act_T`, `phi_repeat`, `phi_lure`, `phi_foil`, `foil_max`, `study_gains`, `recall_gains` (frozen from `p0.30`).
- **Output file:** `results/e109_frozen_gain_N21500.json`.

## 3. Pre-Registered Predictions

1. **P1 (Activity expansion under frozen gains):** Freezing `p = 0.30` gains and switching to `p = 0.80` increases `joined_all` above `430` on `5/5` seeds in both corners (held-out `eval0`), while switching to `u = 0.25` keeps `joined_all` near or slightly below `430` (since `+25.0% < +27.7%` mean weight change).
2. **P2 (Dynamic vs. refit contribution to non-plateau dropout):** Under frozen `p = 0.30` gains, `p = 0.80` still shows a substantial plateau vs. non-plateau gap (`rep_plateau - rep_nonplateau >= +0.35` on `5/5` seeds in both corners, held-out `eval0`), while `rep_nonplateau` is **higher** than under E108's refitted gains (`0.271` at `u = 0.07, R = 0.80`; `0.182` at `u = 0.19, R = 0.67`), cleanly separating the dynamic feedback contribution from the gain-refit contribution.
3. **P3 (Uniform advantage without refit):** At identical frozen `p = 0.30` gains, uniform `+25%` (`+25.0%` mean) exceeds `p = 0.30` (`+27.7%` mean) on held-out `exact_copy_overlap` on `5/5` seeds in both corners (`10/10` paired wins).
