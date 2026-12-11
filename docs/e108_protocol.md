# E108 Protocol: Smooth-Onset Threshold Fill-In (+25%, +30%, p = 0.80), Plateau vs. Non-Plateau Cell Recall Split, and Smooth-Onset Single-Gain r_inh Sweep

Pre-registered and committed to git **before** writing or running any E108 simulation script. Directly closes the two remaining empirical gaps from the v3 adversarial review (`9d7d0ef`): removing 15-point threshold interpolation gaps (`+20% -> +35%`, `p = 0.70 -> 0.90`), directly measuring whether non-plateau stored cells drop out of recall, and measuring single-gain athorny participation across recorded `r_inh` values under smooth `20 ms` onset so no headline claim in the abstract relies on step-onset runs.

All runs use five completely independent $N = 21{,}500$ networks (`net_seed 0–4`) on $2{,}048$-assembly entorhinal inputs (`ColumnarInputs`) under `smooth_ramp_20ms` (`alpha(k) = min(1, (k+1)*dt / 20 ms)`).

---

## Part 1 — Smooth-Onset Threshold Fill-In (`+25%, +30%, p = 0.80`) and Plateau vs. Non-Plateau Recall Split

- **Circuit:** Two-layer Watson (`364 T / 66 A`, `0.56×` athorny PP, `w_AT = 0.183, w_TA = 0.105`), `LOAD = 128`, `150 ms` readout (`count_from 94 ms`), `smooth_ramp_20ms`, calibration (`bg0`) + frozen held-out evaluation (`eval0`), `5` seeds (`0–4`), all `4` `(u, R)` corners (`u ∈ {0.07, 0.19} × R ∈ {0.80, 0.67}`).
- **Conditions (`160` runs total):**
  1. Uniform `+25%` (`u0.25`) and `+30%` (`u0.30`) across all 4 corners (`80` runs).
  2. Subset plateau `p = 0.80` (`+78%`, `f = 0.0785`, mean `+63.6%`) across all 4 corners (`40` runs), saving separate held-out repeat recall on **plateau stored cells** (`rep_plateau`) vs. **non-plateau stored cells** (`rep_nonplateau`), for all cells and thorny cells alone.
  3. Subset plateau `p = 0.30` (`+78%`, `f = 0.0785`, mean `+27.7%`) rerun with the exact same `plateau_mask` logger across all 4 corners (`40` runs) so we have the direct plateau vs. non-plateau recall split at both `p = 0.30` and `p = 0.80` across all 4 corners.

### Pre-registered Predictions (Part 1)
- **P1a (Direct bracket of `0.81` threshold and lure-preservation gap):** At `R = 0.80`, held-out repeat recall crosses `0.81` between `+25%` and `+30%` uniform (`u = 0.07` and `u = 0.19`), while held-out lure preservation (`keep_ratio_act`) remains `< 0.72` on `5/5` networks at BOTH `+25%` and `+30%` in all `4/4` corners (confirming directly without interpolation that reaching `0.81` inside `23–29%` slice LTP fails the `0.72–1.23` lure-preservation reference).
- **P1b (`p = 0.80` threshold):** At `p = 0.80` (`+63.6%` mean), held-out repeat recall sits near `0.81` (`0.79–0.83` across corners; crossing `0.81` at `u = 0.07` and hovering just below `0.81` at `u = 0.19`).
- **P1c (Direct test of non-plateau dropout mechanism):** On `5/5` networks in all `4/4` corners at both `p = 0.30` and `p = 0.80`, plateau stored cells (`rep_plateau`) are recalled at a dramatically higher rate than non-plateau stored cells (`rep_nonplateau`), with `rep_plateau - rep_nonplateau >= +0.25` on `5/5` networks across all `4` corners at `p = 0.30` (and `>= +0.15` at `p = 0.80`).

---

## Part 2 — Smooth-Onset Single-Gain `r_inh` Athorny Participation Sweep

- **Circuit:** Single-gain Watson-segregated (`w_AT = 0.183, w_TA = 0.105`, `g_A = r_inh * g_T`, 1D bisection to `430` total active cells, `0.56×` athorny PP), `u = 0.07, R = 0.80, +74%` uniform potentiation, `LOAD = 128`, `150 ms`, **`smooth_ramp_20ms`**, `5` seeds (`0–4`), calibration + frozen held-out `eval0` (`90` evaluations across `45` calibrated networks):
  - `watson`: `r_inh ∈ {0.52, 0.82, 0.91, 1.00, 1.83}` (`25` networks)
  - `sammons`: `r_inh ∈ {0.52, 0.82, 0.91, 1.00}` (`20` networks)

### Pre-registered Predictions (Part 2)
- **P2a (Extreme `r_inh` sensitivity survives smooth onset):** Under `smooth_ramp_20ms` with `watson` wiring, study athorny share still spans a steep cliff across Morse-Mora's recorded strength bounds (`r_inh = 0.52` mean gives `>= 40%` study athorny share on `5/5` networks; `r_inh = 0.82` median stays `<= 10%` on `5/5` networks), confirming that athorny participation remains unpinned by published inhibition ratios under smooth onset.
- **P2b (Wiring compatibility under smooth onset):** Under `smooth_ramp_20ms`, `sammons` wiring still produces substantially higher study athorny share (`>= 40%` on `5/5` networks across `r_inh ∈ {0.52, 0.82, 0.91, 1.00}`) and lower repeat recall than `watson` wiring.
