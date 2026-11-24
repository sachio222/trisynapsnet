# E29 protocol: a perirhinal familiarity stage built from recorded decrements, wired from the TE stand-in, scored on the MST

Written after the fail-fast arithmetic (`scripts/e29_arithmetic.py`, `results/e29_arithmetic.json`) and before any model run. Not edited after any run; additions are appended with a date.

## Background

The mnemonic similarity task (MST) shows people pictures once, then tests them with exact repeats, similar lures and unrelated foils, each answered "old", "similar" or "new". Young adults score REC (p(old | repeat) − p(old | foil)) 0.786, LDI (p(similar | lure) − p(similar | foil)) 0.360 and p(old | lure) 0.403 (Stark and colleagues 2013, ages 20 to 39). The model's best hippocampus, E10's `cand_p0.30`, scores 0.753, 0.336 and 0.014: it calls almost no lure "old". Three patients with hippocampal damage called 0.80 of repeated objects, 0.54 of lures and 0.28 of foils "old" (Kirwan and colleagues 2012), so the missing "old" answers to lures are thought to come from familiarity, carried by perirhinal cortex, which is intact in those patients.

E28 read perirhinal recordings in full text. In the largest monkey sample, 9% of visually responsive perirhinal neurons respond less to the first repeat of a picture (Fahy, Riches and Brown 1993), typically by 50%. The decrement lasts across 20 or more intervening pictures in most neurons and over 5 min in every neuron tested. In passive viewing the share is 3% (Thome and colleagues 2012). No source reports perirhinal single-trial noise, perirhinal lures, or how the decrement runs across a 2 to 3 s viewing; in inferior temporal cortex (IT) the decrement occupies about 200 ms of each viewing (E27).

E11 put a familiarity module beside the E10 hippocampus and combined the two answers. Under rule B the hippocampus's "old" and "similar" answers stand, and familiarity decides only what the hippocampus calls "new". With the criterion set on foils (familiarity alone calls 2.6% of background foils old), p(old | lure) rose to at most 0.046. Since E12 the module has read the output of the lateral entorhinal layer II stage (`fam_codes` in `scripts/e12_run.py`), which reverses the recorded direction (TE to perirhinal to layer II).

E29 builds a perirhinal familiarity stage from the recorded values, reading the TE stand-in, and scores the whole model against people.

## Wiring

- **Familiarity input.** The TE stand-in is the model's vision code with every filter pooled and the interest filter on, each drawing's most active 6.7% of the 20,449 units kept with their values (E21's `dense_interest_a0.067`; 6.7% is the median share of pictures that drive an IT neuron over half its peak, Rust and DiCarlo 2012). Perirhinal cells read this code, not layer II.
- **Hippocampal input.** Unchanged. The hippocampal answers are E10's `cand_p0.30` answers on E10's lists, item for item, as E11 scored them (vision code into the entorhinal input of DG, CA3 and CA1). E12's code already routes a perirhinal relay stage into layer II (`Layers` in `scripts/e12_run.py`); that path is kept as it is and not rerun. The new familiarity cells do not feed layer II in this experiment, so their decrement does not reach the hippocampus.

## The perirhinal stage

`trisynapsnet/model/perirhinal_recorded.py`, one stage per list and per response share.

1. **Cells and responders.** 33,945 cells (E11's count, 1.66 perirhinal cells per input unit). Each samples 710 TE units at random (E11's in-degree). For each picture the threshold is set so that a share s of cells respond (E11b's rule), with s at both ends of the recorded IT and perirhinal range from E20: 0.051 (rat perirhinal, low end) and 0.24 (IT, over 25% of maximum).
2. **Counts from IT recordings** (E26, both monkeys, 300 to 500 ms). A cell's mean count is b for a picture it does not respond to and b + A for one it does, with b and A set so that the mean count over pictures is 1.49 spikes per 200 ms and the noise over image-signal variance ρ is 4.4 at a noise Fano factor of 1.05: A = √(1.05 × 1.49 / 4.4 / (s(1 − s))), b = 1.49 − sA. These are IT values; perirhinal counts and noise are unrecorded.
3. **Decremental cells.** A share f of the cells, chosen at random, decrement: f = 0.09 (Fahy 1993) and f = 0.03 (passive viewing, Thome 2012). At test, a decremental cell's mean count for a studied picture is 50% of its first-viewing count (Fahy 1993). No other cell changes, and nothing changes for foils.
4. **Persistence.** The decrement is the same for every studied picture whatever its list position, with no recovery within the list (Fahy 1993: over 5 min in every neuron tested).
5. **Single-trial noise.** Each test count gets independent Gaussian noise of variance 1.05 × mean (E26's IT Fano factor), and every cell's count on one trial is multiplied by one shared gain 1 + σ_g ξ, σ_g = 0.0648. σ_g is computed from E26's pooled equal-weight curve (separation 1.00 at 400 units and 1.10 at 800): a uniform correlation c = 0.0049 among units, which reproduces the curve from 25 to 1,024 units within 0.02 to 0.13 (`results/e29_arithmetic.json`). The multiplicative form is an assumption; perirhinal noise and its correlations are unrecorded.
6. **Lures.** A lure of a studied picture lowers each decremental cell's count by T × 50%, with T = 0.29 and 0.41, the recorded IT lure-to-source similarity of a repeat's (E25). Reason: E18's synapse-specific rule through the TE stand-in also depresses foils (E21: foils keep at most 26% of their response after a 128-picture list), against recorded stimulus-specific decrements, so input overlap cannot set the lure value without breaking foils. Every lure level C1 to C5 takes the same T; differences across levels then come from the hippocampus only.

## The one unmeasured part: the decrement across the viewing

Both declared ends are run. No value between them is run.

- **(a) IT window.** The decrement exists only within a 200 ms window (E27), and the readout counts that window: mean 1.49 spikes per cell.
- **(b) Sustained, upper bound with no source.** The decrement holds at full size through the 2,000 ms viewing (the MST viewing time, Stark 2013), and the readout counts the whole viewing: counts × 10, noise as in item 5 on the larger count, σ_g unchanged.

The readout counts where the decrement is at both ends, which is the most favourable reader for end (a).

## Ends

Four ends: f ∈ {0.09, 0.03} × time course ∈ {(a), (b)}. Inside each end, s ∈ {0.051, 0.24} and T ∈ {0.29, 0.41} are carried and reported as ranges.

## Readouts and answers

- **Readouts** (E11): P1, minus the mean count over all cells; P2, minus the mean count over decremental cells; P3, 1 − (mean decremental count)/(mean other count). Larger means more familiar. All three are reported for every end.
- **Answers.** Rule B with the foil anchor: θ_F is set on background foils of E10's background lists (seeds 0 to 9) so that familiarity alone calls 2.6% of them old, per end, s, T and readout. Never on lures, repeats or evaluation lists.
- **Arms.** Intact; hippocampus removed (every hippocampal answer "new", so familiarity alone answers); perirhinal removed (E10's answers alone).
- **Scored.** REC, LDI, p(old | lure), p(old | foil), p(old | repeat) and p(old | lure) by lure level C1 to C5, on E10's evaluation lists (seeds 300 to 309, closer lures); other-drawer lures reported. Hippocampus removed against the patients' 0.80, 0.54 and 0.28.

## Arithmetic before any run (step 1, fail fast)

E10's hippocampus on the evaluation lists calls 0.403 of closer lures "new", 0.584 "similar", 0.014 "old"; repeats 0.753 old, 0.247 similar, 0.000 new; foils 0.000 old, 0.247 similar, 0.753 new. So under rule B p(old | lure) = 0.014 + 0.403 × p(pass | lure), at most 0.416, and p(old | repeat) stays 0.753. People's 0.403 needs the lure pass rate at 0.967, a lure separation of 3.77 foil sd.

- **Part A, E28's equal-weight separations** (recorded IT populations, perirhinal decrements, pooled): p(old | lure) 0.025 to 0.032 at the IT window and 0.028 to 0.064 sustained.
- **Part B, the model's readouts** (33,945 cells, item 5's noise): P1 repeats 0.69 (f 0.09) and 0.23 (f 0.03) at both ends, held by the shared gain, giving p(old | lure) 0.026 to 0.033. P2 repeats 7.0 to 7.7, giving 0.23 to 0.37. P3, which divides out the shared gain, repeats 17 to 55, giving 0.416 at every end. REC 0.734 everywhere.

## Predictions

1. **P1.** p(old | lure) below 0.10 at every end, s and T.
2. **P2.** p(old | lure) 0.20 to 0.40 at every end, higher at T 0.41 than at 0.29.
3. **P3.** p(old | lure) within 0.02 of 0.416 at every end, so within 0.15 of people's 0.403. REC within 0.10 of 0.786 (0.73 to 0.74) and LDI unchanged at 0.336 under rule B, at every end and readout.
4. **p(old | foil)** 0.015 to 0.035 under every readout (0.753 × 0.026 = 0.020 expected).
5. **Levels.** p(old | lure) falls from C1 to C5 only as the hippocampus's "new" share does, since familiarity is level-free.
6. **Hippocampus removed.** Under P3, p(old) near 1.0 for repeats and lures and near 0.026 for foils, against the patients' 0.80, 0.54 and 0.28: familiarity far stronger than the patients'. Under P1, repeats and lures near 0.05 to 0.15.
7. **Perirhinal removed.** E10's scores reproduced within 0.001.
8. **Ends.** The time course matters for P1 not at all (shared gain) and for P2 little; f matters for P1 and P2 but not for P3's answers at this population size.

## Fail-fast steps and stop rules

1. Arithmetic (above). Its stop rule, p(old | lure) below 0.10 at every end, is not met under P2 and P3, so step 2 follows.
2. **One list, one seed, all four ends** (evaluation seed 300, list 0; criterion from background seed 0's eight lists). Stop rule: if p(old | lure) is below 0.10 at every end under every readout, stop and report.
3. **Three seeds** (evaluation 300 to 302, background 0 to 9). Then **ten seeds** only for ends with p(old | lure) within 0.15 of 0.403 under some readout.
4. A run whose answer is already known from the previous step is stopped.
5. Model checks before scoring, on the first list: mean count 1.49 ± 0.05 per cell at 200 ms; ρ per cell 4.4 within a factor of 1.5; repeats' P2 decrement 0.50 ± 0.02 of decremental cells' foil count; P1 equal-weight separation at IT's d (0.086) over 1,024 cells within 0.3 of E26's 1.13. A failed check stops scoring until the cause is found.
6. At most three model processes at once.

## What no run here can decide

- Perirhinal single-trial noise and noise correlations; the arithmetic shows P3's answer rests on independent noise across about 1,000 to 3,000 decremental cells.
- Whether the downstream reader can single out decremental cells (P2, P3), which no source measures.
- Perirhinal lure decrements.

## Addition, 2026-11-24, after the one-list probe

- **Check 5, first pass.** The P2 decrement check read 0.044 because the check script compared the stage's wiring mask with the run's decremental mask; scoring already used the run's mask. The check was corrected (`model_checks` now sets the run's mask) and rerun: decrement 0.500 at both response shares.
- **Check 5, ρ.** The per-cell median ρ is 8.2 at s = 0.051 and 4.9 at s = 0.24, against 4.4. The pooled ρ (summed noise over summed image-signal variance) is 4.9 and 5.2, inside a factor of 1.5. The cause of the high median at s = 0.051: random wiring gives cells unequal response shares over the 512 test pictures, so cells that respond rarely have little image-signal variance. The readouts are sums over cells, which depend on the pooled value, so scoring continues. Mean count 1.490 and P1 at IT's d over 1,024 cells 1.33 and 1.34 (E26 1.13) pass.
- **Step 2 result** (evaluation seed 300 list 0, criterion from background seed 0's eight lists; `results/e29_probe_scores.json`). p(old | lure): P1 0.031 to 0.075, P2 0.225 to 0.412, P3 0.419 at every end. The stop rule (below 0.10 at every end under every readout) is not met, so step 3 follows at all four ends.
