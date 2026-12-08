# E91 protocol: CA3 recall dynamics at human input count with drive-determined granule bursting and a settled viewing window

Written 2026-12-07, before any E91 run. Check of two structural mismatches in the CA3 recall dynamics of E85 to E88, on the same 21,500-cell Watson-wiring harness (`scripts/e82_inhibition.py`, `s = 1.83`, mossy at recall × 1).

## 1. Arithmetic behind the two mismatches

### Mismatch A: 9.5× study-versus-recall join-threshold asymmetry and 56 ms truncation

Solving the exact single-cell ODE of `foundations.step_dynamics` (`dt = 2 ms`, `tau_m = 50 ms`, `tau_e = 8.7 ms`, `K = 10` at study and `12` at recall, `tau_w = 84.93 ms`, `beta = 206.84 / rheobase`) for the net input multiple $j = (E - I)/\theta$ required to emit `SPIKES_TO_JOIN = 1.0` spike:

| Phase and window | Thorny onset burst | Adaptation | Exact $j = (E - I)/\theta$ |
|---|---|---|---|
| Study (56 ms, `ACH` on) | 99.75 Hz for 24.8 ms | off | **1.90** |
| Recall (E85–E88: 56 ms, `ACH` off) | 0 Hz | on | **17.95** |
| Recall (150 ms viewing window, `ACH` off) | 0 Hz | on | **3.11** |
| Recall (56 ms, active-task `ACH` on) | 99.75 Hz for 24.8 ms | off | **1.90** |

`e82_inhibition.join_multiple` omitted both the 50 ms membrane rise and spike-frequency adaptation, estimating $j_T = 4.43$ against the actual $17.95$. Because rheobase has log-sd 0.727 (Linaro, Levy and Hunt 2022), $j_{\text{rec}} = 17.95$ makes high-rheobase stored cells unreachable at recall while favouring low-rheobase unstored cells (reproducing E75's geometric mean rheobase of 0.54–0.58×). Moreover, counting spikes from `t = 0` inside a 56 ms window (`~1.1 tau_m`) locks early feedforward winners into `joined` before recurrent feedback settles and cuts off recurrently recruited memory cells before they can accumulate 1.0 spike.

Recorded basis: a human MST picture viewing lasts ~2 s (~16 theta cycles, ledger 9.3), not one 56 ms half-cycle; hippocampal acetylcholine remains elevated during retrieval cues as much as during novelty (Acquas, Wilson and Fibiger 1996; Teles-Grilo Ruivo and colleagues 2017; `docs/sources/ca3_excitability_in_vivo.md`), and learning halves the CA3 slow AHP for hours to days (Thompson, Moyer and Disterhoft 1996).

### Mismatch B: uncorrelated granule-cell burst coin flip

`foundations.granule_bursts` draws an independent random `p = 0.65` mask per granule cell for `phase="study"` and `phase="test"`, switching each active mossy synapse between `× 1.0` and `× 3.12` facilitation. With only ~5.6 active mossy inputs per CA3 cell (`280 × 0.02`), redrawing bursts at random drops mossy-drive correlation on an exact copy (zero EC noise, zero DG noise) from `1.000` to `0.858`, and drops top-2% CA3 overlap from `1.000` to `0.544` (matching E87's `0.584` exact-copy `no_recurrent` overlap).

Replacing the independent coin flip with **drive-determined bursting**—the top 65% most strongly driven active granule cells burst and the bottom 35% fire single spikes—keeps the exact recorded burst share of Pernía-Andrade and Jonas (2014) (65% ± 22%) with zero free parameters.

## 2. Arms tested

Harness: `scripts/e91_ca3_dynamics.py`, built on `e82_inhibition.py` (21,500 CA3 cells, Watson 2025 wiring, `s = 1.83`, mossy at recall × 1, silent start, recall gain bisected so 2% join), at both `u = 0.07` and `u = 0.19` (`T = 0.68`), both `control` (model strengthening rule, `d' ≈ 4.5`) and `0.74` (in vivo strengthening, `d' ≈ 8.5`), and both `R = 1.0` (exact copies, E86) and `R = 0.80` (variable repeats, E88):

1. `burst_only`: drive-determined 65% granule bursting; 56 ms recall window unchanged.
2. `burst_win150`: drive-determined 65% granule bursting + 150 ms viewing window (`n_steps = 75`), reading `spikes >= 1.0` over the settled final 56 ms (`count_from = 47`, i.e. 94 to 150 ms). Cell physiology (no thorny burst, adaptation on) unchanged.
3. `burst_ach_rec`: drive-determined 65% granule bursting + active-task excitability kept at recall (thorny burst 99.75 Hz, adaptation off, 56 ms window; synaptic recall factors unchanged).

## 3. Predictions (written before any run)

1. **P1 (`burst_only`, `R = 1.0`):** Removing the random burst redraw lifts exact-copy overlap by +0.12 to +0.25 at `control` (from E86's `0.669 / 0.652` to `0.79–0.92`) and to `0.94–1.00` at `T = 0.74` (over E86's `0.877 / 0.850`).
2. **P2 (`burst_win150` and `burst_ach_rec`, `R = 1.0`):** Under the model's own strengthening rule (`control`, `d' ≈ 4.5`), exact-copy overlap reaches `≥ 0.88` at both overlap levels (above the recorded 0.81 without needing grade-C `T = 0.74`).
3. **P3 (`R = 0.80`, with unchanged `StreamDG`):** Because `StreamDG` still has exponent `k_DG ≈ 2.3`, E91's CA3 fixes lift `R = 0.80` repeat overlap over E88's `0.439 / 0.450` (`T = 0.74`) and `0.331 / 0.351` (`control`) by +0.12 to +0.35, while CA3 lure keep ratio stays below `0.72` (isolating DG's exponent for E92).
4. **P4 (Stability):** In `burst_only` and `burst_win150`, foil best overlap stays `≤ 0.15` and athorny share `≤ 0.05`. In `burst_ach_rec`, foil overlap is flagged as a watchpoint (`≤ 0.20`).
