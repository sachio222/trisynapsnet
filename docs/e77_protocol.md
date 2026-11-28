# E77 protocol: does recall started from silence, as study is, recall what E76's arithmetic predicts? (F17, fourth link)

Written 2026-11-27, before any E77 list is run. Method: backward chain. This run checks one link; it does not change the model state (S47 stays the reference).

## Arithmetic first, from saved captures

1. **E76.** Recall starts CA3 at the steady state of the perforant input alone (`fire.start(pp_in)`), while study starts each drawing from silence. Over the 56 ms window the membrane then carries 1.0 of the perforant input against 0.86 of the unfacilitated mossy input, 0.33 of the single mossy input and 0.30 of the feedforward inhibition. A ranking of thorny cells by input weighted this way agrees with the joined cells at 0.85 and 0.83 and recalls 0.42 and 0.40 of an exact copy's pattern (dynamics 0.41 and 0.39) (`results/e76.md`).
2. **From silence**, the perforant input also rises through the filters and counts 0.33. The same ranking with that weight (`scripts/offline/e76_time.py`, `score`, perforant weight 0.326) recalls **0.50** (overlap 0.07) and **0.52** (overlap 0.19) at the joined counts of E75, and 0.53 and 0.52 at k equal to the stored pattern's size (68).
3. **For scale**, from the same captures: perforant input alone in the ranking gives 0.33 and 0.32; dentate input alone 0.44 and 0.47; the best mix on E76's grid about 0.57. Both inputs carry part of the stored pattern.
4. **Level.** From silence the inhibition also starts at zero, and every input counts less early in the window. The joined count may move away from 62 and 70; the recall gain stays at its fitted S47 value (1.83), since refitting it would change a second part.
5. **Timing in recordings: not yet read.** The one in vivo study found (Yeckel and Berger 1990, PNAS, doi:10.1073/pnas.87.15.5832) was read in abstract only: its full text was behind a bot check. Its abstract reports that, after entorhinal stimulation, CA3 cells fire with monosynaptic excitation first and weaker trisynaptic volleys after. That is a lead, not evidence (abstract only; electrical stimulation, not theta). No recording read in full supports either start state, so this run checks the arithmetic link and makes no model change.

## The check

One background list per overlap level (seed 0, list 0), state S47, intact arm, recall only, with `Fire.start` replaced by the silent state study uses (`State(zeros)`). The patch counts its calls; if it is never called at recall, nothing is read. The E74 hook records joined cells and spikes. Quick run first: overlap 0.07 only; then 0.19.

Measured, for repeats: exact copies' overlap with the stored pattern; joined count; spikes per joined thorny cell; agreement of the joined cells with the silence-weighted ranking of the E75 captures at the observed counts.

## Predictions

1. Exact copies recall 0.50 ± 0.05 at overlap 0.07 and 0.52 ± 0.05 at overlap 0.19, if the joined count stays between 50 and 90.
2. If the joined count falls outside 50 to 90, prediction 1 is scored instead against the same silence-weighted ranking computed at the observed count per item (formula fixed above), within 0.05.
3. The joined cells agree with the silence-weighted ranking at 0.80 or more.

Reading: if 1 (or 2) and 3 hold, E76's account is confirmed by the dynamics themselves: the recall start state costs about 0.1 of every exact copy. The start state then needs recorded timing of perforant and dentate input to CA3 within theta before it changes; reading that full text (in a browser session, no bot-check bypass) is the next step. If recall stays near 0.41, the ranking proxy misses something the dynamics do from silence, and the per-step trace is next.
