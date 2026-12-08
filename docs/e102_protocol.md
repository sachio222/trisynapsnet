# E102 protocol: 5-seed full verification of the waking zero-copying `N = 21,500` DG + two-layer CA3 circuit

Written 2026-12-08 and committed to git **before** writing or running any E102 code.

## 1. Motivation

E96b (`results/e96b.md`), E96 (`results/e96.md`), and E99 (`results/e99.md`) established the waking zero-copying `N = 21,500` circuit findings (`StreamDG → DaleConvergentDG` variable-repeat rescue, zero-tuning emergent athorny share and Watson vs. Sammons separation in `single_g`, and four-corner lure-keep gains in `two_pool_homeo`) on a single network (`seed = 0`). E101 Part B1 confirmed tight 5-seed replication on one corner (`u0.07, R = 0.80, 0.74`: `rep = 0.939 ± 0.024`, `keepA = 1.004 ± 0.046`, `d' = 9.79 ± 0.21`), while showing that the E100 offline sleep settings (`w_olm = 0.35, STD_mod = on`) break waking recall.

Before drafting the waking-circuit manuscript (Paper 1, scoped strictly to waking DG + two-layer CA3 neural mechanisms), E102 replicates every core waking result across **5 completely independent zero-copying `N = 21,500` networks (`net_seed ∈ {0, 1, 2, 3, 4}`)** — each with independent stimulus lists, DG wiring, lamellar mossy fibers, perforant synapses, subtype/rheobase draws, recurrent connectivity matrices, and LTP/plateau draws — so every reported metric carries an honest 5-seed `mean ± SD` and `min–max` range.

## 2. Experimental design (`N = 21,500`, 100% zero copying, `w_olm = 0.0, STD = off`, `drive_win150`)

All three parts run on the same 5 independent seeds `net_seed ∈ {0, 1, 2, 3, 4}`:

1. **Part A — 5-seed `StreamDG` vs. `DaleConvergentDG` comparison (`20` runs):**
   - `u ∈ {0.07, 0.19}`, `R = 0.80`, `0.74` weights, single-pool CA3 (matching E96b/E96, `s_inh = 1.83`, `WATSON_RATES`, `mossy × 1`, `drive_win150`).
   - Compares unchanged random-sparse `StreamDG` (global `MossyFibres`) against zero-learning `DaleConvergentDG` (`dg_4x10_s1.0_D2048`, 10-lamella inhibition, lamellar `MossyFibres`).
   - Records both DG-level transfer (`DG_rep`, `DG_lure_keep`, `DG_foil_best`) and CA3 recall (`exact_copy_overlap`, `keep_ratio_act`, `keep_ratio_nom`, `foil_best_overlap`, `athorny_share`).
2. **Part B — 5-seed zero-tuning emergent athorny share & Watson vs. Sammons adjudication (`single_g`, `20` runs):**
   - `u = 0.07, R = 0.80, 0.74`, 1-pole Bazelot (`2 ms / 6.9 ms`) Watson-segregated `PV_T`/`PV_A` (`w_AT = 0.183, w_TA = 0.105`) + Cui `0.56×` athorny dendritic PP scaling, `single_g` (1 scalar `g_t`, `g_a = r_inh * g_t`, zero subtype-share tuning).
   - Tests `rates ∈ {watson, sammons} × r_inh ∈ {0.91, 1.00}` across all 5 seeds.
   - Records `athorny_share_study`, `athorny_share` (recall), `stored_T/A`, `joined_T/A`, `exact_copy_overlap` (`T / A`), `keep_ratio_act`, `foil_best_overlap`, `d_measured`.
3. **Part C — 5-seed four-corner two-layer CA3 (`two_pool_homeo`, `40` runs):**
   - Same 1-pole Watson-segregated `PV_T`/`PV_A` + Cui `0.56×` PP circuit, `two_pool_homeo` (`364 T / 66 A`, two disclosed gain scalars `g_pv_t, g_pv_a`).
   - Full factorial: `u ∈ {0.07, 0.19} × R ∈ {0.80, 0.67} × arm ∈ {0.74, control}` across all 5 seeds (`net_seed = 0..4`).
   - Records full waking metrics + `d_measured` + `study_gains` + `recall_gains` + comparison against E96 single-pool reference.

Saved output: `results/e102_paper1_5seed_N21500.json`.

## 3. Pre-registered predictions (committed before any E102 code or run)

1. **P1 (Part A — 5-seed `StreamDG → DaleConvergentDG`):** On `5 / 5` seeds at both `u = 0.07` and `u = 0.19` (`R = 0.80, 0.74`), `DaleConvergentDG` lifts CA3 actual lure keep by `≥ +0.15` over `StreamDG` and yields `exact_copy_overlap ≥ 0.90` on `5 / 5` seeds (while `StreamDG` stays `≤ 0.60` actual lure keep on `5 / 5` seeds).
2. **P2 (Part B — 5-seed Watson vs. Sammons, `single_g`):** On `5 / 5` seeds at both `r_inh = 0.91` and `r_inh = 1.00`:
   - `watson` yields emergent study athorny share in `7%–22%` (`5`-seed mean in `10%–19%`), `d' ≥ 8.5`, `keep_ratio_act ≥ 0.80`, and `foil_best_overlap ≤ 0.18`;
   - `sammons` flips to athorny dominance (`ath_st ≥ 50%`), cuts `d'` by `≥ 2.0`, cuts `keep_ratio_act` by `≥ 0.25`, and increases `foil_best_overlap` by `≥ +0.12` compared to `watson` on `5 / 5` seeds.
   - *(Disclosed limitation carried from E99: `single_g` recall athorny share overshoots to ~`35–55%` under `watson`.)*
3. **P3 (Part C — 5-seed four-corner `two_pool_homeo`):**
   - Under `0.74`: 5-seed `mean exact_copy_overlap ≥ 0.81` on all 4 corners (`5 / 5` seeds `≥ 0.81` on `u0.07_R0.8`, `u0.07_R0.67`, `u0.19_R0.8`; `≥ 4 / 5` on `u0.19_R0.67`); 5-seed `mean keep_ratio_act ≥ 0.72` on ≥ 3 of 4 corners (`u0.07_R0.8`, `u0.07_R0.67`, `u0.19_R0.8`); `mean keep_ratio_act` exceeds E96's single-pool baseline (`0.839, 0.719, 0.718, 0.613`) on all 4 corners; `athorny_share ∈ [14%, 17%]` and `foil_best_overlap ≤ 0.23` on all 4 corners.
   - Under `control`: 5-seed `mean keep_ratio_act ≥ 0.70` across all 4 corners, with `exact_copy_overlap` remaining below `0.81` (`0.50–0.70`, consistent with `d' < 5.4`).
