# E106 Protocol: Insulation Confound Control, Saved Time-Course Traces, DG Overlaps, and One-Shot CA3 Potentiation Threshold Sweeps

Pre-registered before any code or simulation runs. All runs use five independent zero-copying $N = 21{,}500$ networks (`net_seed` 0–4) on `2,048`-assembly cortical inputs (`ColumnarInputs`), evaluated on both calibration list 0 (`background`) and zero-refit held-out list 0 (`eval`) with frozen inhibitory gains.

## Part C — Insulation Confound Control (`0.56×` athorny PP) and Saved `0–150 ms` Traces

Previous `single_pool` runs (`E103`–`E105`) omitted the `0.56×` athorny perforant-path scaling (`PP_ATH_CUI = 0.56`) that was applied in `two_layer`, `independent_w0`, and `ablate_athorny`, and used `inh_scale = 1.83` (`fd.ATHORNY_INHIBITION`) on athorny cells. Part C removes that confound and saves direct time-course traces:

1. **Matched-PP `single_pool` controls (`5 seeds × u ∈ {0.07, 0.19} × {0.74, control} × {bg0, eval0}`):**
   - `single_pool_430_pp056`: single shared inhibitory pool (`inh_scale = 1.83`), target `430` cells, **`0.56×` athorny PP**.
   - `single_pool_364_pp056`: single shared inhibitory pool (`inh_scale = 1.83`), target `364` cells, **`0.56×` athorny PP**.
   - `single_pool_364_pp056_inh1`: single shared inhibitory pool with **equal inhibition (`inh_scale = 1.0`, `g_A = g_T`)**, target `364` cells, **`0.56×` athorny PP** (matching the literal `g_A = g_T` shared-pool architecture of Sammons et al. 2025 / Hunt et al. 2018).
2. **Saved `0–150 ms` time-course traces (`5 seeds × u ∈ {0.07, 0.19}`, `0.74` arm, repeat and lure trial means at every `2 ms` step):**
   - Record `out_T(t)`, `out_A(t)`, `active_A_count(t)` (cells with `rate > 0`), `active_T_count(t)`, `inh_pv_t(t)`, and `inh_pv_a(t)` across `single_pool_364_pp100` (original unscaled), `single_pool_364_pp056` (`inh_scale = 1.83`), `single_pool_364_pp056_inh1` (`inh_scale = 1.0`), `two_layer` (Watson), and `ablate_athorny_364`.

### Pre-registered Predictions (Part C)
- **P-C1 (PP confound verdict):** Compare `ablate_athorny_364` (from `e105`) against `single_pool_364_pp056` (`inh_scale = 1.83`) and `single_pool_364_pp056_inh1` (`inh_scale = 1.0`).
  - If `single_pool_364_pp056` closes the `u = 0.07, 0.74` gap to within `0.05` of `ablate_athorny_364`, then the previous `inh_scale = 1.83` gap was driven by unscaled `1.0×` athorny PP drive rather than pooled inhibition.
  - Under equal-inhibition shared pool (`single_pool_364_pp056_inh1`, `g_A = g_T`, `0.56×` PP), early athorny bursting will strongly suppress thorny recall (`ablate_athorny_364 − single_pool_364_pp056_inh1 ≥ +0.15` on `5/5` seeds at `u = 0.07, 0.74`, and `> 0` on `5/5` seeds under `control`).
- **P-C2 (Direct burst-trace verification):** Saved traces will quantify exact peak `out_A(t)` timing (`ms`) and `inh_pv_t(t)` elevation across all conditions; any claim about transient athorny bursts in the manuscript will quote only these saved traces.

---

## Part D — Dentate Gyrus Study–Test Overlaps Across the 4-Step Wiring Ladder

For `5 seeds × u ∈ {0.07, 0.19}` at fixed `2,048`-assembly cortical input (`R = 0.80`) and `600` active granule cells, save the exact dentate gyrus *Arc* overlaps (`phi_rep_DG`, `phi_lure_DG`, `phi_foil_DG`, and `dg_keep`) alongside EC overlaps (`ec_keep_act`) for all four wiring steps: `StreamDG_600`, `DaleRandom40`, `Dale4x10_global`, and `Dale4x10_lamellar`.

### Pre-registered Prediction (Part D)
- **P-D1:** Replacing signed weights (`StreamDG_600`) with `40` random strictly positive log-normal weights (`DaleRandom40`) increases both `phi_lure_DG` and `dg_keep` on `5/5` seeds at `u = 0.07` and `u = 0.19`, directly testing the sign-cancellation account in DG output.

---

## Part A — One-Shot CA3 Potentiation × Repeat-Reliability Threshold Surface

In the two-layer Watson-segregated circuit (`N = 21,500`, `LOAD = 128`, `150 ms` recall window, `count_from = 94 ms`, `0.56×` athorny PP, `364` thorny + `66` athorny calibration targets), sweep:
- `u ∈ {0.07, 0.19}`
- `R ∈ {0.67, 0.80, 0.90, 1.00}` (at `R = 1.00`, repeats are exact noiseless copies of study patterns with zero per-neuron trial noise, matching `e96b`)
- `plasticity ∈ {control, 0.20, 0.35, 0.50, 0.74, 1.00}` (`control` = probabilistic one-viewing rule `p = 0.30, f = 0.0785, REC_LTP = 1.78`; numerical values = uniform fractional potentiation on co-active pairs)
- `5 seeds (0..4)`, calibrating `study_gains` once per `(seed, u, R)` on list 0 and `recall_gains` per `(seed, u, R, plasticity)` on list 0, then evaluating both calibration list 0 and held-out list 0 with **frozen gains**.

For every condition, save per-seed `rep`, `rep_T`, `rep_A`, `phi_repeat`, `phi_lure`, `phi_foil`, `phi_repeat_T`, `phi_lure_T`, `phi_foil_T`, `keep_A`, `keep_T`, `foil`, `stored_T`, `stored_A`, `joined_T`, `joined_A`, and `d_measured`. Compute the minimum potentiation crossing target overlaps `0.60, 0.70, 0.81, 0.90`.

### Pre-registered Predictions (Part A)
- **P-A1 (Noiseless repeat test of `control`):** At `R = 1.00` (exact noiseless repeats), the measured one-viewing rule (`control`) reaches `rep ≥ 0.81` on `≥ 4/5` seeds at both `u = 0.07` and `u = 0.19` (checking whether `e96b`'s single-pool `0.913 / 0.895` survives two-layer wiring).
- **P-A2 (Noisy repeat potentiation threshold):** At `R = 0.80` and `R = 0.67`, the measured one-viewing rule (`control`) stays below `0.81` on `5/5` seeds on both calibration and held-out lists, and the minimum uniform potentiation required to reach `0.81` increases monotonically as `R` decreases (`R = 1.00 < 0.90 < 0.80 < 0.67`).

---

## Part B — Sensitivity at the Potentiation Threshold (Memory Load & Readout Window)

Test whether changing memory load or recall integration duration lowers the potentiation threshold enough for the measured one-viewing rule (`control`) to reach `0.81` under noisy repeats:

1. **Readout-window sensitivity (`LOAD = 128`, exact same trained networks as Part A):**
   - `window = 100 ms` (`count_from = 44 ms`, final `56 ms` half-cycle) and `window = 200 ms` (`count_from = 144 ms`, final `56 ms` half-cycle), across all `5 seeds × u ∈ {0.07, 0.19} × R ∈ {0.67, 0.80, 0.90, 1.00} × plasticity ∈ {control, 0.20, 0.35, 0.50, 0.74, 1.00}` (calibration + frozen held-out list).
2. **Memory-load sensitivity (`window = 150 ms`, `count_from = 94 ms`):**
   - `LOAD = 64` (`32` repeats / `32` lures / `32` foils) and `LOAD = 256` (`128` repeats / `128` lures / `128` foils), across `5 seeds × u ∈ {0.07, 0.19} × R ∈ {0.67, 0.80, 0.90, 1.00} × plasticity ∈ {control, 0.20, 0.35, 0.50, 0.74, 1.00}` (calibration + frozen held-out list).

### Pre-registered Predictions (Part B)
- **P-B1 (Monotonic load & window effects):** Lowering load (`64 < 128 < 256`) and lengthening integration (`200 ms > 150 ms > 100 ms`) raise repeat overlap and lower the minimum potentiation needed to cross `0.81`.
- **P-B2 (Control-rule ceiling check):** Report plainly whether ANY `(LOAD, window)` combination reaches `mean rep ≥ 0.81` under `control` at `R = 0.80` or `R = 0.67`; pre-registered expectation is that `LOAD = 64` at `R = 0.80` may approach or cross `0.81`, while `LOAD = 128` and `256` remain below `0.81` across all three readout windows (`100, 150, 200 ms`).
