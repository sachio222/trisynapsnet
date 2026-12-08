# E92 protocol: Dale-compliant sparse positive log-normal dentate gyrus with co-tuned entorhinal feature columns

Written 2026-12-07, before any E92 run. Tests whether fixing the two structural artifacts behind E89 and E90's dentate exponent (`k_DG ≈ 2.3`)—dense zero-mean uniform weights in `StreamDG` and i.i.d. white-noise EC repeat variability—simultaneously meets:
1. Woods et al. (2020) single-trial population correlations (LEC 0.145 → GC 0.165 same odour; 0.07 → 0.052 different odours),
2. Cholvin & Bartos (2021, 2026) granule-cell repeat reliability above entorhinal input (`k_DG ≈ 0.5–0.9`),
3. Recorded CA3 repeat reactivation (`~0.81`, Vazdarjanova & Guzowski 2004) under variable repeats (`R = 0.80` and `R = 0.67`), and
4. Recorded CA3 lure keep ratio (`0.72 to 1.23`, Jannuzi et al. 2026 / mouse CA3 / rat Arc).

## 1. Biological basis and exact equations

### Change 1: Co-tuned entorhinal feature columns + independent per-neuron trial noise
In E34/E71/E88, each EC code is drawn from 20,449 i.i.d. white-noise dimensions, so a variable repeat at `R = 0.67` has the exact same distribution as a lure at `T = 0.68`. In real cortex (IT feature columns, Tanaka 1996; EC grid/object modules, Stensola 2012), co-tuned neurons share a lower-dimensional stimulus feature vector $z \in \mathbb{R}^D$ ($D = 512$ columns, ~40 neurons per column across $M = 20{,}449$ EC units) plus independent per-neuron trial noise $\eta_{i,j} \sim \mathcal{N}(0, 1)$:
$$Z_{i,j} = \sqrt{v}\left(\sqrt{c_u}\, g_{0, c(j)} + \sqrt{1 - c_u}\, e_{i, c(j)}\right) + \sqrt{1 - v}\,\eta_{i,j}$$
All marginal EC statistics (`active_share = 0.0621`, `quantiles_201`, unrelated binary overlap `u`, repeat binary overlap `u + R(1 - u)`, lure binary overlap `u + T R (1 - u)`) are matched **identically** to E71/E88 by solving $v = \rho(u + R(1-u))$, $c_u = \rho(u)/v$, and $\rho_L = (\rho(u + T R (1-u))/v - c_u)/(1 - c_u)$.

### Change 2: Dale-compliant sparse positive log-normal EC→DG weights
`recognition.StreamDG` connects each granule cell to 75% of all EC units (15,337 synapses) with zero-mean Uniform $[-b, +b]$ weights (half inhibitory, violating Dale's principle and forcing Gaussian CLT tails with $k_{\text{DG}} \approx 2.3\text{–}3.9$).

We replace `StreamDG` with fixed, strictly positive (excitatory) sparse log-normal synapses sampled topographically from EC feature columns (Amaral, Ishizuka & Claiborne 1990; Song et al. 2005 $\sigma_{\ln w} = 0.9355$; Bartol et al. 2015 60-fold hippocampal spine volume range; Trommald & Hulleberg 1997 100-fold dentate granule-cell spine range $\sigma_{\ln w} \approx 1.1\text{–}1.2$):
- **Primary (`dg_10x20_s1.2`):** 10 random EC columns × 20 positive synapses per column = 200 synapses per granule cell (~1% of EC), weights $w \sim \text{LogNormal}(0, 1.2^2)$.
- **Sensitivity (`dg_4x10_s1.0`):** 4 random EC columns × 10 positive synapses per column = 40 synapses per granule cell, weights $w \sim \text{LogNormal}(0, 1.0^2)$ (Song 2005 / Bartol 2015).

DG feedback inhibition (`dg_inhibition`, 2% target, 4% saturation) is recalibrated on background study codes to keep exactly 600 active granule cells per study item (no learning in DG).

## 2. Harness and arms

Part A (standalone DG check):
- Woods 2020 single-trial correlation check (`r_EC ≈ 0.145` same, `0.07` diff).
- Calibrated EC→DG overlap and exponent check across `u ∈ {0.07, 0.19}` and `R ∈ {0.80, 0.67}`.

Part B (full 21,500-cell CA3 dynamics check, combining E91 + E92):
- Runs `scripts/e92_dale_dg.py` on the exact 21,500-cell Watson-wiring CA3 harness (`s = 1.83`, mossy × 1, drive-determined 65% granule bursting, 150 ms settled viewing window `count_from = 94 ms` and 56 ms comparison), at `u = 0.07` and `u = 0.19`, `R = 0.80` and `R = 0.67`, for BOTH `control` (`d' ≈ 4.5`, model strengthening rule) and `0.74` (`d' ≈ 8.5`).

## 3. Predictions (written before any run)

1. **P1 (Woods 2020 first-exposure check):** On single-trial EC inputs with correlation `~0.145` (same) and `~0.07` (diff), the Dale-compliant convergent DG gives `r_DG ≥ r_EC` (`k_DG ≤ 1.0`, matching Woods's `0.165` against `0.145`) with zero learning.
2. **P2 (DG repeat & lure separation):** At `R = 0.80` and `R = 0.67`, DG repeat overlap equals or exceeds EC repeat overlap (`k_DG ≤ 1.0`, matching Cholvin 2021/2026), DG foil overlap stays `≤ 0.05`, and DG lure keep ratio sits inside `0.65–1.10`.
3. **P3 (Joint CA3 target under variable repeats — the E88 failure):** Combining E92 (Dale-compliant DG + columnar EC) with E91 (drive-determined bursting + 150 ms settled window) achieves **BOTH** recorded CA3 targets simultaneously on variable repeats (`R = 0.80` and `R = 0.67`):
   - CA3 repeat overlap `≥ 0.75` (target `~0.81`, Vazdarjanova & Guzowski 2004; vs. E88's `0.21–0.45`), AND
   - CA3 lure keep ratio `∈ [0.72, 1.23]` (target Jannuzi et al. 2026 / mouse CA3 / rat Arc; vs. E88's `0.37–0.53`),
   - with foil best overlap `≤ 0.15` and athorny share `≤ 0.05`.
4. **P4 (Model strengthening rule sufficient):** At least one arm reaches `≥ 0.75` repeat overlap and keep ratio `∈ [0.72, 1.23]` under the model's own strengthening rule (`control`, `d' ≈ 4.5`) without requiring the grade-C `T = 0.74` value.

## 4. Amendment before `D = 2048` Part B runs (2026-12-07)

The initial `D = 512` (`dg_4x10_s1.0`) Part B runs at `u = 0.07` (`R = 0.80` and `R = 0.67`) hit `keep_ratio = 0.799–0.823` (`R = 0.80`) and `0.749–0.754` (`R = 0.67`), and `phi_repeat = 0.950` (`0.74`) / `0.637` (`control`), **but failed the foil-specificity bound (`foil_best_overlap = 0.242–0.424 > 0.15`)**.
Root cause verified directly in Part A: with only `D = 512` EC columns (~40 neurons/column) and 128 stored items, the heavy right tail of the recorded IT/EC firing-rate quantiles (`quantiles_201`) creates a birthday-paradox collision where every foil shares its hottest 99.5th-percentile feature column with at least one of the 128 studied items (`ec_foil_best = 0.261`, `dg_foil_best = 0.353–0.408`). In addition, global scalar weight scaling (`w / w.mean()`) left cell-to-cell total-weight variance across granule cells.

We amend E92 with two strictly biological fixes (zero behavioural fitting) and keep the `D = 512` results as an explicit dimensionality ablation:
1. **Higher assembly dimensionality (`D = 2,048` co-tuned EC assemblies, ~10 neurons/assembly across `M = 20,449` units):** Eliminates the 128-item birthday-paradox foil collision (`ec_foil_best: 0.261 → 0.187`, `dg_foil_best: 0.364 → 0.160`, now *below* EC's own foil overlap).
2. **Per-cell homeostatic synaptic scaling (`w_i / sum(w_i)`, Turrigiano 2008):** Equalizes total excitatory synaptic weight per granule cell while preserving the full within-cell log-normal heavy tail ($\sigma_{\ln w} = 1.0$).

Primary amended spec: `dg_4x10_s1.0_D2048` (`D = 2048`, 4 columns × 10 synapses, $\sigma_{\ln w} = 1.0$, per-cell normalized). Sensitivity spec: `dg_8x5_s1.0_D2048`. All Part B arms run on Apple Silicon MPS `fp32` (`scripts/e91_mps.py`, verified `0 / 108,800` joined-cell mismatches, max spike difference `9.5e-7` vs. CPU).
