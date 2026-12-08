# E104 protocol: Three pre-paper mechanism controls (`single_pool_364`, ungrouped positive 40-synapse DG, and `StreamDG` at 600 GCs) across 5 seeds (`N = 21,500`, zero copying)

Written 2026-12-08 and committed to git **before** writing or running any E104 code. Directly tests the three experimental controls requested in the adversarial review of E103 Parts 1–2.

## 1. Motivation

E103 Parts 1–2 established two real 5-seed effects on zero-copying `N = 21,500` networks (sized to the human count of ~430 same-memory recurrent inputs per cell at 2% coding, not human CA3 cell count):
- On identical `e92.ColumnarInputs`, `DaleConvergentDG` (global) raised CA3 `keepA` over `StreamDG` from `0.446 → 0.823` (`u = 0.07`) and `0.507 → 0.719` (`u = 0.19`), while 10-lamella inhibition added nothing (`0.820 / 0.712`).
- Two-layer CA3 raised thorny-only `keepA_T` over single-pool CA3 (`430` cells) from `0.820 → 0.988` (`u = 0.07`) and `0.712 → 0.770` (`u = 0.19`), holding on held-out `eval` list 0 (`0.814 → 0.968`, `0.704 → 0.759`).

Three controls are required before attributing either effect to a specific mechanism:
1. **Thorny sparsity control (`364` vs. `430` cells):** Two-layer CA3 recalls `~364` thorny cells vs. `~433` in single-pool CA3 (`16%` fewer), raising `d'`. Running single-pool CA3 calibrated to `364` cells tests whether the thorny-only `keepA_T` gain is simply fewer thorny cells rather than two-layer inhibition.
2. **Ungrouped positive-weight DG control (`40` random synapses):** `DaleConvergentDG` bundles strictly positive log-normal weights (`40` synapses/GC) with sampling `4` of `ColumnarInputs`'s `2,048` co-tuned assemblies. Wiring `40` positive log-normal synapses to ungrouped random EC units separates positive sparse weights from co-tuned assembly convergence.
3. **`StreamDG` at strict `600` active GCs:** In E103 Part 1A, linear bisection from `hi = 2.0` terminated at `dg_gain = 5.6e-5` (`470` active GCs vs. `600` target). Rerun `StreamDG` on `ColumnarInputs` with log-space bisection calibrated strictly to `600 ± 3` active GCs.

## 2. Experimental design (`N = 21,500`, 100% zero copying, `seeds 0–4`, `R = 0.80, 0.74`, `drive_win150`)

All three controls run across `5` independent networks (`net_seed ∈ {0, 1, 2, 3, 4}`) × `u ∈ {0.07, 0.19}` (`30` calibrated runs total):

1. **Part 1 — Single-pool CA3 calibrated to `364` cells (`10` runs + `10` held-out `eval` list 0 zero-refit evaluations):**
   - Identical to E102 Part A `DaleConvergentDG` single-pool (`s_inh = 1.83`, `WATSON_RATES`, `athorny = 0`), except both study (`target_k = 364`) and recall (`target_k = 364`) are calibrated to `364` active cells (`1.69%` of `21,500`, matching E102 Part C's `TGT_TH = 364`).
   - Evaluates both `background` list 0 and held-out `eval` list 0 (frozen gains, zero refit) with full `phi_repeat`, `phi_lure`, `phi_foil`, `ca3_keep`, `keepA`, `rep`, `foil`, and `d'`.
2. **Part 2 — Ungrouped positive 40-synapse DG (`DaleRandom40_col`, `10` runs):**
   - Fed `e92.ColumnarInputs` (`D = 2,048`), `30,000` granule cells, each receiving `40` positive log-normal (`log_sd = 1.0`, per-cell homeostatic norm, zero learning) synapses drawn uniformly at random from all `20,449` EC units (no assembly grouping).
   - Global DG inhibition calibrated via log-space bisection strictly to `600 ± 3` active GCs, global `MossyFibres`, single-pool `430`-cell CA3.
3. **Part 3 — `StreamDG` on `ColumnarInputs` strictly at `600` active GCs (`StreamDG_col_600`, `10` runs):**
   - Identical to E103 Part 1A (`StreamDG`, `e92.ColumnarInputs`, global DG inhibition, global `MossyFibres`, single-pool `430`-cell CA3), with log-space bisection enforcing `dg_active_study ∈ [595, 605]`.

Saved output: `results/e104_controls_N21500.json`.

## 3. Pre-registered predictions (committed before any E104 code or run)

1. **P1 (Part 1 — Sparsity control `364` vs. two-layer thorny `keepA_T`):** Binary mechanistic discriminator:
   - **Sparsity-explains-it outcome:** `single_pool_364` raises `keepA` over `single_pool_430` (`0.820 / 0.712`) to within `0.04` of two-layer `keepA_T` (`0.988 / 0.770`, i.e., `single_pool_364 ≥ 0.948` at `u = 0.07` and `≥ 0.730` at `u = 0.19`) — in which case the thorny-only gain is explained by fewer thorny cells (`364` vs. `430`), not two-layer inhibition.
   - **Beyond-sparsity outcome:** Two-layer `keepA_T` still exceeds `single_pool_364` by `> 0.04` on `5/5` seeds. We predict honestly that **sparsity (`364` cells) will explain most or all of the thorny-only gain** (`single_pool_364` within `0.04` of two-layer `keepA_T` on both `u = 0.07` and `u = 0.19`).
2. **P2 (Part 2 — Ungrouped positive `40`-synapse DG vs. `4 × 10` co-tuned `DaleConvergentDG`):** Without co-tuned assembly grouping (`40` random positive EC synapses), `DaleRandom40_col` will fall well below grouped `DaleConvergentDG` (`0.823 / 0.719`), dropping `keepA` by `≥ 0.15` on `5/5` seeds at `u = 0.07` and `≥ 0.10` on `5/5` seeds at `u = 0.19` — testing explicitly whether co-tuned assembly convergence (rather than positive weights alone) is required for the DG keep gain.
3. **P3 (Part 3 — `StreamDG` at strict `600` GCs):** Recalibrating `StreamDG` on `ColumnarInputs` from `470` to `600 ± 3` active GCs will lift `StreamDG`'s repeat recall above E103 Part 1A's `0.47`, while keeping `keepA ≤ 0.60` on `5/5` seeds at both `u = 0.07` and `u = 0.19` (confirming that `StreamDG`'s low `keepA` is robust to the `600`-GC calibration fix).
