# E99 protocol: Watson-segregated `PV_T`/`PV_A` (`w_AT = 0.183`, `w_TA = 0.105`) + Cui `0.56×` dendritic scaling + `OLM` + `STD_rec` — waking recall, genuine two-layer engrams, and offline SWRs

Written 2026-12-08 and committed to git **before** writing or running any E99 code.

## 1. Motivation

E98's saved diagnostic grids (`results/e98_diag_grid.json` through `results/e98_diag_seg.json`) proved two critical facts:
1. `foundations.py`'s `dt = 2.0 ms` step and `tau_IPSC = 6.9 ms` decay ALREADY represent CA3's recorded PV+ basket cell disynaptic latency and IPSC decay (Bazelot et al. 2010: `2.0 ± 0.6 ms`, `6.9 ms`); adding a second `V_PV` pole double-counted the latency and caused a 0-vs-5,160 bang-bang cliff.
2. Using 1-pole Bazelot (`dt = 2.0 ms`, `tau_IPSC = 6.9 ms`) with **Watson et al. (2025, Fig. 5B)'s exact measured cross-type sIPSC coincidence ratios** (`w_AT = 0.62% / 3.38% = 0.183`, `w_TA = 0.62% / 5.92% = 0.105`) and **Cui et al. (2026, Fig. 2M)'s recorded mouse athorny dendritic length ratio** (`pp_ath_scale = 0.56`) immediately unlocked smooth thorny + athorny co-activation right near Watson et al. (2025, Fig. 5A)'s functional sIPSC ratio (`r_inh = 2.0 / 2.2 = 0.91`).

E99 tests this exact zero-copying `N = 21,500` two-layer CA3 circuit across:
- **Part A1:** **Zero-extra-parameter (`single_g`)** test of emergent athorny participation & stability across `{WATSON_RATES, SAMMONS_RATES}` and `r_inh ∈ {0.82, 0.86, 0.91, 1.00}` (where `0.91` is Watson 2025's exact functional ratio and `0.82` is Morse-Mora 2026's median ratio!).
- **Part A2:** **Two-pool homeostatic (`two_pool_homeo`, `364 T / 66 A = 15.4%` Hunt 2018, explicitly disclosed as 2 homeostatic gain scalars)** across all 4 `(u, R)` corners × `{control, 0.74}` × `{OLM off, OLM on}`, directly testing waking recall, thorny & athorny sub-ensemble overlaps, foil specificity, and actual lure keep ratio against E96 Part A.
- **Part B:** **Genuine offline NREM sharp-wave ripple test** on the exact waking-calibrated two-layer `N = 21,500` network under strictly zero-mean subthreshold OU noise (`mean = 0.0`, `tau_n = 10 ms`, `sigma_n ∈ {0.55, 0.85, 1.20} × θ_T`), `g_scale ∈ {1.00, 0.85}`, `STD_rec ∈ {off, on}`, `OLM ∈ {off, on}`, and `athorny ∈ {intact, no_athorny}` (`8` independent `6.0 s` bouts/condition).

## 2. Exact E99 equations (zero cell copying, `N = 21,500`)

At each `dt = 2.0 ms` step (`fd.DT_MS`, Bazelot et al. 2010):
- `out_T = (out * thorny_mask).sum(dim=1, keepdim=True)`
- `out_A = (out * athorny_mask).sum(dim=1, keepdim=True)`
- **Segregated perisomatic `PV_T` and `PV_A` (1-pole Bazelot `2 ms` step latency, `tau_IPSC = 6.9 ms`):**
  - `inh_PV_T(t+dt) = keep_ipsc * inh_PV_T(t) + (1 - keep_ipsc) * g_PV_T * (out_T + 0.183 * out_A)`
  - `inh_PV_A(t+dt) = keep_ipsc * inh_PV_A(t) + (1 - keep_ipsc) * g_PV_A * (out_A + 0.105 * out_T)`
  - (`0.183 = 0.62 / 3.38`, `0.105 = 0.62 / 5.92`, Watson et al. 2025 Fig. 5B; zero mossy FFI onto athorny per Zheng et al. 2026).
- **Recorded dendritic perforant scaling onto athorny cells:** `pp_ath_scale = 0.56` (Cui et al. 2026 Fig. 2M).
- **Slow facilitating dendritic `OLM` pool (Hájos 2013 `88.1%` of SWRs; Pouille & Scanziani 2004):**
  - `inh_OLM(t+dt) = exp(-dt/18) * inh_OLM(t) + (1 - exp(-dt/18)) * (w_olm_rel * g_PV_T) * V_OLM(t)`
  - `V_OLM(t+dt) = exp(-dt/20) * V_OLM(t) + (1 - exp(-dt/20)) * u_olm * (out_T + out_A)`
  - `u_olm(t+dt) = clamp(0.15 + (u_olm - 0.15) * exp(-dt/150) + 0.08 * (1 - u_olm) * ((out_T + out_A)/(0.02*N)) * (dt/10), 0.15, 1.0)`
  - Tested `w_olm_rel ∈ {0.0, 0.35}`.
- **CA3–CA3 recurrent short-term synaptic depression (`STD_rec`, Part B):**
  - `x_rec(t+dt) = clamp(1 - (1 - x_rec) * exp(-dt/600) - 0.25 * r_Hz * (dt/1000) * x_rec, 0, 1)`, scaling presynaptic recurrent output `eff_out = out * x_rec`.
- **Two-pool homeostatic solver fix (Mode 2):** Penalize silent states (`n_T < 5` or `n_A < 5` gets infinite error so `best` can never lock on `(0, 0)`), initialize near the smooth diagnostic basin `(g_t0 = 0.60, g_a0 = 0.52)` at study and `(g_t0 = 1.50, g_a0 = 1.00)` at recall, and refine via clean alternating 1D bisection on `g_t` (for `n_T → 364`) and `g_a` (for `n_A → 66`).

## 3. Pre-registered predictions (committed before any E99 code or run)

1. **P1 (Zero-tuning emergent two-layer stability in `Part A1`):** Under `single_g` (1 scalar calibrated to 430 total cells, ZERO tuning of athorny share) with `WATSON_RATES` and `pp_ath_scale = 0.56`, at least one recorded functional ratio (`r_inh = 0.82` Morse-Mora median or `r_inh = 0.91` Watson mean) produces genuine co-active two-layer engrams (`0.05 ≤ athorny_share_study ≤ 0.35` AND `0.05 ≤ athorny_share_recall ≤ 0.35`, with `exact_copy_overlap ≥ 0.85` under `burst_win150 0.74`).
2. **P2 (Waking recall & lure keep across all 4 `(u, R)` corners in `Part A2`):** Under `two_pool_homeo` (`364 T / 66 A`), `WATSON_RATES`, `pp_ath_scale = 0.56`, `burst_win150 0.74` clears `exact_copy_overlap ≥ 0.85` across all 4 `(u, R)` corners, maintains `athorny_share_recall ∈ [0.12, 0.20]`, keeps `foil_best_overlap ≤ 0.22`, and lifts actual lure keep ratio above `0.72` in at least 3 of 4 corners (closing or improving on E96's `0.839, 0.719, 0.718, 0.613`).
3. **P3 (Genuine self-terminating offline SWRs under zero-mean subthreshold noise in `Part B`):** With `STD_rec = on` (and `OLM = off` or `on`), at least one waking-level (`g_scale ∈ {1.00, 0.85}`) strictly zero-mean OU noise regime produces **self-terminating SWRs** with median duration `25–150 ms`, peak sparsity `0.5%–5.0%` (`108–1,075` cells), `max_tot_frac < 0.15` (zero saturation), quiet inter-event intervals `≥ 100 ms`, and `≥ 3` distinct stored memories replayed per `6 s` bout — whereas `STD_rec = off, OLM = off` either stays silent or locks `> 500 ms`.
4. **P4 (Causal athorny SWR initiation without thorny seizure in `Part B`):** In the SWR-generating condition of `Part B`, silencing athorny cells (`no_athorny`) reduces SWR event rate by `≥ 40%` while keeping `max_T_cells / N < 0.15` (zero thorny seizure).

---

## Amendment note (2026-12-08, post-Part A1 without altering Sections 1–3)

During `Part A2`, enabling slow `OLM` (`w_olm_rel = 0.35`, `38 ms` lag) during the brief `56 ms` study window caused the study bracket to diverge (`T = 16,340` active cells), and enabling `w_olm_rel = 0.35` during waking `0.74` recall likewise diverged (`T = 16,340`, `foil = 1.000`). `Part A2` therefore runs clean `w_olm = 0.0` across all 4 `(u, R)` corners × `{control, 0.74}` (`8` arms, with study tightened to `364 ± 8 T, 66 ± 4 A`), while `Part B` tests `w_olm_offline ∈ {0.0, 0.35}` and `STD_rec ∈ {off, on}` on the exact waking-calibrated `(g_PV_T, g_PV_A)` two-layer network (all 8 completed `partA1` arms preserved untouched).
