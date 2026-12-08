# E103 protocol: Pre-paper attribution, thorny-only keep, recorded `r_inh` sweep, cross-pool sensitivity, and held-out list checks (`N = 21,500`, 5 seeds, zero copying)

Written 2026-12-08 and committed to git **before** writing or running any E103 code. Directly resolves Points 1, 2, 3, 4, and 8 of the adversarial review of `23732a4`.

## 1. Motivation

The adversarial audit of `23732a4` identified four experimental checks required before drafting Paper 1:

1. **DG vs. input-model attribution (Point 1):** E102 Part A fed `StreamDG` `e71.Background` and `DaleConvergentDG` `e92.ColumnarInputs` (with 10-lamella inhibition, lamellar mossy fibers, and separate DG gain calibration), confounding the input model with the DG wiring.
2. **Thorny-only lure keep & denominator decomposition (Point 2) + held-out list evaluation (Point 8):** In E102 Part C vs. Part A, `31%` (`u = 0.07`) and `75%` (`u = 0.19`) of the `keepA` increase came from total `phi_repeat` falling (`0.973 → 0.911`, `0.937 → 0.877`) because athorny recall cells were mostly not the stored ones (`rep_A = 0.15–0.27`). We need **thorny-only** `phi_rep_T`, `phi_lure_T`, `phi_foil_T`, and `keepA_T`, plus evaluation on an **unseen held-out list (`eval` list 0)** with frozen `background` list 0 gains.
3. **Full recorded `r_inh` sweep in `single_g` (Point 3):** E102 Part B tested only `r_inh = 0.91` (Watson 2025 sIPSC rate) and `1.00` (unmeasured), dropping `0.82` (where E99 found `0.9%` athorny) and omitting `0.52`. Checking `docs/sources/ca3_inhibition_by_type.md` confirms Morse-Mora et al. (2026, Fig. 4g) reports **both** `0.52` (mean: `-1.3 / -2.5 mV`) and `0.82` (median: `-0.9 / -1.1 mV`, `n = 19 pairs, p = 0.0017`), while Zheng et al. (2026, Fig. 6a, Grade C) reports `1.83` perisomatic inhibitory synapses per cell.
4. **Cross-pool inhibitory weight sensitivity (Point 4):** Watson's `w_AT = 0.183, w_TA = 0.105` are Grade C assumptions converted from coincident-sPSC ratios (shared-input evidence, not weights). We test alternative cross-pool parameterizations (fully independent pools `w_AT = w_TA = 0.0`, and Morse-Mora `-2.5 / -1.3 mV` asymmetric deep-output inhibition `A → PV → T = 1.923 × A → PV → A`).

## 2. Experimental design (`N = 21,500`, 100% zero copying, `seeds 0–4`, `w_olm = 0.0, STD = off`, `drive_win150`)

1. **Part 1 — 4-step DG attribution ladder (`5` seeds × `u ∈ {0.07, 0.19}`, `R = 0.80, 0.74`, single-pool CA3, `20` new runs):**
   - **1A (`10` runs):** `StreamDG` (global DG inhibition calibrated on `ColumnarInputs` to `2%` active, global `MossyFibres`) fed **`e92.ColumnarInputs`** directly (isolates pure input-model effect vs. E102 Part A `StreamDG` on `e71.Background`).
   - **1B (`10` runs):** `DaleConvergentDG` (`4 × 10` positive log-normal synapses, `D = 2,048`, zero learning) with **global** DG inhibition + **global** `MossyFibres` fed `e92.ColumnarInputs` (isolates pure `DaleConvergentDG` wiring effect vs. 1A, and isolates 10-lamella effect vs. E102 Part A).
   - Reports full 5-seed `mean ± SD [min, max]` for `dg_rep`, `dg_lure_keep`, `phi_repeat`, `phi_lure`, `phi_foil`, `ca3_keep`, `keepA`, `exact_copy_overlap`, `foil_best_overlap`, and `d'`.
2. **Part 2 — Thorny-only `phi` / `keepA_T` & held-out `eval` list 0 evaluation (`5` seeds, zero-refit from E102 saved gains):**
   - Re-evaluates all 5 seeds using frozen E102 `dg_gain`, `study_gains`, and `recall_gains` (zero refitting) on both `background` list 0 (in-sample) and **held-out `eval` list 0** (`ColumnarInputs(cond, "eval", net_seed, 0, pairs)`):
     - Single-pool `DaleConvergentDG` (`u ∈ {0.07, 0.19}`, `R = 0.80, 0.74`, `10` networks × 2 lists),
     - Two-layer `two_pool_homeo` (`u ∈ {0.07, 0.19} × R ∈ {0.80, 0.67} × 0.74`, all 4 corners × `5` seeds = `20` networks × 2 lists).
   - Computes both all-cell (`phi_repeat`, `phi_lure`, `phi_foil`, `ca3_keep`, `keepA`) and **thorny-only** (`phi_repeat_T`, `phi_lure_T`, `phi_foil_T`, `ca3_keep_T`, `keepA_T`, plus `exact_overlap_T`, `exact_overlap_A`).
3. **Part 3 — Full recorded `r_inh` sweep in `single_g` (`u = 0.07, R = 0.80, 0.74`, `5` seeds, `25` runs):**
   - `r_inh ∈ {0.52, 0.82}` for **both** `watson` and `sammons` (`20` runs) + `r_inh = 1.83` (Zheng 2026 EM perisomatic ratio, Grade C) for `watson` (`5` runs).
   - Combined with E102 Part B (`r_inh = 0.91, 1.00`), maps emergent `ath_study` and `ath_recall` across all recorded `r_inh` values (`0.52, 0.82, 0.91, 1.83`).
4. **Part 4 — Cross-pool inhibition sensitivity in `two_pool_homeo` (`u = 0.07, R = 0.80, 0.74`, `5` seeds, `10` runs):**
   - **(4A) Fully independent pools (`w_AT = 0.0, w_TA = 0.0`)** (`5` runs).
   - **(4B) Morse-Mora (2026) asymmetric deep-output inhibition (`inh_pv_t` receives `g_t * out_T + (2.5/1.3) * g_a * out_A`, `w_TA = 0.105`)** (`5` runs).
   - Reports full all-cell AND thorny-only `phi` and `keepA` metrics across all 5 seeds.

Saved output: `results/e103_adversarial_checks_N21500.json`.

## 3. Pre-registered predictions (committed before any E103 code or run)

1. **P1 (Part 1 — DG attribution):** On `ColumnarInputs`, `StreamDG` (1A) will still lose repeat and lure similarity (`keepA ≤ 0.60` on `5/5` seeds at both `u = 0.07` and `0.19`), so `DaleConvergentDG` global (1B) will account for **more than half (`> 50%`)** of the total `keepA` lift from `StreamDG (e71.Background)` to `DaleConvergentDG (lamellar)` on both `u = 0.07` and `u = 0.19` (`≥ +0.15` paired lift for 1B over 1A on `5/5` seeds at both `u` levels).
2. **P2 (Part 2 — Thorny-only keep & held-out list):**
   - **Thorny-only keep (`keepA_T`):** On thorny cells alone (`u = 0.07, R = 0.80, 0.74`), two-layer CA3 will retain a real positive `keepA_T` gain over single-pool CA3 (`ΔkeepA_T ≥ +0.05` across `5/5` seeds), whereas at `u = 0.19, R = 0.80, 0.74`, because `~75%` of the all-cell `keepA` gain was the `phi_repeat` denominator, thorny-only `ΔkeepA_T` will be small (`< +0.04`).
   - **Held-out `eval` list 0 (zero refit):** Across all 4 corners (`5` seeds), mean `exact_copy_overlap` and `keepA` on held-out `eval` list 0 will stay within `±0.03` of in-sample `background` list 0, and mean joined cell count will stay within `430 ± 35`.
3. **P3 (Part 3 — Recorded `r_inh` values in `single_g`):** Under `WATSON_RATES`:
   - At `r_inh = 0.52` (Morse-Mora mean), athorny cells will dominate (`ath_st ≥ 50%` on `5/5` seeds) because athorny inhibition is too weak;
   - At `r_inh = 0.82` (Morse-Mora median), study athorny share will stay near `0–3%` (matching E99's `0.9%` — honest narrow range `~1%` at `0.82` to `~10%` at `0.91`);
   - At `r_inh = 1.83` (Zheng EM), athorny cells will be silent (`ath_st ≤ 0.5%` on `5/5` seeds).
4. **P4 (Part 4 — Cross-pool sensitivity in `two_pool_homeo`):**
   - Fully independent pools (`w_AT = w_TA = 0.0`) will match Watson's `w_AT = 0.183, w_TA = 0.105` within `±0.03` on `rep`, `keepA`, and `keepA_T` across 5 seeds;
   - Morse-Mora asymmetric `A→T = 1.923 × A→A` (with `g_a ≈ 4.8`) will strongly suppress thorny cells or prevent clean `364 T / 66 A` convergence (matching E97/E98's finding that strong `A→PV_T` cross-talk suppresses thorny cells).
