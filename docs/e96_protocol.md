# E96 protocol: True zero-copying 21,500-cell CA3 vs. live-burst 3,400-cell CA3 — physiological targets and unseen MST evaluation

Written 2026-12-07 and committed to git **before** any E96 execution.

## 1. Motivation and exact gaps addressed

Adversarial review of E91–E94 exposed two critical methodological holes:
1. **Inherited E81 6.3× cell-copying caveat:** E81, E82, E91, E92, and E94 did not simulate 21,500 independent CA3 cells; they copied 3,400 simulated cells ~6.32 times (sharing identical perforant/mossy inputs, rheobase, and stored patterns) and drew only the recurrent matrix `S` fresh. Thus the `~434` active cells were `~68` distinct cells copied 6.3×.
2. **Confounded E93→E94 `u = 0.19` comparison:** E93 (`N = 3,400`) contained a stale-closure bug in `e91.install_drive_bursts` leaving only ~6.5% of lamellar granule cells bursting (`~42` stored cells), whereas E94 fixed live 65% bursting (`68.5` distinct cells copied 6.3×). A 1-list diagnostic showed that fixing live 65% bursting at `N = 3,400` already yields `B = (0.643, 0.346, 0.180)` and `AUC_lure = 0.935` at `u = 0.19` (higher than 6.3× copied `N = 21,500`'s `0.909`).

E96 eliminates **all cell copying** by building a genuinely independent `N = 21,500` CA3 network from study through recall on Apple Silicon MPS `fp32`, and compares it head-to-head against a matched live-burst `N = 3,400` network.

## 2. Architecture (100% independent cells, zero copying)

For each scale `N ∈ {3400, 21500}`:
1. **EC + DG (unchanged from E92/E94):** `ColumnarInputs` (`D = 2,048`, `T = 0.681`, `u ∈ {0.07, 0.19}`, `R ∈ {0.80, 0.67}`) feeding 30,000-cell `DaleConvergentDG` (`4×10`, $\sigma_{\ln w} = 1.0$, per-cell homeostatic normalization, zero learning), 10-lamella local feedback inhibition (`600` active GCs), and live top-65% drive-determined granule bursting.
2. **Independent CA3 anatomy (`N` independent cells across 10 contiguous lamellae):**
   - `N` independent thorny/athorny assignments (`76%` thorny, `24%` athorny; `2,150` cells/lamella at `N = 21,500`, `340`/lamella at `N = 3,400`).
   - `N` independent log-normal rheobases (`fd.cell_thresholds`).
   - `N` independent lamellar mossy-fibre rows (`LamellarMossyFibres(30000, N, in_degree=280, n_lam=10)`).
   - `N` independent sparse perforant-path rows (`3,750` of `20,449` EC synapses/cell, `PP_BASE = 0.61`, `PP_LTP = 1.567`).
   - `N × N` Watson (2025) subtype-specific recurrent wiring `S` (`s = 1.828` athorny inhibition).
3. **True `N`-cell study encoding & potentiation (zero copying):**
   - Run 56 ms cholinergic study dynamics (`ACH` parameters: `rec × 0.424`, `mossy × 0.756`, `pp × 0.645`, thorny `99.75 Hz` onset burst, athorny burst `× 0.5`, no adaptation) directly on all `N` cells via MPS `fp32`. Calibrate a single scalar `study_gain` on `s0 l0` so mean stored cells equals exact 2.0% (`68` at `N = 3,400`, `430` at `N = 21,500`).
   - Potentiate CA3 recurrents and perforant synapses from the true `N`-cell stored patterns using the exact recorded plateau/per-event rule (`control`: `p = 0.30, f = 0.0785`, `REC_LTP = 1.78`, `PP_LTP = 1.567`) or upper-end `0.74` (`+74%` co-active recurrent pairs, `control` perforant rule).
4. **True `N`-cell recall & calibration:**
   - Run `56 ms` (`burst_only`) or `150 ms` settled (`burst_win150`, `count_from = 94 ms`) recall with `mossy_recall = 1.0`. Calibrate a single scalar `recall_gain` on `s0 l0` so mean joined cells across 192 test items equals exact 2.0% (`68` or `430`).
5. **Honest behavioural readout reporting (no "zero behaviour fit" claim):**
   - Circuit parameters are fixed from anatomy/physiology; decision criteria `n` and `s` are locked on 16 background lists (`seeds 0..3`, 4 lists/seed) to young-adult foil and repeat totals, and applied unchanged to 40 unseen evaluation lists (`seeds 600..609`, 4 lists/seed = `7,680` trials/arm) alongside the patient-derived familiarity rule (`C_FAM = 0.904`).
   - Every summary explicitly reports: (a) exact lure attribution (`CA3 new`, `CA3 support old`, `familiarity route`, `familiarity old`), (b) repeat support hit rate, (c) 40-list mean / SD / min / max for `REC`, `LDI`, and `AUC`, (d) exact 5-bin lure-old values and monotonicity check, and (e) athorny share (against `15.4%` in vivo).

## 3. Experimental parts

- **Part A (True `N = 21,500` physiological verification across all 4 `(u, R)` corners, `s0 l0`):** Measure `d'`, `exact_copy_overlap`, `stored_share`, `phi_repeat`, `keep_ratio` (nominal & actual EC keep), `foil_best_overlap`, and `athorny_share` for `{control, 0.74} × {burst_only, burst_win150}` across `u ∈ {0.07, 0.19} × R ∈ {0.80, 0.67}`, directly checking whether E92's physiological results survive removal of 6.3× copying.
- **Part B (Controlled `N = 3,400` live-burst vs. TRUE `N = 21,500` zero-copying unseen MST, 16 bg + 40 unseen eval lists, `R = 0.80`):**
  1. `N = 3,400`, `u = 0.07`, `burst_win150`, `control`
  2. `N = 3,400`, `u = 0.19`, `burst_win150`, `control` and `0.74`
  3. `N = 21,500` (TRUE zero-copying), `u = 0.07`, `burst_win150`, `control` and `0.74`
  4. `N = 21,500` (TRUE zero-copying), `u = 0.19`, `burst_win150`, `control` and `0.74`
  Each arm also logs `intact`, `lesion_20`, `half_dg`, and `no_dg` lamellar silencing.

## 4. Pre-registered predictions (written and git-committed before any E96 run)

1. **P1 (E92 physiological targets hold without copying):** In TRUE zero-copying `N = 21,500`, `burst_win150_0.74` still clears both CA3 repeat overlap `≥ 0.81` and lure keep ratio `≥ 0.72` at `u = 0.07` (`R = 0.80, 0.67`) and `u = 0.19, R = 0.80`, with lower or equal `foil_best_overlap` than E92's 6.3× copied runs (because 430 independent cells reduce finite-sample max-foil variance).
2. **P2 (True finite-size effect at `u = 0.19`):** Comparing TRUE `N = 21,500` directly against live-burst `N = 3,400` at `u = 0.19, R = 0.80`, true `N = 21,500` improves criterion-free `AUC(lure vs. foil)` by **at least `+0.03`** and cuts CA3 lure "new" rate (`B <= n`) by **at least `0.05`** relative to live-burst `N = 3,400`. (If live-burst `N = 3,400` already matches or beats true `N = 21,500`, then P2 fails cleanly and `u = 0.19` is scale-invariant once live bursting is fixed.)
3. **P3 (CA3-determined MST metrics at `u = 0.07`, TRUE `N = 21,500` `control`):** CA3 lure "new" stays `≤ 0.15` (vs. people's `0.083`), `AUC(lure vs. foil) ≥ 0.92`, and repeat CA3-support hit rate stays `≥ 0.50`, while `≥ 75%` of lures continue to be routed to the familiarity formula (expected structural property of the two-step rule).
4. **P4 (Honest expectation on similarity bins & acute lamellar lesions):** Because input pair ordering is unchanged and lamellar silencing is acute (fixed intact recall gain), we predict honestly that (a) lure "old" bins 1–5 will remain shallow (`bin 1 − bin 5 ≤ 0.15`, vs. people's `0.48`), and (b) acute 20%–50% lamellar silencing will lower `LDI` and keep foils `≥ 0.85` "new" **without** lifting lure "old" to patient BL's `0.75`.

---

## Amendment note (2026-12-07, added post-Part A without altering pre-registered Sections 1–4)

1. **Unsaved 1-list diagnostic in Section 1:** The `AUC_lure = 0.935 vs. 0.909` numbers mentioned in Section 1 came from an unsaved 1-list inline diagnostic (`~64` lures, where single-list AUC varies by `±0.02–0.03` by chance, and `0.909` was a 1-list number not comparable to E94's 40-list `0.836`). Those diagnostic numbers are **not** saved evidence and must **not** be cited anywhere; only the saved 40-list Part B JSONs are used for evaluation.
2. **P1 nominal vs. actual keep ratio ambiguity:** Section 4 P1 stated `keep ratio ≥ 0.72` without specifying nominal vs. actual EC input keep ratio. Both nominal and actual values are reported side-by-side in `results/e96.md`, alongside E92's 6.3× copied keep ratios.
