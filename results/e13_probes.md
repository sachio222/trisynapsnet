# No measured CA3 part at either end of its range raises the lure signal on the probe list

Built by `scripts/e13_probe.py` (runner `scripts/run_e13_probe.sh`) and `scripts/e13_probe_table.py`; merged values in `results/e13_probes.json`. Protocol: `docs/e13_protocol.md`, items 9 to 15 and additions 1 and 2.

Each probe is E10's `cand_p0.30` with one part changed to a source-stated end, on background seed 9, list 0 with closer lures (a list no gain or score uses), intact arm. CA3's study and recall gains are set again on background seed 0, list 0, for every probe; `base_e10gains` keeps E10's own gains. Three measures of R1, the cosine between the code CA1 returns and the test drawing's code:

- **M2**, closer lures above foils in lure sd. People's rates imply 1.69; a probe goes on only at 1.39 or more.
- **M3**, repeats above foils in foil sd. People 2.83; a probe must keep 80% of the baseline's.
- **M4**, repeats above closer lures in lure sd. People 1.13; a probe needs 0.83 or more.

## Probes

| Part | End run | Source of the end | CA3 cells at recall (repeats) | Completion, median repeat | Completion, C1 | M2 | M3 | M4 |
|---|---|---|---|---|---|---|---|---|
| none (E10's gains) | none | none | 67.5 | 0.545 | 0.308 | 0.79 | 4.01 | 2.52 |
| none (gains set again) | none | none | 63.4 | 0.554 | 0.299 | 0.76 | 3.97 | 2.48 |
| recurrent unitary weight | × 0.48 (0.27 mV) | Guzman and colleagues 2016, about 34 °C | 62.3 | 0.528 | 0.290 | 0.77 | 3.87 | 2.42 |
| | × 1.55 (0.87 mV) | Watson and colleagues 2025, mouse | 63.5 | 0.559 | 0.308 | 0.75 | 3.93 | 2.53 |
| recurrent connection probability | × 1.60 (1.47%) | Watson and colleagues 2025, corrected | 64.1 | 0.566 | 0.313 | 0.75 | 3.98 | 2.49 |
| connection rates by type | Watson, Vargas-Barroso and Jonas 2025 | E10 change 6 | 63.4 | 0.554 | 0.299 | 0.76 | 3.97 | 2.48 |
| recurrent potentiation | × 1.55 | Debanne and colleagues 1998 | 63.2 | 0.543 | 0.294 | 0.76 | 4.00 | 2.46 |
| | × 3.19 | Debanne and colleagues 1998 | 64.9 | 0.585 | 0.338 | 0.74 | 3.87 | 2.55 |
| plateau share (one-shot size) | 0.05 | Li and colleagues 2024 and others (E10 change 27) | 62.3 | 0.500 | 0.278 | 0.77 | 3.86 | 2.45 |
| | 0.09 | same | 62.8 | 0.519 | 0.283 | 0.79 | 3.95 | 2.46 |
| | 1, a bound | every stored cell potentiates every eligible input | 65.4 | 0.634 | 0.339 | 0.77 | 4.05 | 2.45 |
| perforant potentiation | × 1.321 | McMahon and Barrionuevo 2002 | 62.4 | 0.534 | 0.291 | 0.79 | 4.00 | 2.43 |
| feedback inhibition onto athorny cells | half | Zheng and colleagues 2026 counts | 63.4 | 0.554 | 0.299 | 0.76 | 3.97 | 2.48 |
| | twice | same | 63.4 | 0.554 | 0.299 | 0.76 | 3.97 | 2.48 |
| feedback inhibition at recall | study gain / 0.86 | Humphries 2023 | 105.9 | 0.424 | 0.257 | 0.73 | 3.90 | 2.56 |
| encoding state at recall | E10's cholinergic factors at recall too | E10 `ach_recall` range | 68.5 | 0.549 | 0.319 | 0.81 | 4.05 | 2.41 |
| CA3 threshold spread | log-sd 0.558 and 0.421 | spread from standard deviations instead of interquartile ranges (E10 `spread_watson`) | 63.9 | 0.580 | 0.306 | 0.77 | 4.00 | 2.46 |
| mossy drive at recall | × 0.4 | Madroñal and colleagues 2016, Npy1r agonist | 53.6 | 0.431 | 0.244 | 0.57 | 3.62 | 2.74 |
| | × 0.2 | Madroñal and colleagues 2016, 8-OH-DPAT | 36.5 | 0.259 | 0.170 | 0.39 | 3.02 | 2.74 |

No probe meets the stop rule of item 14. Apart from the mossy drive, no part moves M2 by 0.10 or more at either end: the changes run from −0.04 to +0.04. Halving or doubling the feedback inhibition onto athorny cells and the connection rates by type change nothing, because no athorny cell is active at recall in this model. The mossy drive is the one part that moves M2, and it moves it down: cutting the dentate drive at recall to the recorded 40% or 20% lowers M2 to 0.57 and 0.39 and lowers completion of repeats as well as lures.

## Needed value against recorded range

| Part | Needed for M2 1.39 | Recorded or declared range | Verdict |
|---|---|---|---|
| recurrent weight and connection probability | none: M2 0.77 at × 0.48, 0.75 at × 1.55, 0.75 at × 1.60 connections | × 0.48 to × 1.55 weight; × 1 to × 1.60 connections | flat across the range; not the cause |
| recurrent potentiation | none: 0.76 at × 1.55, 0.74 at × 3.19 | × 1.55 to × 3.19 | not the cause |
| one-shot size (plateau share) | none: 0.77 even at p = 1 | 0.05 to 0.09 recorded (E10 uses 0.30) | ruled out at its bound |
| feedback inhibition | none: 0.73 to 0.76 | athorny × 0.5 to × 2; recall gain / 0.86 | not the cause |
| encoding state at recall | none: 0.81 | E10's declared range | not the cause |
| threshold spread | none: 0.77 | log-sd 0.73 and 0.81 against 0.56 and 0.42 | not the cause |
| mossy drive at recall | about × 3.0 of the study drive, by a straight line through × 0.4 and × 1 (0.317 lure sd per unit); not run | × 0.2 and × 0.4 recorded with retrieval intact (Madroñal and colleagues 2016); granule cells less active in a novel than a familiar context (Hainmueller and Bartos 2018, direction only) | the needed value lies above every recorded value; no source gives a dentate drive at retrieval three times that at encoding |

**Combined probe (item 11).** Item 14 leaves out every part whose two ends move M2 by less than 0.10, which is every part except the mossy drive, and the mossy drive's recorded ends lower M2. So the combined probe has no member and was not run. Added together, the small rises of the ends that raised M2 at all (encoding state at recall +0.04, plateau share 0.09 +0.02, perforant potentiation +0.02, recurrent weight × 0.48 and threshold spread +0.01 or less) come to about +0.10, which would give M2 near 0.86, below 1.39. By item 15 the few-seed check and the full seeds were not run.

## Why the parts barely matter

E10's scored arms show the same thing on evaluation lists (`results/e13_arm_signal.json`, `scripts/e13_arm_signal.py`): M2 is 0.87 intact and 0.85 with recurrent input removed. Over closer lures R1 follows CA3 completion closely (r 0.79), so the lure signal does pass through CA3, but CA3's final state follows its feedforward drive. An exact repeat, with identical dentate and perforant input, returns only 0.545 of its stored pattern, and the cells it loses are not restored by stronger, denser or more plastic recurrent synapses within the recorded ranges. With CA3 removed, so that CA1 is driven by its direct entorhinal input alone, M2 rises to 1.46 and M4 falls to 1.90, while M3 stays at 3.75.
