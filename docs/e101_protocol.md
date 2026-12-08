# E101 protocol: Unified awake + asleep circuit test (`w_olm = 0.35, STD_mod = on`) and 5-seed robustness sweep (`g_scale ∈ {0.55, 0.60, 0.65}`) on zero-copying `N = 21,500` CA3

Written 2026-12-08 and committed to git **before** writing or running any E101 code.

## 1. Motivation (two gates before Stage 3 or any manuscript edits)

E100 (`results/e100.md`) found a narrow passing window (`2 / 36` `0.74` conditions) for self-terminating `~112 ms` spontaneous replay events and multi-memory switching across events at `g_scale = 0.60` (a free 40% cut in PV inhibition gain), phenomenological `STD_mod` (`U0 = 0.25, tau = 600 ms`), and `w_olm = 0.35`. Two critical gaps block claiming a working unified circuit or moving on to Stage 3:

1. **No unified awake + asleep setting verified yet:** In E99, `w_olm = 0.35` diverged (`T = 16,340`) during waking `0.74` recall when `STD_mod` was off, so E100 loaded `seed = 0` weights and gains calibrated awake with `(w_olm = 0.0, STD = off)` and turned `(w_olm = 0.35, STD_mod = on)` on only offline. We must test all four waking `(u, R)` corners with the exact offline settings `(w_olm = 0.35, STD_mod = on)` on the same network. If waking recall breaks, the model has no single setting that works awake and asleep, and that must be reported as the headline.
2. **Single network seed (`seed = 0`) and narrow margin (`mems = 3.00` vs. `≥ 3.0`):** E100 ran on one network seed (`seed = 0`, where memory 54 recurred frequently) and tested coarse `g_scale` spacing (`0.50, 0.60, 0.70, 0.78`). We must rerun across 5 independent zero-copying `N = 21,500` networks (`seeds 0–4`) with independent noise seeds at `g_scale ∈ {0.55, 0.60, 0.65}` and report full bout-level and seed-level distributions.

## 2. Experimental design (`N = 21,500`, 100% zero copying, Watson-segregated `PV_T`/`PV_A` + Cui `0.56×` PP)

### Part A: Four-corner unified awake test (`seed = 0`, `u ∈ {0.07, 0.19} × R ∈ {0.80, 0.67} × {control, 0.74}`, `burst_win150`)

1. **A1 (Zero-refit transfer):** Take the exact E99 `w_olm = 0.0, STD = off` study engrams, weights, and `recall_gains` (`g_pv_t, g_pv_a`), and run all 8 waking recall arms with `(w_olm = 0.35, STD_mod = on)` active during recall without refitting gains.
2. **A2 (Unified calibration with `w_olm = 0.35, STD_mod = on` active at both study and recall):**
   - First run a diagnostic scan of `g_pv_t` (with `g_pv_a` matched) on `u0.07_R0.8_0.74` under `(w_olm = 0.35, STD_mod = on)` to verify whether joined thorny count `nt(g_t)` is smooth/monotone or exhibits a non-monotone/divergent cliff (avoiding naive bisection failure).
   - Calibrate `(g_pv_t, g_pv_a)` for `two_pool_homeo` (`364 T / 66 A`) using monotone-safe grid-initialized alternating search WITH `(w_olm = 0.35, STD_mod = on)` active during **both** `56 ms` study and `150 ms` waking recall (`count_from = 94 ms`), across all 8 `(u, R, arm)` corners (`u0.07/0.19 × R0.80/0.67 × {control, 0.74}`).
   - Record full waking metrics (`joined_T`, `joined_A`, `athorny_share`, `exact_overlap`, `exact_overlap_T`, `exact_overlap_A`, `lure_keep_act`, `lure_keep_nom`, `foil_best`, `d_prime`, `study_gains`, `recall_gains`, and whether any arm diverged `T > 1,000` or collapsed `T < 50`).

### Part B: 5-seed × 3-`g_scale` offline spontaneous replay robustness (`u0.07, R = 0.80, 0.74`)

Build 5 completely independent zero-copying `N = 21,500` networks (`net_seed ∈ {0, 1, 2, 3, 4}` — independent DG, lamellar mossy fibers, perforant wiring, subtype/rheobase draws, Watson `S`, study engrams, LTP/plateau draws, and calibrated gains). For each run, simulate `8` independent `6.0 s` bouts (`5.8 s` post-burn-in, `dt = 2 ms`) under strictly zero-mean OU noise (`sigma_n = 0.85 × θ_T`, independent noise seed `1000 + 100 * net_seed + cond_idx`).

1. **B1 (Direct E100 baseline robustness across 5 seeds, waking gains calibrated with E99 `w_olm = 0.0, STD = off`):**
   - `g_scale ∈ {0.55, 0.60, 0.65}` with `(w_olm = 0.35, STD_mod = on, intact)` (`15` runs = `120` bouts).
   - `g_scale = 0.60` `STD_off` control (`w_olm = 0.35, intact`) on all 5 seeds (`5` runs = `40` bouts).
   - `g_scale = 0.60` `no_athorny` (`w_olm = 0.35, STD_mod = on`) on all 5 seeds (`5` runs = `40` bouts).
2. **B2 (Unified-gain offline robustness across 5 seeds, run if A2 converges cleanly on `u0.07_R0.8_0.74`):**
   - Using the **exact unified `(w_olm = 0.35, STD_mod = on)` waking study/recall network and gains** on all 5 seeds (`net_seed = 0..4`), run `g_scale ∈ {0.55, 0.60, 0.65}` with `(w_olm = 0.35, STD_mod = on, intact)` (`15` runs = `120` bouts) plus `g_scale = 0.60` `STD_off` (`5` runs = `40` bouts).
3. **Saved per-bout and per-seed data (`results/e101_unified_robustness_N21500.json`):**
   - Every run saves full per-bout arrays (`8` bouts/seed × `5` seeds = `40` bouts per `g_scale`): `events`, `dur_med_ms`, `iri_med_ms`, `peak_tot_med`, `peak_o1_med`, `peak_o2_med`, `distinct_mems`, `transitions`, `max_tot_frac`, `locked`, plus `top_mem_share` (fraction of `O1 ≥ 0.35` events belonging to the single most-replayed memory on that seed) so we report full bout-level and seed-level spreads (`mean ± SD`, `median [IQR]`, `min–max`).

## 3. Pre-registered predictions (committed before any E101 code or run)

1. **P1 (Unified awake circuit under `w_olm = 0.35, STD_mod = on`):**
   - **A1 (zero-refit):** Turning `(w_olm = 0.35, STD_mod = on)` on without refitting `w_olm = 0.0` gains will under-recruit (`joined < 350`) or degrade recall.
   - **A2 (unified calibration):** PASSES if and only if all 4 `(u, R)` corners under `0.74` converge without saturation (`joined_T ∈ [250, 500]`, `athorny ∈ [10%, 22%]`) AND meet `exact_overlap ≥ 0.81` on all 4 corners, `actual lure keep ≥ 0.72` on ≥ 3/4 corners, and `foil_best ≤ 0.22` on all 4 corners. Failure on any corner means no single `(w_olm, STD_mod)` setting works both awake and asleep.
2. **P2 (5-seed robustness at `g_scale = 0.60`, B1):** At `gs = 0.60, w_olm = 0.35, STD_mod = on, intact`, at least **4 / 5 independent network seeds** independently meet all five E100 P1 criteria (`dur_med ∈ [25, 150] ms`, `pk ∈ [108, 1075]`, `maxF < 0.15`, `iri_med ≥ 100 ms`, `mems ≥ 3.0`, `O1 ≥ 0.35`, `tr ≥ 2.0`); all 5/5 seeds fail to self-terminate under `STD_off` (`dur_med > 500 ms` or `locked ≥ 4/8`); and all 5/5 seeds remain non-seizing (`maxF < 0.15`) under `no_athorny`.
3. **P3 (Sensitivity width at `g_scale = 0.55` and `0.65`, B1):** Quantifies the width of the working `g_scale` window across 5 seeds. We predict `gs = 0.65` drops below `mems = 3.0` on ≥ 3/5 seeds (sparse/silent regime) and `gs = 0.55` degrades cleanliness or termination (`dur_med > 150 ms` or `O1 < 0.35` or `locked ≥ 2/8` on ≥ 3/5 seeds).
4. **P4 (Unified-gain offline replay, B2 — scored only if A2 passes):** If A2 passes, at least one `g_scale ∈ {0.55, 0.60, 0.65}` on the unified `(w_olm = 0.35, STD_mod = on)` waking gains passes all five E100 P1 criteria on ≥ 4/5 independent network seeds (still with the disclosed free `g_scale` cut offline).

## 4. Terminology rules

All reports use **spontaneous replay events** (not `150–250 Hz` ripples) and **multi-memory switching across events** (not ordered within-event sequential replay). `g_scale` is reported explicitly as a free PV inhibition gain scaling parameter, and `STD_mod` as a phenomenological fatigue parameter.
