# E97 protocol: Explicit subtype-specific biophysical CA3 interneurons (`PV_T`, `PV_A`, `OLM`) — waking recall, emergent athorny participation, and offline sharp-wave ripples

Written 2026-12-08 and committed to git **before** writing or running any E97 code.

## 1. Motivation and exact failures addressed

E82, E83, E95, and E96 showed that CA3's single shared instantaneous feedback inhibition pool (`inh = g * out.sum()`, scaled by `ATHORNY_INHIBITION = 1.828`) fails on three fronts simultaneously:
1. **Zero athorny participation (`0.0000` vs. `15.4%` in vivo):** Thorny cells fired by mossy fibers flood the single pool and crush athorny cells deep below threshold at both study and recall, so athorny cells never enter stored engrams.
2. **Contradiction with recorded subtype-specific inhibition:** Under a single pool, preventing 100% athorny takeover requires `s > 0.91` under `WATSON_RATES` and `s ≥ 2.26` under `SAMMONS_RATES` (E82/E83), contradicting functional recordings (`0.91`, Watson et al. 2025; `0.52`, Morse-Mora et al. 2026). Yet Watson et al. (2025), Morse-Mora et al. (2026), and Zheng et al. (2026) all show that superficial (thorny) and deep (athorny) pyramidal cells are inhibited by **separate perisomatic interneuron subnetworks**, with athorny-targeting interneurons receiving no mossy-fiber feedforward input.
3. **No stable offline SWR regime (E95):** Instantaneous proportional inhibition cancels pyramidal spike-frequency adaptation `w` (any drop in `out` immediately drops `inh` by the same fraction), trapping offline activity in 5.6–5.8 s locked attractors or 100% saturation.

E97 replaces the single global inhibition pool with **explicit dynamical subtype-specific CA3 interneuron populations** grounded in recorded physiology, on **100% zero-copying `N = 21,500` CA3 cells** (no copying anywhere).

## 2. Explicit biophysical interneuron circuit (all ratios from verified sources in `docs/sources/`)

At each `dt = 2.0 ms` step (`fd.DT_MS`, Bazelot et al. 2010):

1. **Normalized pyramidal outputs by subtype** (`f_T = 0.76`, `f_A = 0.24`, Zheng et al. 2026):
   - `a_T = (out * thorny_mask).sum(dim=1, keepdim=True) / f_T`
   - `a_A = (out * athorny_mask).sum(dim=1, keepdim=True) / f_A`
2. **Two segregated perisomatic PV+ basket cell populations (`PV_T` targeting thorny, `PV_A` targeting athorny):**
   - Membrane time constant **`tau_PV = 9.0 ms`** (Miles 1990: `9 ± 3 ms`, 37°C CA3 slices).
   - GABA-A IPSC decay **`tau_IPSC_PV = 6.9 ms`** (`fd.IPSC_DECAY_MS`, Bazelot et al. 2010), with 1-step (`2.0 ms`) disynaptic synaptic transmission latency (total disynaptic onset ~3.5 ms, Miles 1990).
   - Subtype-specific excitation:
     - `E_PV_T = a_T + (1.92 * r_inh) * a_A` — `1.92` directly from Morse-Mora et al. (2026): deep (`A`) cell output evokes `-2.5 mV` GABA-A inhibition onto superficial thorny cells vs. `-1.3 mV` onto deep athorny cells (`2.5 / 1.3 = 1.92`).
     - `E_PV_A = a_A + 0.105 * a_T` — `0.105` directly from Watson et al. (2025): across-type coincident sIPSCs within ±0.5 ms are `0.62%` vs. `5.92%` deep–deep (`0.62 / 5.92 = 0.105`). **Zero mossy feedforward inhibition** onto athorny cells (Zheng et al. 2026).
   - Membrane & IPSC updates:
     - `V_PV_T(t+dt) = exp(-dt/9) * V_PV_T(t) + (1 - exp(-dt/9)) * E_PV_T`
     - `V_PV_A(t+dt) = exp(-dt/9) * V_PV_A(t) + (1 - exp(-dt/9)) * E_PV_A`
     - `inh_PV_T(t+dt) = exp(-dt/6.9) * inh_PV_T(t) + (1 - exp(-dt/6.9)) * g_PV * V_PV_T(t)`
     - `inh_PV_A(t+dt) = exp(-dt/6.9) * inh_PV_A(t) + (1 - exp(-dt/6.9)) * (r_inh * g_PV) * V_PV_A(t)`
   - **Relative perisomatic gain `r_inh = g_PV_A / g_PV_T`** is **never tuned** to fit athorny share; it is set strictly to three pre-registered recorded values:
     - **`r_inh = 0.91`** (primary; Watson et al. 2025 functional sIPSC rate ratio `2.0 / 2.2`),
     - **`r_inh = 1.00`** (equal perisomatic gain sensitivity),
     - **`r_inh = 1.83`** (Zheng et al. 2026 EM perisomatic synapse count ratio).
   - **Single calibration scalar `g_PV`:** Exactly as in E96, only **one** scalar `g_PV` is bisected on `s0 l0` (once for study, once for recall) so mean total active CA3 cells equals `2.0%` (`430` cells of `21,500`). **Zero parameters are tuned to athorny share, lure keep, or offline SWR metrics.**
3. **Slow facilitating dendritic O-LM interneuron population (`OLM`, Hájos et al. 2013: `88.1%` of SWRs; Pouille & Scanziani 2004):**
   - `tau_OLM = 20.0 ms`, `tau_IPSC_OLM = 18.0 ms`.
   - Facilitating recruitment variable `u_olm(t)` (`u0 = 0.15`, `tau_fac = 150.0 ms`, `u_inc = 0.08` per normalized population output `a_pop = out.sum() / (0.02 * N)`):
     - `u_olm(t+dt) = u0 + (u_olm - u0) * exp(-dt/150) + u_inc * (1 - u_olm) * a_pop * (dt / 10.0)`
     - `V_OLM(t+dt) = exp(-dt/20) * V_OLM(t) + (1 - exp(-dt/20)) * u_olm * out.sum()`
     - `inh_OLM(t+dt) = exp(-dt/18) * inh_OLM(t) + (1 - exp(-dt/18)) * (w_OLM_rel * g_PV) * V_OLM(t)`
   - Tested cleanly `w_OLM_rel = 0.0` (off) vs. `w_OLM_rel = 0.35` (on).
4. **CA3–CA3 recurrent short-term synaptic depression (`STD_rec`, Part B offline SWRs):**
   - Per-presynaptic-cell resource `x_rec(t) ∈ [0, 1]` (Tsodyks-Markram, Guzman et al. 2016 / Romani & Tsodyks 2015): `dx_rec/dt = (1 - x_rec)/600 ms - 0.25 * r_Hz * x_rec`, scaling presynaptic recurrent output `eff_out = out * x_rec`. Tested cleanly `off` vs. `on` in Part B.

## 3. Experimental parts (all on true zero-copying `N = 21,500`, M5 Pro MPS `fp32`)

- **Part A (Waking study + recall physiology & emergent athorny participation, `s0 l0`):**
  1. Primary sweep (`u = 0.07, R = 0.80`, `DaleConvergentDG`, `burst_win150`, `control` and `0.74`): test `{WATSON_RATES, SAMMONS_RATES} × {r_inh ∈ {0.91, 1.00, 1.83}} × {OLM off, OLM on}` (`24` arms). Measure `athorny_share_study`, `athorny_share_recall`, `d'`, `exact_copy_overlap`, `stored_share`, `phi_repeat`, `phi_lure`, `keep_ratio_nom`, `keep_ratio_act`, and `foil_best_overlap`.
  2. Full 4-corner `(u, R)` check at primary `WATSON_RATES`, `r_inh = 0.91` (`OLM off` and `OLM on`), across `u ∈ {0.07, 0.19} × R ∈ {0.80, 0.67}` × `{control, 0.74}` (`16` arms), directly compared against E96 Part A.
  - Saved to `results/e97_partA_interneurons_N21500.json`.

- **Part B (Genuine offline NREM SWR & replay test on exact waking-calibrated `g_PV`, zero noise-above-threshold artifact):**
  - Uses the **exact waking-calibrated `g_PV`** from Part A (`WATSON_RATES`, `r_inh = 0.91`, `u = 0.07, R = 0.80`, `128` stored thorny+athorny memories, `0.74` and `control`), `mossy = 0`, `ACH_OFF` (`rec = 1.0`, `athorny_burst = 1.0`, `thorny_burst = 0.0`, adaptation ON).
  - **Strictly subthreshold spontaneous synaptic drive:** background noise mean `0.0` (strictly `< θ_A = 0.40 × θ_T`, eliminating E95's noise-above-threshold artifact), driven by weak zero-mean Ornstein-Uhlenbeck synaptic fluctuations (`tau_n = 10 ms`, `sigma_n ∈ {0.35, 0.55} × θ_T`) so isolated cells occasionally cross threshold spontaneously and test whether the network generates brief self-terminating SWRs.
  - **2 × 2 × 2 factorial design** (`8` conditions × `8` independent `6.0 s` bouts each = `64` bouts per noise level, plus `SAMMONS_RATES` comparison):
    - `STD_rec`: `off` vs. `on` (`U0 = 0.25, tau_rec = 600 ms`)
    - `OLM`: `off` (`0.0`) vs. `on` (`0.35`)
    - `athorny`: `intact` vs. `no_athorny`
  - Every bout logs: number of SWR events (defined strictly as population activity crossing `≥ 0.5%` = `108` cells and returning below `0.2%` = `43` cells), median & IQR event duration (ms), peak active cells (`thorny` and `athorny`), max saturation fraction, inter-event quiet intervals, number of distinct stored memories replayed (`peak O1 ≥ 0.35`), and sequential transition count (back-to-back distinct memories).
  - Saved to `results/e97_partB_swr_N21500.json`.

## 4. Pre-registered predictions (committed before any E97 code or run)

1. **P1 (Stability & emergent athorny participation without tuning):** Under subtype-segregated `PV_T` / `PV_A` at Watson's functional ratio `r_inh = 0.91`, **both** `WATSON_RATES` and `SAMMONS_RATES` avoid 100% athorny takeover (`athorny_share_recall < 0.50`, `exact_copy_overlap ≥ 0.80` under `0.74`) AND avoid 0% athorny extinction (`0.05 ≤ athorny_share_recall ≤ 0.35`, targeting `15.4%` in vivo), resolving E82/E83's single-pool paradox.
2. **P2 (Waking recall & lure keep at true `N = 21,500`):** At `WATSON_RATES`, `r_inh = 0.91`, `burst_win150 0.74` clears `exact_copy_overlap ≥ 0.85` across all 4 `(u, R)` corners AND raises actual lure keep ratio above E96 Part A (`0.839`, `0.719`, `0.718`, `0.613`) by at least `+0.02` in at least 3 of 4 corners (testing whether perforant + `T→A` driven athorny participation closes the lure-keep margin reopened in E96).
3. **P3 (Genuine self-terminating offline SWRs vs. E95 locked attractors):** Under waking-calibrated `g_PV` and strictly subthreshold noise, explicit `PV_T/PV_A + OLM + STD_rec` produces **self-terminating SWRs** with median duration `25–150 ms` (vs. E95's `5,600–5,800 ms`), peak sparsity `0.5%–5.0%` (`108–1,075` cells, zero 100% saturation: `max active < 15%`), quiet inter-event intervals `≥ 100 ms`, and `≥ 3` distinct stored memories replayed per `6 s` bout — whereas turning BOTH `OLM` and `STD_rec` off either stays silent or locks into `> 500 ms` attractors.
4. **P4 (Causal athorny SWR initiation without thorny seizure):** Under strictly subthreshold noise in the SWR-generating condition, silencing athorny cells (`no_athorny`) reduces SWR event count by `≥ 40%` **without** triggering E95's thorny saturation (`max active thorny < 15%`), because `PV_T` independently protects the thorny subnetwork.
