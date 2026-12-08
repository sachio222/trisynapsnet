# E98 protocol: Biophysical two-layer CA3 (`PV_T`, `PV_A`, `OLM`, recorded `0.56×` athorny dendritic scaling) — waking recall, athorny participation, and offline SWRs

Written 2026-12-08 and committed to git **before** writing or running any E98 code.

## 1. Motivation (fixing E97's two exact failure modes)

E97 (`results/e97.md`, committed `d6b0384`) failed P1 cleanly: all 13 completed arms flipped to `athorny = 1.000` (0 thorny cells active at study and recall). Diagnosis isolated two exact causes:
1. **Artificial `1 / 0.24 = 4.17×` cross-inhibition amplification:** E97 divided `out_A` by `f_A = 0.24` before multiplying by Morse-Mora's `1.92 × r_inh`, sending `7.3×–14.6×` `out_A` onto thorny cells while thorny sent only `0.14×` `out_T` onto athorny cells.
2. **Unscaled athorny perforant input:** E96 and E97 gave athorny cells the same `3,750` perforant synapses as thorny cells despite athorny cells having `0.40×` rheobase (`100` vs. `250 pA`), `0.56×` dendritic length in mouse (Cui et al. 2026; `0.65×` in human, Morse-Mora et al. 2026), and `0.29×` spontaneous excitatory input rate (Watson et al. 2025) — giving athorny cells `2.5×` higher perforant excitation-to-threshold ratio (`22.7×` vs. `9.1×`) at `t = 0`.

E98 fixes both flaws on **100% zero-copying `N = 21,500` CA3 cells**, tests **both** single-gain emergent balance (`single_g`) and explicit two-subnetwork homeostatic balance (`two_pool_homeo`), and runs a strictly controlled offline NREM SWR test under zero-mean subthreshold OU noise.

## 2. Exact E98 circuit equations (zero cell copying, `N = 21,500`)

1. **Recorded dendritic arbor scaling of athorny perforant input (Cui et al. 2026):**
   - Thorny cells receive `3,750` perforant synapses (`1.00×`).
   - Athorny cells have their perforant excitation scaled by `pp_ath_scale = 0.56` (Cui et al. 2026 mouse dendritic length ratio `4,450 / 8,000 µm = 0.556`; `1.00` also tested in Part A as an explicit ablation control).
2. **Segregated perisomatic `PV_T` and `PV_A` pools WITHOUT `1/f_A` amplification (`dt = 2.0 ms`):**
   - Raw subtype outputs in identical physical spike-output units:
     - `out_T = (out * thorny_mask).sum(dim=1, keepdim=True)`
     - `out_A = (out * athorny_mask).sum(dim=1, keepdim=True)`
   - Subtype-specific interneuron drives:
     - `E_PV_T = out_T + w_AT * out_A`  (where `w_AT = 1.92 * (g_PV_A / g_PV_T)` so 1 unit of `out_A` evokes `1.92×` stronger IPSP onto `T` than onto `A`, matching Morse-Mora 2026 `-2.5 / -1.3 mV`, with **no** `4.17×` division by `0.24`!)
     - `E_PV_A = out_A + 0.105 * out_T`  (`0.105 = 0.62% / 5.92%`, Watson 2025; zero mossy FFI onto athorny per Zheng 2026).
   - Membrane (`tau_PV = 9.0 ms`, Miles 1990) and 1-step disynaptic GABA-A IPSC (`tau_IPSC = 6.9 ms`, Bazelot 2010):
     - `inh_PV_T(t+dt) = keep_ipsc * inh_PV_T(t) + (1 - keep_ipsc) * g_PV_T * V_PV_T(t)`
     - `inh_PV_A(t+dt) = keep_ipsc * inh_PV_A(t) + (1 - keep_ipsc) * g_PV_A * V_PV_A(t)`
     - `V_PV_T(t+dt) = keep_pv * V_PV_T(t) + (1 - keep_pv) * E_PV_T(t)`
     - `V_PV_A(t+dt) = keep_pv * V_PV_A(t) + (1 - keep_pv) * E_PV_A(t)`
3. **Slow facilitating dendritic O-LM pool (`OLM`, Hájos 2013 `88.1%` of SWRs):**
   - Identical to E97 (`tau_OLM = 20 ms`, `tau_IPSC_OLM = 18 ms`, `u0 = 0.15`, `tau_fac = 150 ms`, `u_inc = 0.08`, `g_OLM = w_olm_rel * g_PV_T`, tested `w_olm_rel ∈ {0.0, 0.35}`).
4. **Two explicitly distinct calibration modes (never conflated):**
   - **Mode 1 (`single_g` — 1 calibration scalar, tests emergent athorny share):** Fix `g_PV_A / g_PV_T = r_inh ∈ {0.91, 1.00, 1.83}` from recordings; bisect ONLY `g_PV_T` on `s0 l0` so total active cells = `2.0%` (`430` cells). Whatever `athorny_share` results is an un-tuned emergent output.
   - **Mode 2 (`two_pool_homeo` — 2 homeostatic gain scalars, explicitly disclosed):** Each segregated interneuron subnetwork (`PV_T`, `PV_A`) independently maintains its own recorded in vivo firing setpoint on `s0 l0` (`364` thorny cells = `84.6%` of `430`, `66` athorny cells = `15.4%` of `430`, matching Hunt et al. 2018; disclosed explicitly as 2 homeostatic setpoints, NOT an emergent prediction of `15.4%`). Once calibrated on `s0 l0`, `(g_PV_T, g_PV_A)` are held **fixed** for all zero-free-parameter tests of 4-corner lure keep (Part A2) and offline SWRs (Part B).
5. **CA3–CA3 recurrent short-term synaptic depression (`STD_rec`, Part B):**
   - `dx_rec/dt = (1 - x_rec) / 600 ms - 0.25 * r_Hz * x_rec`, scaling presynaptic recurrent output `eff_out = out * x_rec` (`off` vs. `on`).

## 3. Experimental parts (all on true zero-copying `N = 21,500`, M5 Pro MPS `fp32`)

- **Part A1 (Single-gain emergent balance test & drive budget, `u0.07 R0.8`, `s0 l0`):**
  - Test `Mode 1 (single_g)` across `{WATSON_RATES, SAMMONS_RATES} × {pp_ath_scale ∈ {0.56, 1.00}} × {r_inh ∈ {0.91, 1.00, 1.83}}` (`12` study+recall arms under `burst_win150 0.74`). Log `athorny_share_study`, `athorny_share_recall`, `exact_copy_overlap`, `keep_ratio_nom`, `keep_ratio_act`, `foil_best_overlap`, and `d'`.
- **Part A2 (Full 4-corner `(u, R)` waking recall & lure keep under `Mode 2 two_pool_homeo` + best `Mode 1` if stable, `WATSON_RATES`, `pp_ath_scale = 0.56`):**
  - Test `u ∈ {0.07, 0.19} × R ∈ {0.80, 0.67} × {control, 0.74} × {OLM off, OLM on}` (`16` arms) against E96 Part A (`athorny = 0.0000`).
  - Saved to `results/e98_partA_two_layer_N21500.json`.
- **Part B (Offline NREM SWR test on `Mode 2` genuine ~85% T / ~15% A engrams, strictly zero-mean subthreshold OU noise):**
  - Uses `WATSON_RATES`, `pp_ath_scale = 0.56`, `u0.07 R0.8`, `128` stored thorny+athorny memories (`0.74` and `control`), `mossy = 0`, `ACH_OFF`.
  - **Strictly zero-mean OU synaptic noise** (`mean = 0.0`, `tau_n = 10 ms`, `sigma_n ∈ {0.55, 0.85, 1.20} × θ_T`).
  - Tests `g_scale ∈ {1.00 (exact waking gain), 0.85 (mild NREM disinhibition)}` × `STD_rec ∈ {off, on}` × `OLM ∈ {off, on}` × `athorny ∈ {intact, no_athorny}` (`8` independent `6.0 s` bouts per condition).
  - Saved to `results/e98_partB_swr_N21500.json`.

## 4. Pre-registered predictions (committed before any E98 code or run)

1. **P1 (Fixing `1/0.24` amplification + `0.56×` dendritic scaling eliminates E97's 100% athorny takeover in `Mode 1`):** Under `WATSON_RATES`, `pp_ath_scale = 0.56`, and `r_inh = 1.83` (Zheng EM), `Mode 1 (single_g)` avoids both `1.00` athorny takeover and `0.00` athorny extinction (`0.03 ≤ athorny_share_recall ≤ 0.40`, `exact_copy_overlap ≥ 0.85`). (If `r_inh = 0.91` still over-recruits athorny cells under `single_g`, that honestly establishes that two-subnetwork homeostatic gain scaling `Mode 2` is required.)
2. **P2 (Genuine two-layer ~85% T / ~15% A engrams in `Mode 2` preserve recall and test lure keep across all 4 `(u, R)` corners):** Under `Mode 2 (two_pool_homeo)` with `WATSON_RATES`, `pp_ath_scale = 0.56`, `burst_win150 0.74` achieves `exact_copy_overlap ≥ 0.85` in all 4 `(u, R)` corners, `athorny_share_recall ∈ [0.10, 0.22]`, `foil_best_overlap ≤ 0.22`, and tests whether actual lure keep ratio clears `≥ 0.72` in at least 3 of 4 corners (improving over E96's `0.839, 0.719, 0.718, 0.613`).
3. **P3 (Genuine self-terminating offline SWRs under zero-mean subthreshold noise):** In `Part B` with `STD_rec = on` (with or without `OLM`), at least one waking-level (`g_scale ∈ {1.00, 0.85}`) strictly zero-mean noise regime produces **self-terminating SWRs** with median duration `25–150 ms`, peak sparsity `0.5%–5.0%` (`108–1,075` cells), `max_tot_frac < 0.15` (zero saturation), silent inter-event intervals `≥ 100 ms`, and `≥ 3` distinct stored memories replayed per `6 s` bout — whereas `STD_rec = off, OLM = off` either stays silent or locks into `> 500 ms` attractors.
4. **P4 (Causal athorny SWR initiation without thorny seizure):** In the SWR-generating condition of `Part B`, silencing athorny cells (`no_athorny`) reduces SWR event rate by `≥ 40%` while keeping `max_T_cells / N < 0.15` (no E95 thorny seizure).
