# A perirhinal and an entorhinal stage bring drawing overlap into the recorded range only when shares are counted over a whole picture

The hippocampus model receives, as its entorhinal input, a vision network's code for each drawing. Two drawings of different characters share more of that code than lateral entorhinal cells that project to CA3 share between two environments. This file works backwards from the recorded overlap to the share of cells that two relay stages, built from recorded anatomy, would have to make active per drawing. It then sets that share beside the shares the recorded firing rates give.

The answer depends on the time window the shares are counted in. Over one theta cycle (125 ms), the recorded rates give layer II overlaps of 0.027 and 0.047, below the recorded 0.07 to 0.19. Over one 2 s picture, the time a drawing stays on screen in the task, they give 0.155 and 0.148, inside it. No in-degree that was tried changes either verdict.

## Terms used here

- **Overlap score.** E10's Arc similarity score, from Vazdarjanova and Guzowski 2004: (ratio − 1) / (1/p − 1), where ratio is the mean number of cells two patterns share over the number chance would give, and p is the active share. It is 0 for independent patterns and 1 for identical ones. When both patterns have the same share it equals the phi coefficient. It also equals the score Maurer and colleagues (2017) compute, (P(both) − pA·pB) / (min(pA, pB) − pA·pB), when pA = pB.
- **Recorded overlap, 0.07 to 0.19.** Arc catFISH, a method that tags cells active in each of two 5-minute epochs, applied to rat lateral entorhinal (LEC) layer II cells back-labelled from CA3, in two different environments. The range comes from Maurer and colleagues 2017 and Cooper and colleagues 2022, read from bars (E10 protocol, entorhinal overlap item). The text of Maurer and colleagues 2017 (Front Syst Neurosci 11:49) states that CA3 and CA3-projecting LEC scores "cluster between 0 and 0.1". All rat LEC layer II cells overlap more, 0.31 to 0.36. Human entorhinal units shown 100 photographs give 0.04 to 0.07 (Reber 2019 data, recomputed in E10).
- **Vision code.** 20,449 units, 6.2% positive per drawing, overlap score 0.373 between drawings (background seed 410, lists 0 and 1). A unit counts as active when its value is positive, as E10's perforant path counts it.
- **A relay stage** (`trisynapsnet/model/entorhinal.py`). Each cell receives k_in distinct inputs drawn at random from the stage before. Its excitation is its count of active inputs. In each drawing, the share p of cells with the most active inputs fire; cells with equal counts are ordered by a fixed random rank that never outweighs one input.

## Anatomy that sets the chain

- In monkeys area TE, the last visual area, does not project to entorhinal cortex directly in the tracing Suzuki and Amaral (1994b, J Neurosci 14:1856) report. Saleem and Tanaka (1996) found sparse terminals in lateral area 28 from ventral anterior TE. The main route runs TE → perirhinal cortex → entorhinal cortex. Most of the perirhinal projection leaves from perirhinal layer III and ends in entorhinal layers I, II and superficial III.
- In rats perirhinal input reaches all main principal cell types of LEC layer II (Doan and colleagues 2019, Cell Rep 29:617; electrical stimulation, 54 of 73 responding cells presumed monosynaptic).
- So the model gets two stages, vision code (TE) → perirhinal stage → layer II stage, and layer II feeds DG and CA3. CA1 keeps the vision code, because CA1 gets its entorhinal input from layer III.

## Inhibition, and why it cannot set the share here

Fan cells, the LEC layer II cells that project to the dentate gyrus and CA3, rarely excite one another: 1 of 215 pairs were connected monosynaptically. They inhibit one another through interneurons:

| Connection (rat and mouse slices, 35 °C) | Found / tested |
|---|---|
| fast-spiking interneuron to fan cell | 17 / 28 |
| fan cell to fast-spiking interneuron | 5 / 26 |
| non-fast-spiking interneuron to fan cell | 6 / 21 |
| fan cell to non-fast-spiking interneuron | 1 / 18 |

Light-driven reelin-positive cells gave disynaptic inhibitory currents in 19 of 32 fan cells (Nilssen and colleagues 2018, J Neurosci 38:9712). This is feedback inhibition, which caps the activity of each event. That is why each stage holds every drawing at a share p rather than using one fixed threshold. A fixed threshold also fails a basic check (`e12_backward_solve.json`, "one level" rows): at 400 or more inputs per cell, lures, which have fewer active inputs, drive almost no cells.

The share cannot be computed from these recordings. That would need the size of one perirhinal input onto a fan cell, the distance from rest to threshold, and the number of interneurons that contact one fan cell. None of the sources read gives them (`results/source_data/e12_sources.json`, "not_found"). The share is therefore an unmeasured value. It is run at the ends that recorded firing rates give.

## The per-event share: source, denominator and window

| Stage | Rate (median of each cell's mean rate) | One theta cycle, rate × 0.125 s | One 2 s picture, 1 − exp(−rate × 2 s) |
|---|---|---|---|
| perirhinal | 0.27 Hz (67 units) | 3.375% | 41.7% |
| LEC, low-rate half | 0.22 Hz | 2.75% | 35.6% |
| LEC, all cells | 0.6 Hz (127 units) | 7.5% | 69.9% |

- **Source.** Deshmukh, Johnson and Knierim 2012 (Hippocampus, doi 10.1002/hipo.22046), rat tetrodes, foraging in a box with objects (`ec_in_vivo.json`).
- **Denominator.** Recorded units only. Silent cells are never recorded, so these shares are upper bounds. The LEC sample mixes superficial and deep layers, so it is not fan cells alone.
- **Windows.** The cycle column assumes at most one spike per cell per cycle at 8 Hz theta (Latuske and colleagues 2015). The picture column assumes Poisson spiking at the median rate for the 2 s a drawing is shown.
- **Perirhinal stage.** It has only one rate, so it has no second end. It takes the same window as layer II.
- **Choice of window.** E10 compared entorhinal shares per theta cycle. E10's study window also "stands for one 2 s picture" (E10 protocol, departures), so both windows have a stated basis, and both are declared below.

**Independence of the check.** The shares come from tetrode firing rates (Deshmukh 2012), and the recorded overlap comes from Arc labelling in other rats, other studies and other cells (Maurer 2017, Cooper 2022). Neither number was fitted to the other, so the overlap check is independent of the share. Two weaker cross-checks are also reported, the human entorhinal 0.04 to 0.07 and Maurer's text range of 0 to 0.1. There is also a selectivity cross-check: lateral entorhinal units each responded to 3 of 6 odours on average in a 3 s window (Xu and Wilson 2012, 42 units, anaesthetised mice), and 51% of superficial LEC cells (56 of 110) responded to a conditioned stimulus in at least one block (Pilkiw and colleagues 2017, Tables 3 and 4). These counts set the share of stimuli that drive a cell beside the model's share of drawings that drive a cell. The window and denominator differ from the model's, and the model sets its share, so this check is not independent. It is reported only as a consistency check.

## One stage straight from the vision code

`scripts/e12_backward_solve.py`, `e12_backward_solve.json`; 4,000 cells.

| Share p per drawing | k_in 25 | 100 | 400 | 1,600 |
|---|---|---|---|---|
| 50% | 0.264 | 0.243 | 0.247 | 0.244 |
| 20% | 0.239 | 0.217 | 0.218 | 0.211 |
| 7.5% | 0.187 | 0.169 | 0.165 | 0.157 |
| 2.75% | 0.140 | 0.126 | 0.116 | 0.108 |
| 1% | 0.118 | 0.093 | 0.082 | 0.071 |

At either recorded cycle share one stage lands inside 0.07 to 0.19 at every in-degree. But this stage takes TE input directly, which the tracing above contradicts, so it is not run.

## Two stages: perirhinal, then layer II

`scripts/e12_two_stage_solve.py`, `e12_two_stage_solve.json`. Both stages have 20,449 cells, E10's entorhinal unit count, and 710 inputs per cell. The in-degree is borrowed, with no recorded value: it is E10's perforant share, 3.47% of the units, which E11 also used for its perirhinal cells.

| Window | Perirhinal share | Perirhinal overlap | Layer II share | Layer II overlap | Closer-lure overlap C1 / C5 | Inside 0.07 to 0.19 |
|---|---|---|---|---|---|---|
| cycle | 3.375% | 0.123 | 2.75% (low end) | 0.027 | 0.082 / 0.045 | no, below |
| cycle | 3.375% | 0.123 | 7.5% (high end) | 0.047 | 0.126 / 0.075 | no, below |
| picture | 41.7% | 0.248 | 35.6% (low end) | 0.155 | 0.297 / 0.218 | yes |
| picture | 41.7% | 0.248 | 69.9% (high end) | 0.148 | 0.286 / 0.207 | yes |

Each stage lowers the overlap: a sparse stage built from random inputs keeps less of the structure two drawings share. With cycle shares the perirhinal stage alone is inside the range (0.123), and layer II takes it below. In the cycle window, layer II reaches 0.07 only at a share of 20% or more, and at 710 inputs it never passes 0.084 at any share. So 20% is the share this window would need, against 2.75% to 7.5% recorded. With picture shares the perirhinal stage stays above the range (0.248), and layer II brings it inside.

## Level against signal

The share sets the level: how many cells fire. The overlap is the signal: whether two drawings recruit the same cells beyond chance. Here the overlap follows the share and the number of stages, and hardly the in-degree:

- At picture shares, layer II overlap is 0.169 to 0.171 at 25 inputs per cell, 0.148 to 0.155 at 710 and 0.148 to 0.153 at 1,600.
- At cycle shares, it is 0.059 to 0.103 at 25 inputs, 0.027 to 0.047 at 710 and 0.025 to 0.044 at 1,600.

So the borrowed in-degree does not decide either verdict. The window does.

Closer lures are distorted copies of a studied drawing at five levels, C1 the most similar. Both windows keep each lure's overlap with its source above the overlap between different drawings, about twice as high at C1, so lure discrimination keeps a signal to read. At picture shares, layer II gives a C1 lure 0.29 against 0.15 for different drawings. The vision code gave 0.70 against 0.37.

## What this says for the protocol

- The cycle-window ends lie outside the recorded range at both ends, by this solve. The protocol's probe repeats that reading on its own list, and under its stop rule those ends are not scored.
- The picture-window ends give 0.148 to 0.155, inside the range and above the human 0.04 to 0.07. This overlap is a result of the recorded shares; it was not chosen to hit the range.
- At those ends, layer II is 36% to 70% active per drawing. E10's entorhinal code was 6.2% active. A CA3 cell then receives 253 to 496 active inputs out of 710, against 44 in E10, so the clipped perforant synapses will fill much sooner within a list. The protocol predicts what that does to recall without dentate input.
- The familiarity module of E11c needed its input to overlap by about 0.09 to 0.16. Layer II at picture shares is 0.148 to 0.155. The E11c band was measured on a permuted vision code at 6.2% active, not on a binary code at 36% to 70% active, so whether it carries over is a prediction, not a result.

<!-- window solve: begin -->

## After the first scored lists: drive per event, perforant saturation, level against signal

Built by `scripts/e12_window_solve.py` from result files already written; no model run. Added 2026-11-24, after the background runs and the picture_lo evaluation run, while the other runs went on.

### 1. One study event receives a whole picture's union

The model hands DG and CA3 one layer II pattern per drawing and stores it in one study window, a theta half-cycle (E10's `STUDY_WINDOW_MS`). At the picture ends that pattern is every cell active at any time in 2 s, so one event carries the union of about 16 theta cycles.

| Input | Share active | Active inputs per CA3 cell (of 710) |
|---|---|---|
| vision (E10) | 6.20% | 44 |
| cycle_lo | 2.75% | 20 |
| cycle_hi | 7.50% | 53 |
| picture_lo | 35.60% | 253 |
| picture_hi | 69.88% | 496 |

At picture_lo an event carries 12.9 times the cycle_lo share, and at picture_hi 9.3 times the cycle_hi share. The share that matches Arc's window is not the share one event delivers.

### 2. Perforant saturation

Clipped synapses switch once and stay on. If each of 128 drawings has presynaptic share a, stored share c = 68/3400 = 2% and potentiation probability f = 0.30 + 0.70 × 0.0785 = 0.355 per pair (plateau share 0.30 at f 1, other stored cells at E10's 0.0785), the share potentiated is 1 − (1 − a c f)^128.

| Input | a | Measured share potentiated per list (background lists) | Arithmetic |
|---|---|---|---|
| E10 | 0.062 | 0.041 | 0.055 |
| picture_lo | 0.356 | 0.174 | 0.277 |
| picture_hi | 0.699 | 0.096 | 0.471 |

The arithmetic overstates the measured shares (0.055 against 0.041 for E10), and it does not predict that picture_hi potentiates fewer synapses than picture_lo. So the clipped-synapse count does not by itself explain the measured shares. Solved with the same arithmetic, the input share that keeps the share potentiated at E10's measured level is 4.6%. E10's own 6.2% input gave that level. Both lie inside the per-cycle range from Deshmukh's rates (2.75% to 7.5%) and far below the per-picture shares (35.6% and 69.9%).

### 3. Level against signal (closer lures, hippocampus alone)

| Input | p(similar \| lure) | p(similar \| foil) | LDI | REC | R1 lure − foil, d' | AUC lure > foil |
|---|---|---|---|---|---|---|
| E10 | 0.584 | 0.247 | 0.336 | 0.753 | 0.942 | 0.743 |
| picture_lo | 0.394 | 0.287 | 0.106 | 0.785 | 0.339 | 0.591 |

picture_lo: LDI falls by 0.230. A rise in p(similar | foil) gives 0.040 of that, which is level; a fall in p(similar | lure) gives 0.190. The signal, R1's separation of lures from foils, goes from d' 0.94 (AUC 0.743) in E10 to d' 0.34 (AUC 0.591).

### 4. Why picture_hi cannot meet both young-adult targets

The R1 thresholds must call 81.2% of repeats old and 82.0% of foils new. That needs the 18.8th percentile of repeats' R1 to lie above the 82nd percentile of foils'.

| Background R1 | 18.8th percentile of repeats | 82nd percentile of foils | AUC repeat > foil |
|---|---|---|---|
| e10 | 0.914 | 0.640 | 0.999 |
| picture_lo | 0.752 | 0.608 | 0.990 |
| picture_hi | 0.496 | 0.604 | 0.651 |

At picture_hi the repeats' 18.8th percentile (0.496) lies below the foils' 82nd (0.604). No pair of thresholds gives both rates.

<!-- window solve: end -->
