# E12 protocol: a perirhinal and an entorhinal layer II stage between the vision code and the hippocampus

Written on 2026-11-24, before any E12 run. The diagnostics that came before it are in `results/e12_backward_solve.md`; they used background seed 410 and no scored lists.

E10's hippocampus and E11b's perirhinal familiarity module both receive a vision network's code as their entorhinal input. Different drawings share more of that code (an overlap score of 0.373) than recorded lateral entorhinal cells that project to CA3 share between environments (0.07 to 0.19). In E11c the overlap had to be lowered by permuting the code before familiarity could produce people's false "old" answers to lures. E12 replaces that permutation with two relay stages built from recorded anatomy: a perirhinal stage and a lateral entorhinal layer II stage. Their overlap becomes a check, never a setting. The hippocampus and the module are then scored against people on the mnemonic similarity task.

## Terms

- **Mnemonic similarity task (MST).** People study pictures and then answer "old", "similar" or "new" to repeats, lures (similar pictures) and foils (new pictures). REC = p(old | repeat) − p(old | foil). LDI = p(similar | lure) − p(similar | foil). Young adults score REC 0.786 and LDI 0.360, and call 40.3% of lures old (Stark and colleagues 2013, Table 2).
- **Overlap score.** E10's Arc similarity score: 0 for independent patterns, 1 for identical ones (definition in `results/e12_backward_solve.md`).
- **Relay stage.** `trisynapsnet.model.entorhinal.Stage`: random distinct inputs per cell, a count of active inputs, and in each drawing the share p of cells with the most active inputs fire.
- **Closer lures C1 to C5.** Distorted copies of a studied drawing at five levels, C1 the most similar (E8b). **Other-drawer lures** are other drawings of the studied character.

## The model

1. **Chain.** Vision code (the stand-in for area TE) → perirhinal stage → layer II stage. Layer II feeds DG (its fixed random weights, E8b) and CA3's perforant path. In monkeys TE reaches entorhinal cortex mainly through perirhinal cortex (Suzuki and Amaral 1994b; sparse direct terminals, Saleem and Tanaka 1996).
2. **CA1 keeps the vision code.** CA1 receives its entorhinal input from layer III, not layer II. So its EC3 plateau input, what it stores and the code R1 compares with stay E10's (`foundations.LAYER2`). With no layer installed, E10's runner is unchanged; this is tested in `tests/test_e12_layer2.py`.
3. **Sizes and wiring.** Each stage has 20,449 cells, E10's entorhinal unit count. Each cell has 710 inputs, the perforant share E10 uses (3.47%), which E11 also used for its perirhinal cells; no in-degree is recorded for TE to perirhinal or perirhinal to layer II. The backward solve found that the overlap verdicts do not change between 25 and 1,600 inputs. Wiring is seeded per list, like E10's DG and perforant wiring. Stage outputs are binary.
4. **Feedback inhibition, held per event.** Fan cells rarely excite one another (1 of 215 pairs). They inhibit one another through interneurons: fast-spiking to fan cell in 17 of 28 tested pairs, fan cell to fast-spiking in 5 of 26, and disynaptic inhibition in 19 of 32 fan cells (Nilssen and colleagues 2018). So each stage holds every drawing at its share rather than using one fixed threshold. Those recordings cannot set the share: no source read gives the unitary input size, the distance to threshold or the number of interneurons per fan cell.
5. **The module's input is layer II**, the same code DG and CA3 receive. Familiarity decrements are recorded in TE, perirhinal and entorhinal cells (Xiang and Brown 1998, abstract). The module is E11b's setting `s20` (33,945 cells, 25% familiarity cells, 710 inputs, a threshold set so that 20% of cells respond to each picture, δ_cell 44%). Its η is set again on physiology seeds 400 to 409, list 0, with layer II input.
6. **Hippocampus.** E10's `cand_p0.30`: rate cell with the corrected fit, threshold in use, mossy 9.6 mV with burst ratios, cortical feedforward inhibition ρ 0.85 × 0.68 at recall, and the one-shot plateau rule at p 0.30. Its DG gain is set again on every list of background seeds 0 to 9, and its CA3 study and recall gains on list 0 of background seeds 0 to 3, all with layer II input. These are the lists and targets E10 used (DG 2%, CA3 68 cells).

## The unmeasured value: the per-event share, at declared ends

The share of fan cells active per drawing is not measured. The declared ends come from median firing rates (Deshmukh, Johnson and Knierim 2012, rat tetrodes): perirhinal 0.27 Hz, lateral EC 0.22 Hz (the low-rate half) and 0.6 Hz (all 127 units).

| End | Window | Perirhinal share | Layer II share |
|---|---|---|---|
| `cycle_lo` | one 125 ms theta cycle, rate × 0.125 s | 3.375% | 2.75% |
| `cycle_hi` | one theta cycle | 3.375% | 7.5% |
| `picture_lo` | one 2 s picture, 1 − exp(−rate × 2 s) | 41.7% | 35.6% |
| `picture_hi` | one 2 s picture | 41.7% | 69.9% |

7. **Why the picture window is the comparison for the overlap check.** The recorded overlap comes from Arc catFISH, which marks every cell that fired during a 5-minute epoch of exploration. A per-cycle code holds the cells firing in one 125 ms cycle. Over a longer window more of a population joins, so a per-cycle pattern is not the quantity Arc measures. A drawing is on screen for 2 s, and E10's study window stands for one 2 s picture (E10 protocol, departures). The 2 s picture is the longest window that still belongs to one drawing, so it is the nearest the model comes to Arc's window. This basis was stated before any run. The fact that picture ends pass in the backward solve is not the basis.
8. **The per-cycle outcome is reported, not dropped.** On background seed 410 the per-cycle ends gave layer II overlaps of 0.027 (`cycle_lo`) and 0.047 (`cycle_hi`), below 0.07 to 0.19, with the perirhinal stage at 0.123. The probe repeats both ends, and every result file reports them.
9. **The shares are upper bounds, and the overlap moves down with them.** Tetrodes record only cells that fire, so silent cells are missing from the denominator, and the true share per picture is lower than the table gives. In the backward solve, lowering the share lowers the overlap. At a perirhinal share of 41.7%, layer II overlap falls from 0.155 at 35.6% to 0.135 at 20%, 0.105 at 10% and 0.079 at 5%. Lowering the perirhinal share lowers it further: per cycle, 0.070 at a layer II share of 20%. So the picture-end overlaps are upper values. If the true shares are much lower, the overlap leaves the range from below, as the cycle ends do. These intermediate shares are reported only. They are never run, because no source gives them as ends.

## Checks (measured, never set)

- **K1. Overlap.** Layer II overlap score over pairs of study drawings, at each end, on the probe list and on every evaluation list. Recorded: 0.07 to 0.19 (CA3-projecting LEC cells, Arc). Also reported against Maurer and colleagues' text range of 0 to 0.1, and against human entorhinal units at 0.04 to 0.07; these two are weaker. Perirhinal-stage overlap is reported too.
- **K2. Per-stimulus selectivity (not independent).** The share of drawings that make a layer II cell fire, set beside LEC units excited by 3 of 6 odours in a 3 s window (Xu and Wilson 2012) and 51% of superficial LEC cells responding to a conditioned stimulus (Pilkiw and colleagues 2017). The model sets its share, and the windows and denominators differ, so this is a consistency reading only.
- **K3. Closer-lure overlap** with the studied drawing at C1 to C5 against the overlap between different drawings. Reported only.

## Probe and stop rule

10. **Probe.** `python scripts/e12_run.py probe`: background seed 9, list 0 (E10's timed list, used by no gain or score). It computes K1 at all four ends and the time per end. Results go to `results/e12_probe.json`.
11. **Stop rule.** An end whose layer II overlap on the probe list falls outside 0.07 to 0.19 is not scored. If the overlap falls outside at every end, nothing is scored and E12 ends with the probe. If only one window passes, only its ends are scored. No new end is added after the probe.

## Scored runs

12. For each end that passes: gains (item 6); the hippocampus on background seeds 0 to 9 (8 lists each) and on evaluation seeds 300 to 309 with closer lures and every E10 arm; η for the module (item 5); and the module's signals on the same background and evaluation lists, item for item. Hippocampal R1 thresholds are set on the background lists with E10's young-adult targets (`make_e10_table` calibration). The familiarity criterion θ_F comes from the background lists with E11's anchors: repeat (p(old | repeat) 0.812) and foil (p(old | foil) 0.026).
13. **Scored cells.** E11's combination rules A (familiarity or recall) and B (recall first) × the two anchors × readouts P1 to P3 give 12 cells per end, scored side by side. None is the main cell, as in E11.
14. **Arms.** Intact (hippocampus and module); module removed (the hippocampus alone, E10's answers from E12's hippocampus); hippocampus removed (familiarity alone: old when F passes θ_F, otherwise new); 57% of CA1 removed (E10's `ca1_partial`). Lure sets: closer lures (they decide) and other-drawer lures (reported).
15. At most three model processes at once.

## Predictions (made before any E12 run)

- **P1 (K1).** Layer II overlap lies inside 0.07 to 0.19 at `picture_lo` and `picture_hi`, and below it at `cycle_lo` and `cycle_hi`, on the probe list and on the evaluation lists (backward solve: 0.155, 0.148, 0.027, 0.047). Falsified if a picture end falls outside, or a cycle end inside.
- **P2. Hippocampus alone keeps E10's discrimination.** With the module removed: REC and LDI within 0.10 of people's 0.786 and 0.360, and p(old | lure) below 0.253 (E10's H4 limit). Expected: the LDI is weakened and recall without dentate input fails. A CA3 cell now receives 253 to 496 active layer II inputs out of 710, against 44 in E10, so its clipped perforant synapses fill within a list, and R1 rests on dentate-driven CA3 states. Reported: the share of perforant synapses potentiated, against E10's.
- **P3. The combined model reaches people's false "old" answers.** Intact, on closer lures: p(old | lure) within 0.15 of 0.403 (E11's H1), with REC and LDI within 0.10 of people's and p(old | foil) at most 0.10 (E11's H2). Expected: supported in the foil-anchored cells. E11c's band for the module's input overlap (0.09 to 0.16) contains the predicted 0.148 to 0.155. But that band was measured on a permuted 6.2%-active code, not on a binary code that is 36% to 70% active, so a weaker result is possible. Falsified if p(old | lure) stays below 0.253 in every cell.
- **P4. False "old" answers fall with lure distance.** Intact, p(old | lure) falls from C1 to C5 (E11's H3).
- **P5. Lesions.** With the hippocampus removed, p(old | lure) falls by no more than 0.05 and p(similar | lure) falls by more than 0.10 (E11's H5; Kirwan and colleagues 2012). With the module removed, p(old | lure) and p(old | repeat) each fall by more than 0.05 (E11's H4).
- **P6. Physiology of the module.** The η that gives δ_cell 44% at an immediate repeat is found with layer II input; the share of familiarity cells suppressed is reported against E11b's range.

Each prediction is scored at each scored end, and the two ends are reported side by side. A prediction counts as supported only if it holds at both scored ends. Neither end is chosen after the run.

## Order

Probe → stop rule → per passing end: gains, background hippocampus, R1 calibration, η, background module, evaluation hippocampus, evaluation module → tables (`scripts/make_e12_table.py`) → `results/e12.md`, with each prediction beside its outcome.

## Addition, 2026-11-24: one theta cycle per study event, checked against the whole picture

Written after the background runs at both picture ends and the evaluation run at picture_lo. It was not written before E12's first runs. It is written before any run of the two conditions it adds. The work-backwards solve that led to it is in `results/e12_backward_solve.md` (section "After the first scored lists", `scripts/e12_window_solve.py`).

**What the solve found.** The model hands DG and CA3 one layer II pattern per drawing and stores it in one study window, a theta half-cycle. At the picture ends that pattern is the union of every cell active in 2 s, about 16 theta cycles, so one event carries 12.9 times (picture_lo against cycle_lo) and 9.3 times (picture_hi against cycle_hi) the share that one cycle's rates give. On picture_lo evaluation lists the hippocampus alone scored REC 0.785, LDI 0.106 and p(old | lure) 0.004. The LDI fell by 0.230 from E10's 0.336. Of that fall, 0.040 came from foils drawing more "similar" answers (level) and 0.190 from lures drawing fewer (signal). R1's separation of closer lures from foils fell from d′ 0.94 to 0.34. At picture_hi, R1 cannot meet the young-adult targets at all: the repeats' 18.8th percentile, 0.496, lies below the foils' 82nd, 0.604. The input share that keeps the potentiated share of perforant synapses at E10's level is about 4.6% by the clipped-synapse arithmetic, which lies inside the per-cycle range.

**Basis.** Item 7 holds for the overlap check: Arc labels every cell active over minutes, so the check compares Arc with the union of a picture's cells. DG and CA3 receive their drive per event. E10's study and recall windows are a theta half-cycle, and the share firing within one cycle follows from the same rates: rate × 0.125 s (Deshmukh, Johnson and Knierim 2012; Latuske and colleagues 2015). Both windows have a source-stated basis. The two quantities answer different questions: per event, what DG and CA3 receive; over the picture, what Arc would count.

**Two conditions added, both ends run.**

| Condition | Code DG, CA3 and the module receive per event | Union for check K1 |
|---|---|---|
| `event_lo` | `cycle_lo` chain: perirhinal 3.375%, layer II 2.75% | `picture_lo` chain: 41.7%, 35.6% |
| `event_hi` | `cycle_hi` chain: perirhinal 3.375%, layer II 7.5% | `picture_hi` chain: 41.7%, 69.9% |

Every other item stays as written. That covers the wiring and seeds (both chains of a list share the list seed), the gains and η set again for each condition, the criteria and the scored cells. K1 for these conditions is the union's overlap on each list, already measured at 0.149 to 0.156 on the probe list. The per-event code's own overlap (0.029 and 0.049 on the probe list) is reported beside it. The stop rule is met for these conditions by the union's overlap.

**Limits, stated before the run.**
- The per-event code is each cell's top drive in one cycle, the same cells every cycle. Real cells take turns across cycles, and no source read gives how the active set changes from cycle to cycle. So the cycle code is not nested inside the picture union, and the model does not form the union from its cycles.
- The shares remain upper bounds (item 9).

**Predictions for `event_lo` and `event_hi`.** With the module removed:
- REC and LDI lie within 0.10 of E10's (0.753 and 0.336), since the per-event share brackets E10's 6.2%.
- p(old | lure) stays below 0.253.
- The share of perforant synapses potentiated lies within a factor of 2 of E10's 0.041.

Intact, P3 as written. E11c's band does not apply directly here: the module's per-event input overlaps by only 0.029 to 0.049, below the 0.09 to 0.16 it needed. So p(old | lure) may lie above people's in the foil-anchored cells.

## Addition, 2026-11-24 (second): runs stopped, and the cheapest check first

**Stopped at 07:37, before they finished.** The scheduler that queued the event jobs was stopped too.
- The module on evaluation lists at picture_hi (seed 300 list 1 reached).
- The module on background lists at picture_hi (seed 7 reached).

The hippocampus at picture_hi is at chance on evaluation lists: REC 0.130, p(old | foil) 0.733. R1 cannot meet the young-adult targets there (`results/e12_backward_solve.md`, section 4). No module result can bring that end near people's. **The predictions for the intact model at picture_hi (P3 to P5) are not tested by any run.** Only the hippocampus-alone result (P2) exists for that end.

**Not started.**
- The module runs for event_lo and event_hi, on background and evaluation lists, together with their η runs.

The written arithmetic (`results/e12_lure_overlap_solve.md`, sections 2 and 5) predicts p(old | lure) below 0.10 in the foil-anchored cells at both event conditions. That holds with shared depression, as in the module, and also with picture-specific depression (0.06 and 0.09). **That prediction is on record and untested by a run.**

**The hippocampus event runs become a probe.**
- Lists: two background lists (seed 0, lists 0 and 1) set the R1 thresholds by the young-adult targets, and two evaluation lists (seed 300, lists 0 and 1) give REC, LDI and p(old | lure) for the hippocampus alone, on closer lures. Runner: `scripts/run_e12_probe.sh`; scorer: `scripts/e12_event_probe_score.py`.
- Stop rule: if the probe LDI on closer lures is below 0.25 (people 0.360, E10 0.336), that condition stops and is reported. Only at 0.25 or above do the full evaluation seeds 300 to 309, with their background calibration, run.
- The gains are those of the main protocol (item 6).

**From now on.** Every new condition gets the cheapest check first: arithmetic, then one or two lists, then a few seeds. Each step has a written stop rule. A full run happens only when the cheap check puts the candidate close to people's band.
