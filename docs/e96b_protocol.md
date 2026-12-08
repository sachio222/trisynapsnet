# E96b protocol: True zero-copying 21,500-cell verification of E85/E88/E91 (`StreamDG` unchanged)

Written 2026-12-08 and committed to git **before** writing or running any E96b code.

## 1. Motivation

E85, E86, E88, and E91 all used E81's 6.3× cell-copying shortcut (`3,400` simulated CA3 cells copied to `21,500`). E96 Part A showed that removing 6.3× copying lowered CA3 lure keep ratios by `0.03–0.15` under `DaleConvergentDG` and broke E92's `56 ms` `burst_only 0.74` result (`0.812 → 0.569`). To eliminate every copied-cell baseline from our `StreamDG → DaleConvergentDG` causal chain, E96b reruns the exact `StreamDG` dynamics progression (random 65% bursting `56 ms`, drive-determined 65% bursting `56 ms`, and drive-determined 65% bursting `150 ms` settled window) on **100% independent, zero-copying `N = 21,500` CA3 cells** (identical `N`-cell builder to E96, using `StreamDG` + global `MossyFibres(30000, 21500, 280)` and `ListInputs` / `e71.Background` for `R = 1.0` and `R = 0.80`).

## 2. Experimental design

Single list `s0 l0` (matching E85/E88/E91/E96 Part A), `N = 21,500` genuinely independent CA3 cells (`WATSON_RATES`, `mossy_recall = 1.0`, `ATHORNY_INHIBITION = 1.828`, calibrated `study_gain` to `2.0%` = `430` stored cells, calibrated `recall_gain` per arm to `430` joined cells):

- **4 input corners:** `u ∈ {0.07, 0.19}` × `R ∈ {1.0 (exact copy), 0.80 (variable repeat via E71)}`
- **3 dynamics variants:**
  1. `rand_56ms` (random independent 65% granule bursting, `56 ms` window — E85/E88 baseline)
  2. `drive_56ms` (drive-determined top-65% granule bursting, `56 ms` window — E91 `burst_only`)
  3. `drive_win150` (drive-determined top-65% granule bursting, `150 ms` settled window `count_from = 94 ms` — E91 `burst_win150`)
- **2 recurrent weight arms:** `control` (`p = 0.30, f = 0.0785`, `REC_LTP = 1.78`) and `0.74` (`74%` co-active pairs potentiated).
- Total: `4 × 3 × 2 = 24` arms, all saved to `results/e96b_true_streamdg_N21500.json`.

Every arm logs `stored_mean`, `joined_all`, `athorny_share`, `exact_copy_overlap`, `stored_share`, `foil_best_overlap`, `phi_repeat`, `phi_lure`, `phi_foil`, `ca3_keep`, `keep_ratio_nom`, `keep_ratio_act`, `ec_keep_act`, `d_measured`, `study_gain`, and `recall_gain`.

## 3. Pre-registered predictions (committed before code or runs)

1. **P1 (Drive bursting + 150 ms window gain survives zero copying at `R = 1.0`):** On exact-copy repeats (`R = 1.0`) with `StreamDG`, switching from `rand_56ms` to `drive_win150` raises `0.74` repeat overlap to `≥ 0.90` at both `u = 0.07` and `u = 0.19` and raises `control` repeat overlap by at least `+0.10`.
2. **P2 (Lure keep ratio under `StreamDG` stays low at `R = 0.80`):** Even with `drive_win150 0.74`, `StreamDG` at `R = 0.80` produces actual lure keep ratio `≤ 0.60` (far below E96 Part A's `DaleConvergentDG` `0.839` at `u = 0.07` and `0.718` at `u = 0.19`), confirming without copying that `StreamDG` is the bottleneck for lure keep under variable repeats.
3. **P3 (Expected copying-removal effects):** Compared against E91's 6.3× copied runs, `drive_56ms` repeat overlap and lure keep ratio will drop (mirroring E96 Part A), `foil_best_overlap` will drop, and `athorny_share` will remain `0.0000` everywhere.
