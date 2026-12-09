# E105 protocol: Saved 5-seed `ablate_athorny` inhibitory-insulation verification (`0.74`) and full `control`-arm mechanism replication (DG ladder, `single_pool_364`, `ablate_athorny`, and two-layer thorny keep; `N = 21,500`, zero copying)

Written 2026-12-08 and committed to git **before** writing or running any E105 code. Directly resolves Blockers 1 and 2 of the pre-paper adversarial review of `9ad1760`.

## 1. Motivation

Two experimental blockers remain before drafting Paper 1:

1. **Blocker 1 (Inhibitory insulation lacks a saved 5-seed script & JSON):** In `results/e104.md` §2.2, the post-hoc `ablate_athorny` diagnostic ran on `seed = 0` only and was not saved to a JSON or script. We must put `ablate_athorny` into a reproducible script across all `5` independent seeds (`0–4`) × `u ∈ {0.07, 0.19}` × `{bg0, held-out eval0}` and verify whether `ablate_athorny (364) ≈ independent_w0 > Watson cross-weights (Grade C) > single_pool_364` across all 5 seeds — establishing cleanly that athorny cells add nothing to thorny recall, that shared global inhibition lets sub-join athorny bursts suppress thorny recall, and that separate PV pools prevent it.
2. **Blocker 2 (`0.74` vs. `control` plasticity condition):** Every mechanism control in E103–E104 ran at `0.74` potentiation (Ballesteros et al. 2012: `+74 ± 54%` in vivo field LTP, `n = 4` rats, two `1 s 100 Hz` trains, applied to every co-active pair after one viewing; adult slice LTP tops out at `0.23–0.29`). Under the model's measured one-viewing rule (`control`: `p = 0.30, f = 0.0785`), repeat recall is `0.54–0.66` across all four corners (below the recorded `0.81`). We must rerun **both** mechanisms — the complete DG attribution ladder (`StreamDG_col_600`, `DaleRandom40_col`, `Dale4x10_global_col`) AND the thorny sparsity + inhibitory-insulation controls (`single_pool_364`, `ablate_athorny_364`, plus thorny-only `two_layer` `bg0/eval0`) — under the **`control` arm** across all `5` independent seeds (`0–4`) × `u ∈ {0.07, 0.19}` to test whether each mechanism holds under both plasticity regimes or depends on `0.74`.

Note on the `0.72–1.23` keep reference: this target comes from monkey hippocampal units (mixed DG + CA3) against inferior temporal cortex units (Grade B), not CA3 against entorhinal cortex input.

## 2. Experimental design (`N = 21,500`, 100% zero copying, `seeds 0–4`, `R = 0.80`, `drive_win150`)

1. **Part 1 — Saved 5-seed `ablate_athorny` verification under `0.74` (`20` calibrated runs + `20` zero-refit held-out `eval0` runs):**
   - `u ∈ {0.07, 0.19}`, `R = 0.80`, `0.74`, `seeds 0–4`, `DaleConvergentDG` (10-lamella, matching E102/E103/E104 `single_pool_364` & `two_layer`), `ablate_athorny = True` (`rate_now = 0` for all athorny cells at study and recall) calibrated at BOTH `tgt = 364` and `tgt = 430` cells.
   - Evaluates both `background` list 0 and held-out `eval` list 0 (frozen gains, zero refit).
   - Also runs `independent_w0` (`w_AT = w_TA = 0.0`, `two_pool_homeo`) at `u = 0.19` (`5` seeds, `bg0` + `eval0`) to complete the paired `ablate_athorny (364)` vs. `independent_w0` vs. `Watson (w_AT = 0.183)` vs. `single_pool_364` comparison at BOTH `u = 0.07` and `u = 0.19`!
2. **Part 2A — Complete DG attribution ladder under the `control` arm (`p = 0.30, f = 0.0785`, `30` runs, all at strict `600` GCs):**
   - `u ∈ {0.07, 0.19}`, `R = 0.80`, `control`, `seeds 0–4`, single-pool `430`-cell CA3, global DG inhibition (`600 ± 2` GCs), global `MossyFibres`:
     1. `StreamDG_col_600` (`10` runs),
     2. `DaleRandom40_col` (`10` runs, ungrouped 40 random positive log-normal EC synapses),
     3. `Dale4x10_global_col` (`10` runs, `4 × 10` co-tuned positive log-normal synapses).
3. **Part 2B — Sparsity & inhibitory-insulation controls under the `control` arm (`20` calibrated runs + `30` zero-refit `bg0/eval0` runs):**
   - `u ∈ {0.07, 0.19}`, `R = 0.80`, `control`, `seeds 0–4`, `DaleConvergentDG` (10-lamella):
     1. `single_pool_364` (`control`, `10` calibrated + `10` held-out `eval0`),
     2. `ablate_athorny_364` (`control`, `10` calibrated + `10` held-out `eval0`),
     3. Zero-refit thorny-only `keepT` & held-out `eval0` evaluation of E102's `two_layer` `control` (`10` `bg0` + `10` `eval0`, frozen E102 `control` gains) + E102-matched `single_pool_430` `control` (`10` calibrated + `10` `eval0` — reusing `Dale4x10_global` or running lamellar `single_pool_430` `control` so the `single_430 → single_364 → two_layer → ablate_364` comparison is 100% matched!).

Saved output: `results/e105_control_arm_and_ablation_N21500.json`.

## 3. Pre-registered predictions (committed before any E105 code or run)

1. **P1 (Part 1 — Saved 5-seed inhibitory insulation under `0.74`):** Across `5/5` seeds at both `u = 0.07` and `u = 0.19` (on both `bg0` and held-out `eval0`):
   - `ablate_athorny_364` exceeds `single_pool_364` by `≥ +0.15` (`u = 0.07`) and `≥ +0.05` (`u = 0.19`) on `keepT`,
   - `ablate_athorny_364` matches `independent_w0` within `±0.025` (`mean |ΔkeepT| ≤ 0.025`) — confirming athorny cells contribute nothing to thorny recall,
   - Watson cross-weights (`w_AT = 0.183`, E103) sit slightly below `ablate_athorny_364` (`-0.02` to `-0.08` at `u = 0.07`), while still exceeding `single_pool_364` on `5/5` seeds.
2. **P2 (Part 2A — DG ladder under the `control` arm):** Under `control` weights (`d' ≈ 4.4–4.9`, where `rep` stays `< 0.75`), positive sparse weights (`DaleRandom40_col`) still raise `keepA` over `StreamDG_col_600` by `≥ +0.10` on `5/5` seeds at `u = 0.07` and `≥ +0.05` on `5/5` seeds at `u = 0.19`, and `Dale4x10_global_col` lifts `rep` by `≥ +0.15` over `StreamDG_col_600` on `5/5` seeds at both `u` levels.
3. **P3 (Part 2B — Inhibitory insulation under the `control` arm):** Under `control` weights, `ablate_athorny_364` and `two_layer` (`keepT`) still exceed `single_pool_364` (`keepA`) by `≥ +0.04` on `5/5` seeds at `u = 0.07` (both `bg0` and `eval0`), testing plainly whether inhibitory insulation persists without tetanus-level `0.74` LTP. (At `u = 0.19` `control`, we test honestly whether the insulation gap remains `> 0` or shrinks under weaker recurrents.)
