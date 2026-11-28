# E76 protocol: does the time course of each input within the recall window explain which cells join? (F17, third link)

Written 2026-11-27, before the E76 arithmetic is scored. Method: backward chain. No model run: the check uses the captures E75 saved.

## Arithmetic first

1. **What E75 left.** The best static ranking, (input − h) / rheobase, agrees with the joined cells at 0.68 and 0.67, with inputs weighted as static competition weights them: perforant (ext) + mossy × 2.23 + single mossy − feedforward inhibition (`results/e75.md`).
2. **Recall and study start differently.** At study each drawing's dynamics start from silence (`study_sequence`: `State(torch.zeros(B, n))`), so the perforant and mossy inputs both rise from zero through the same filters. At recall they start from `fire.start(pp_in)`, the steady state of the perforant input alone under feedback inhibition (`recall`, foundations.py line 2269), and the mossy input, the single mossy input and the feedforward inhibition start at zero in the first step. This is an assumed part: no recording is cited for perforant input reaching steady state in CA3 a full window before the dentate input arrives.
3. **Weight of each input over the window.** Excitation reaches the membrane through the EPSC filter (8.7 ms) and then the membrane (tau 50 ms), in 28 steps of 2 ms. The mean share of a step input that the membrane carries over the 56 ms window is 0.326; for the mossy input, facilitated 1, 2.57 and then 3.12 times as the granule burst goes on (interval 4.06 ms), the mean is 0.859 of the unfacilitated mossy input; for the feedforward inhibition from step 1, 0.304 (computed from the model's constants with its own update rule). At recall the perforant input counts 1.0 from the first step.
4. **So recall weights perforant input about three times as heavily, relative to dentate input, as study does.** Relative to static competition (mossy × 2.23, single × 1), the dentate part counts λ = 0.86 / 2.23 = 0.39 (mossy) and 0.33 (single) at recall, against perforant 1.0. At study perforant input counts 0.33, like the single mossy input.
5. **The captures agree in direction.** Across repeats' thorny cells (overlap 0.07), stored cells receive perforant input 92 against 65 for other cells and facilitated mossy input 86 against 38. Joined cells receive more perforant input than stored cells do (108) and less mossy input (71). Overlap 0.19 is the same (perforant 117 joined against 96 stored; mossy 65 against 85).

## The check

From the E75 captures (one background list per level, seed 0, list 0, S47, intact arm), for thorny cells of repeats:

1. The time-weighted input I_t = ext + 0.859 × mossy + 0.326 × single − 0.304 × ffi; rank by (I_t − q × median) / rheobase on E75's extended grid of q, top k per item (k its joined count). Agreement with the joined cells and exact-copy overlap with the stored pattern.
2. A grid of λ from 0 to 1.5 on the dentate part, I(λ) = ext + λ × (2.23 × mossy + single) − ffi, each with its best q, to find where agreement peaks.

## Predictions

1. The time-weighted ranking agrees with the joined cells at 0.80 or more at both levels (E75: 0.68, 0.67).
2. Agreement on the λ grid peaks between 0.2 and 0.6 (the filters give 0.33 to 0.39).
3. The time-weighted ranking's exact copies recall within 0.05 of the dynamics (0.41, 0.39).

Reading: if all three hold, the dynamics' loss comes from the recall start, which gives perforant input a head start that study never had, so recall selects on a different mix of inputs from the one that formed the memory. The next link is the timing of perforant and dentate input to CA3 within a theta cycle in recordings, and a run of recall from silence, as at study, with predictions written first. If agreement stays below 0.75, the time course alone does not explain the joined cells, and the per-step trace (first-spike times, adaptation) is next.
