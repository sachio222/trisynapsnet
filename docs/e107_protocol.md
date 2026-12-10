# E107 Protocol: Smooth Recall Onset (Eliminating `t = 0` Step Burst), Potentiation Share-vs.-Strength Sweep (+5% to +15% Graded Check), and 40-Input Signed DG Controls

Pre-registered and committed to git **before** writing or running any E107 simulation script. Directly resolves all three blocking issues raised in the adversarial review of Paper 1 v2 (`089b1ec`).

All runs use five completely independent $N = 21{,}500$ networks (`net_seed` $0$--$4$) on $2{,}048$-assembly entorhinal inputs (`ColumnarInputs`), with inhibitory gains fitted on calibration list 0 (`background`) and frozen on held-out evaluation list 0 (`eval`).

---

## Part 1 — Biologically Faithful Smooth Cue Onset (`20 ms` Linear Ramp)

### Problem isolated from E106 traces
In E106 (`partC_traces_074`, `u = 0.07`, `single364_pp056`, lure, seed 0), turning external perforant and mossy drives on as an instantaneous step at `t = 0 ms` while `inh_T = inh_A = 0` (due to the 1-step `2 ms` feedback delay) caused `~4,008` thorny cells and `~950` athorny cells (`~23%` of CA3 against a `430`-cell target) to fire in the single `t = 0 ms` step. Feedback inhibition at `t = 2 ms` then silenced the network for several steps (`out_A = 0` from `t = 2 ms` onward, explaining why `s_A = 1.83` vs. `1.00` produced identical outputs).

### Fix (`smooth_ramp_20ms`)
During both study (`56 ms`) and recall (`150 ms`, spike counting over `[94, 150] ms`), all external inputs (perforant drive, bursting mossy excitation, single-spike mossy excitation, and mossy feedforward inhibition) are multiplied by a smooth linear onset ramp over `20 ms` (`10` steps of `2 ms`):
$$\alpha(k) = \min\!\left(1.0,\; \frac{(k + 1)\,\Delta t}{20\text{ ms}}\right), \qquad k = 0, 1, \dots$$
so cue drive rises smoothly from `0.10` at `t = 0 ms` to `1.00` at `t = 18 ms`, letting PV feedback inhibition track rising excitation continuously from `t = 2 ms` without an artificial zero-inhibition step burst.

### Runs (Part 1b — Shared vs. Segregated Inhibition & Saved `0–150 ms` Traces)
- `u = 0.07, R = 0.80`, `5 seeds (0..4)`, `LOAD = 128`, `150 ms`, `smooth_ramp_20ms`, calibration + frozen held-out list:
  1. `single364_pp056_inh183` (`s_A = 1.83`, `0.56×` athorny PP)
  2. `single364_pp056_inh100` (`s_A = 1.00`, `0.56×` athorny PP)
  3. `twolay_watson_pp056` (Watson segregated `w_AT = 0.183, w_TA = 0.105`, `0.56×` PP)
  4. `ablate364_pp056` (athorny silenced)
- Tested under BOTH `+74%` uniform potentiation and `control` (plateau-dependent, `p = 0.30, f = 0.0785, +78%`).
- Full `0–150 ms` per-step traces (`active_T, active_A, out_T, out_A, inh_T, inh_A`) saved for repeat, lure, and foil trials on all 5 seeds.

### Pre-registered Predictions (Part 1)
- **P1a (Elimination of `23%` onset burst):** Under `smooth_ramp_20ms`, peak total active cells (`active_T + active_A`) across `0–150 ms` on lure trials drops below `1,500` (`< 7%` of CA3, down from `~4,950` / `23%` under step onset) on `5/5` seeds, with `active_T(0 ms) + active_A(0 ms) < 200` on `5/5` seeds.
- **P1b (Survival test for pooled-inhibition insulation):** Honest binary discriminator:
  - If `ablate364_pp056 − single364_pp056_inh100` (held-out thorny lure preservation at `u = 0.07, +74%`) falls below `+0.05` under `smooth_ramp_20ms`, the prior shared-pool insulation penalty was an artifact of instantaneous step onset, and the insulation claim will be dropped from the manuscript.
  - Conversely, if `ablate364 − single364_pp056_inh100 ≥ +0.05` on `5/5` seeds under smooth onset (and `s_A = 1.00` diverges from `s_A = 1.83` once athorny cells fire in the presence of live inhibition), report the exact smooth-onset gap and traces.

---

## Part 2 — Share-Potentiated (`p`) vs. Strength Sweep & Graded Kobayashi–Poo (`+5/+10/+15%`) Under Smooth Onset

In the two-layer Watson circuit (`N = 21,500`, `LOAD = 128`, `150 ms`, `smooth_ramp_20ms`, `0.56×` athorny PP, `364 T / 66 A`), across `u ∈ {0.07, 0.19} × R ∈ {0.80, 0.67} × 5 seeds (0..4)` (calibration + frozen held-out list):
1. **Ensemble-share ladder (`p` sweep at fixed `+78%` strengthening, `f = 0.0785`):**
   - `p ∈ {0.30, 0.50, 0.70, 0.90, 1.00}` (potentiating `35.5%, 53.9%, 72.4%, 90.8%, 100.0%` of co-active pairs per pattern, with mean per-pattern strengthening `+27.7%, +42.1%, +56.4%, +70.8%, +78.0%`). Note `p = 0.30` is the exact `control` rule.
2. **Uniform strength ladder (including graded Kobayashi–Poo `+6–13%` and adult slice ceiling `23–29%`):**
   - `uniform ∈ {+5%, +10%, +15%, +20%, +35%, +50%, +74%}` on `100%` of co-active connected pairs.
   - Directly tests the graded reading of Kobayashi & Poo (2004) (`1.02–2.13% × 6 spikes = +6% to +13%` uniform) and compares equal-mean-strengthening points across share (`p`) vs. uniform (`100%` share).

### Pre-registered Predictions (Part 2)
- **P2a (Smooth-onset survival of uniform > plateau):** Under `smooth_ramp_20ms`, `+20%` uniform potentiation (mean `+20.0%`) still exceeds `p = 0.30` (`control`, mean `+27.7%`) on held-out repeat recall on `5/5` networks across all `4/4` `(u, R)` corners (`20/20` paired comparisons).
- **P2b (Graded Kobayashi–Poo `+5%` to `+15%` check):** Report plainly where graded uniform potentiation (`+5%, +10%, +15%`) crosses `control` (`p = 0.30`) and whether any graded setting in `+5%` to `+15%` reaches `0.81`; pre-registered expectation is that `+10%` to `+15%` uniform matches or beats `p = 0.30` (`+27.7%` mean), while all three (`+5%, +10%, +15%`) remain below `0.81` at `R = 0.80` and `R = 0.67` on `5/5` networks.
- **P2c (Share-vs.-strength curve):** At fixed `+78%` strengthening, held-out repeat recall rises monotonically across `p = 0.30 < 0.50 < 0.70 < 0.90 < 1.00`, crossing `0.81` at an intermediate potentiated cell share (`p ≈ 0.55–0.75` at `R = 0.80`), confirming that recall depends continuously on the share of the ensemble potentiated rather than requiring literally `100%` uniformity.

---

## Part 3 — Unconfounded 40-Input Signed DG Controls (Separating Sign from Sparsity and Weight Distribution)

At fixed `2,048`-assembly cortical input (`u ∈ {0.07, 0.19}`, `R = 0.80`, `5 seeds`, `600 ± 3` active granule cells), evaluate two new 40-input signed DG models alongside `StreamDG_600` (dense `~15,337` Xavier signed) and `DaleRandom40` (`40` random positive log-normal):
1. **`SignedRandom40_gauss`:** `40` random EC units per granule cell (exact same sparsity as `DaleRandom40`), zero-mean Gaussian weights `N(0, 1)` (per-cell L1 normalized), global saturating DG inhibition (`600` active GCs), global mossy fibers.
2. **`SignedRandom40_lognorm`:** `40` random EC units per granule cell, **exact same log-normal (`log-sd = 1.0`, per-cell L1 normalized) magnitudes as `DaleRandom40` multiplied by i.i.d. `±1` signs** — isolating **pure synaptic sign** at identical in-degree (`40`) and identical heavy-tailed weight magnitude distribution.

Record both **direct DG *Arc* overlaps** (`phi_rep_DG, phi_lure_DG, phi_foil_DG, dg_keep`) AND **downstream single-pool CA3 (`430` cells, `smooth_ramp_20ms`)** recall and lure preservation under both `+74%` uniform potentiation and `control` (comparing `StreamDG_600`, `SignedRandom40_gauss`, `SignedRandom40_lognorm`, `DaleRandom40`, and `Dale4x10_global`).

### Pre-registered Prediction (Part 3)
- **P3 (Isolating sign vs. sparsity in DG):** Compare `SignedRandom40_lognorm` against `StreamDG_600` (pure sparsity + distribution effect) and against `DaleRandom40` (pure synaptic-sign effect). Pre-registered expectation: `DaleRandom40` still raises both `phi_lure_DG` and `dg_keep` (and downstream CA3 lure preservation) substantially over `SignedRandom40_lognorm` on `5/5` seeds at both `u = 0.07` and `u = 0.19`, confirming that eliminating negative weights drives the overlap gain even when in-degree (`40`) and weight magnitudes are held identical. Report the exact fraction attributable to sparsity (`~15,337 → 40`) versus sign (`±lognorm → +lognorm`) plainly.
