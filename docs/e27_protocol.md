# E27 protocol: IT repetition suppression and single-trial separation as a function of counting window

Written before any window other than E26's was computed. Not edited after computing.

## Background

The model's perirhinal familiarity module takes its input from area TE of inferior temporal cortex (IT). E26 measured, in IT units recorded by Jannuzi and colleagues 2026 while two monkeys saw each photograph once as novel and once as an exact repeat, how much one viewing lowers the response. Counting spikes 300 to 500 ms after image onset (the paper's window), one viewing lowers the response by 0.116 in monkey 1 and 0.059 in monkey 2. On single trials, the equal-weight sum of all recorded units puts repeats 1.07 (monkey 1) and 0.59 (monkey 2) novel standard deviations (sd) below novel images, and lures about 0.2 (0.22, 0.02; 0.18 over both monkeys' units). Three patients with hippocampal damage, from familiarity alone, separate repeats from foils by 1.42 and lures by 0.68 foil sd (Kirwan and colleagues 2012); the monkeys' own reports separate repeats by 4.19 and 2.90.

Single-trial signal to noise depends on how long spikes are counted. E26 counted for 200 ms; people in the patients' task saw each study object for 3,000 ms (Kirwan and colleagues 2012, Methods; test trials self-paced), and in the standard mnemonic similarity task (MST) each study and test picture for 2 s with a 0.5 s gap (Stark and colleagues 2013, Methods). E27 measures how suppression and single-trial separation change with the counting window, in the same data.

## Task timing in the recorded data (Jannuzi and colleagues 2026, Methods, read before computing)

- After 500 ms of fixation, the image appeared. "The monkey maintained fixation on the image for 500 ms before the red fixation square turned to a green go cue, and two targets were displayed 8° above and below the image." The monkey then reported novel or repeated by a saccade; saccades before the go cue aborted the trial.
- "For Monkey 1, the stimulus remained on the screen until a saccade away from the stimulus was detected. For Monkey 2, the stimulus disappeared at the end of the 500 ms presentation."
- The paper counts spikes 300 to 500 ms after onset because "RS increased in strength over the 500 ms" (RS, repetition suppression).

So the image is viewed under fixation, with no response, for exactly 500 ms in both monkeys. After 500 ms the go cue and targets appear and the monkey makes its saccade (reaction times in the files: median about 550 ms on the files' clock). A probe of the files, before any suppression or separation was computed, shows spike times running to about 800 ms after onset in monkey 1 and about 1,100 ms in monkey 2, then dropping off.

## Measures

All from spike times (`novelST`, `familiarST`, `lureST`), counted per unit and image in a window [a, b] ms by a Python port of the paper's `count_spikes.m` (spike times in microseconds, inclusive ends). For each window, for monkey 1 (FR files), monkey 2 (VE) and both together (FV):

1. **Suppression** d = 1 − (total repeat spikes)/(total novel spikes) over units and images, with a 95% interval from 2,000 bootstrap resamples of images.
2. **Equal-weight separation, repeats**: each image's count summed over units, (mean novel − mean repeat)/(sd of novel sums). Pooled over all units (the paper's pseudopopulation) and within session (units recorded together), mean over sessions. Bootstrap interval over images for the pooled value.
3. **Equal-weight separation, lures**: the same on the Lure files, novel image against its similar lure, all pairs and most similar third by CORnet-S similarity.
4. **Noise ratio** ρ: per unit, trial-noise variance over image-signal variance (E26's definition), median.

Windows:
- **Cumulative**: [0, T] for T = 100, 200, … ms up to T_max; also [100, T] beside it, which drops the latency period before IT responds.
- **Sliding**: 100 ms windows and 200 ms windows, stepped by 50 ms, from 0 ms to T_max.
- **T_max**: the largest multiple of 100 ms that at least 95% of trials reach, a trial's reach being the last spike time over all units of its session on that trial, taken separately for novel and repeat presentations. Windows past T_max are not computed.
- Windows ending after 500 ms include the go cue, targets, saccade and, in monkey 2, image offset. They are reported and labelled as the report phase, not as viewing.

E26's numbers at 300 to 500 ms must reproduce (d 0.116, 0.059, 0.086; pooled z 1.07, 0.59, 1.13) before any other window is reported.

## Extrapolation rule

Human viewing time: 3,000 ms per study object in Kirwan and colleagues 2012 (the patients' 1.42 and 0.68), 2,000 ms in Stark and colleagues 2013. Extrapolation to that time is done only if the viewing period in the data covers at least half of it (1,500 ms for Kirwan, 1,000 ms for Stark). Viewing without a response covers 500 ms in both monkeys, below both halves, so the plan is to report that the data cannot reach the human viewing time and not to extrapolate. Report-phase spikes past 500 ms are not counted as viewing for this rule. If, against expectation, the files hold viewing past 1,000 ms, the extrapolation is given in two labelled forms: z(T) = z(T₀) √(T/T₀) from the longest measured window, and a power law z = a T^b fitted to the measured cumulative windows.

## Predictions

1. **Time course of suppression.** In 100 ms sliding windows, d is near 0 (below 0.03) in windows ending by 200 ms and largest in a window ending at 400 to 600 ms, in both monkeys.
2. **Persistence.** In the 500 to 600 ms window d stays above zero (interval excluding 0) and at least half of its 400 to 500 ms value, in both monkeys.
3. **Cumulative windows dilute.** Pooled repeat z for [0, 500] is lower than for [300, 500] in both monkeys, because the first 300 ms add spikes that carry little suppression.
4. **Best window.** Over all computed windows, the largest pooled repeat z is below 1.42 in monkey 1 and below 1.0 in monkey 2; the largest within-session z is below 0.6 in each monkey.
5. **Growth.** Within the viewing period, pooled z grows with window length faster than √T between 300 and 500 ms (signal arrives late), so z per √ms rises over that span.
6. **Lures.** The largest pooled lure z over all windows, all pairs, is below 0.68 in each monkey and over both.
7. **Reach.** T_max is 700 or 800 ms in monkey 1 and 1,000 or 1,100 ms in monkey 2; no extrapolation is made.

## Stop rules

- No model runs. Arithmetic on the recorded files only.
- If E26's 300 to 500 ms values do not reproduce to the third decimal, stop and find the difference before reporting anything else.
- If fewer than 95% of trials reach a window's end, that window is not computed.
- No extrapolation unless the extrapolation rule above is met.

## Data and scripts

Data: Jannuzi and colleagues 2026, figshare doi 10.6084/m9.figshare.30813176 (CC BY 4.0), files `procData_{Fam,Lure}_{FR,VE,FV}_IT_Final.mat`, read in place with Python `-I`; never committed. Script: `scripts/e27_response_window.py`, output `results/e27_response_window.json`.
