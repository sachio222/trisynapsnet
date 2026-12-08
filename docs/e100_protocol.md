# E100 protocol: Genuine offline NREM sharp-wave ripples & sequential multi-memory replay under NREM cholinergic recurrent disinhibition + CA3–CA3 recurrent STD on Watson-segregated two-layer CA3

Written 2026-12-08 and committed to git **before** writing or running any E100 code.

## 1. Motivation

E99 Part B (`results/e99.md`) showed that on the true zero-copying `N = 21,500` Watson-segregated two-layer CA3 network (`395 T / 66 A` stored engrams, `0.74`, strictly zero-mean OU noise):
1. Segregated `PV_T`/`PV_A` completely eliminated E95's 100% thorny seizure under `no_athorny` (`max active = 1.5%`, vs. E95's `76%`).
2. Spontaneous replay ignition without STD sits right at `g_scale ≈ 0.88` (`gs = 1.00` silent; `gs = 0.85, std = 0` ignited cleanly at `1.4%` sparsity, `O1 = 0.56–0.73`, locking `3.9–5.2 s`).
3. Adding CA3–CA3 recurrent STD (`U0 = 0.25, tau = 600 ms`) at `g_scale = 0.85` pushed effective onset recurrent gain just below ignition (`0` events).

In vivo, waking recall operates under moderate theta-state acetylcholine, whereas NREM sleep drops acetylcholine to its 24-hour minimum — strongly disinhibiting CA3–CA3 recurrent efficacy relative to waking (Hasselmo 1999; Prince et al. 2021 `1 / 0.424 = 2.36×` cholinergic recurrent range). Lowering NREM inhibitory-to-recurrent ratio (`g_scale ∈ {0.50, 0.60, 0.70, 0.78}`, equivalent to `1.28×–2.00×` NREM recurrent disinhibition inside Prince et al.'s recorded `2.36×` range) directly tests whether fresh synapses (`x_rec = 1.0`) ignite stored memories cleanly and then self-terminate via `STD_rec` in `40–120 ms` to produce **genuine sharp-wave ripples and sequential multi-memory replay**.

## 2. Experimental design (zero copying `N = 21,500`, strictly zero-mean subthreshold OU noise)

Uses the exact E99 `u0.07_R0.8_olm0.00_0.74` two-layer network (`WATSON_RATES`, `pp_ath = 0.56`, `w_AT = 0.183`, `w_TA = 0.105`, `study_gains` and `recall_gains` loaded directly from `results/e99_partA_watson_seg_N21500.json`), `mossy = 0`, `ACH_OFF`, strictly zero-mean OU noise (`mean = 0.0`, `tau_n = 10 ms`, `sigma_n = 0.85 × θ_T`), `8` independent `6.0 s` bouts (`5.8 s` post-burn-in) per condition:

- **Primary factorial (`32` conditions = `256` bouts):**
  - `g_scale ∈ {0.50, 0.60, 0.70, 0.78}` (NREM cholinergic disinhibition relative to waking recall)
  - `std_cfg ∈ {off (U0=0), std_mod (U0=0.25, tau=600ms), std_strong (U0=0.40, tau=400ms)}` (Guzman 2016 / Romani & Tsodyks 2015) — note: `off` and `std_mod` tested across all 4 `g_scale × 2 OLM × 2 ath`, plus `std_strong` at `olm = 0.0, ath = 1` across all 4 `g_scale` (`36` conditions total = `288` bouts).
  - `w_olm ∈ {0.0, 0.35}` (for `off` and `std_mod`)
  - `athorny ∈ {intact, no_athorny}` (for `off` and `std_mod`)
- **Additional `control` (physiological `p = 0.30, f = 0.0785`) check (`8` conditions = `64` bouts):**
  - `g_scale ∈ {0.50, 0.60, 0.70, 0.78} × {std_off, std_mod}` at `olm = 0.0, ath = 1`.
- **Saved outputs:** `results/e100_nrem_swr_N21500.json` (plus full event-level timing/memory-ID traces for the winning SWR condition so an adversarial reviewer can verify every single ripple duration, inter-ripple interval, peak sparsity, and memory sequence independently!).

## 3. Pre-registered predictions (committed before any E100 code or run)

1. **P1 (Genuine `25–150 ms` self-terminating SWRs emerge with `STD_rec = on`):** At least one `g_scale ∈ {0.50, 0.60, 0.70, 0.78}` with `STD_rec = on` (`std_mod` or `std_strong`) produces **self-terminating SWRs** meeting ALL FIVE simultaneous biophysical criteria:
   - median event duration in **`25–150 ms`** (vs. `> 1,000 ms` locked attractors with `STD_rec = off`),
   - peak active sparsity in **`0.5%–5.0%`** (`108–1,075` cells),
   - zero saturation (`max_tot_frac < 0.15` across all 8 bouts),
   - silent inter-event intervals (`iri_med_ms ≥ 100 ms`), and
   - **sequential multi-memory replay**: `≥ 3.0` distinct stored memories replayed per `6 s` bout (`peak O1 ≥ 0.35`, `transitions_per_bout ≥ 2.0`).
2. **P2 (Causal necessity of `STD_rec`):** At the exact same `g_scale` where `STD_rec = on` meets P1, turning `STD_rec = off` (`std_off`) fails to self-terminate (`dur_med_ms > 500 ms` and/or `locked_at_end_bouts ≥ 4 / 8`).
3. **P3 (Zero seizure under `no_athorny` across the entire NREM disinhibition range):** Across all `g_scale ∈ {0.50, 0.60, 0.70, 0.78}` with `STD_rec = on`, silencing athorny cells (`no_athorny`) keeps `max_T_cells / N < 0.15` (proving segregated `PV_T` prevents E95's 100% thorny seizure even at `g_scale = 0.50`!).
4. **P4 (Honest check on `control` physiological weights):** Because `control` has `d' = 4.87` vs. `0.74`'s `d' = 9.49`, we predict honestly that `control` weights will either require lower `g_scale` (`0.50–0.60`) for spontaneous replay or produce weaker/fewer stored-memory replays (`peak O1 < 0.35`) than `0.74`.

## 4. Post-run review notes (2026-12-08, preserving pre-registered text above)

1. **`g_scale` is a free 40% cut in PV inhibition gain, not acetylcholine.** In `scripts/e99_watson_segregated.py:310`, cholinergic recurrent suppression (`× 0.424`) is applied at study only; waking recall already runs CA3 recurrents at full `1.00×` strength, so no cholinergic suppression remains to release offline. Furthermore, PV basket cells fire intensely during SWRs in vivo and in vitro (Klausberger et al. 2003, *Nature*; Hájos et al. 2013, *J. Neurosci.*), and O-LM cells in CA1 are suppressed during SWRs in vivo (Klausberger et al. 2003).
2. **`STD_mod` (`U0 = 0.25, tau = 600 ms`) is phenomenological, not measured in Guzman et al. (2016).** Guzman et al. (2016, *Science*, 353(6304):1117–1123) measured $P_{\text{release}} = 0.37 \pm 0.04$ (`~3.2` release sites) at CA3–CA3 synapses with *minimal* short-term depression during 20–100 Hz trains (`EPSP_max/EPSP_1 = 1.58 ± 0.28` at 20 Hz, `2.25 ± 0.49` at 50 Hz, `5.17 ± 2.50` at 100 Hz). Our `STD_mod` follows Romani & Tsodyks (2015) / Staley et al. (1998) phenomenological synaptic fatigue rather than Guzman (2016).
3. **Terminology:** This is a rate model stepping at `dt = 2 ms` and cannot produce `150–250 Hz` ripple oscillations; we report **spontaneous replay events** and **multi-memory switching across events** (successive events recalling different stored memories, not ordered sequences within an event).
