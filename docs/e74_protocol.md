# E74 protocol: how much recurrent output each firing cell sends in the model's recall dynamics (F17, first link)

Written 2026-11-27, before any E74 list is run. Method: backward chain.

## Arithmetic first, from saved results

1. **The dynamics recall less than feedforward input alone.** With the 68 most driven cells chosen from the model's own recall input and no recurrent input at all (static competition, u 0), an exact copy recalls 0.62 of its stored pattern at overlap 0.07 and 0.55 at overlap 0.19 (`results/e66_completion.json`). The model's dynamics give 0.41 and 0.38 (N47, E73). So the dynamics do not fail to add completion; they lose a third of the selection the input already carries.
2. **Static competition matches the dynamics only at a high recurrent output.** In static competition with thorny cells only (`results/e66b_why.json`, overlap 0.07, model record), exact copies recall 0.62 at u 0, 0.58 at u 1, 0.52 at u 2 and 0.42 at u 4, where u is the recurrent output of each firing cell in units (u 1 is about 18 Hz over the 54.4 ms output window). The dynamics' 0.41 matches u of about 4.
3. **Output per firing cell equals its spikes in the window.** Output is rate × 0.0544 s and the recall window is 56 ms, so a cell's mean output over the window is 0.97 × its spike count in the window. u of 4 means about 4 spikes per firing cell in 56 ms (about 70 Hz). A thorny cell's sustained rate rule tops at 59.2 Hz and thorny cells do not burst at recall without acetylcholine (`ach_recall` off); athorny cells burst at 143 Hz (out 7.8 units while bursting).
4. **Two readings.** (H1) The dynamics behave like static competition at their own recurrent output, and that output is high (about 4 per cell, from athorny bursts or high thorny rates), so the random wiring (cell-to-cell sd 30.6 units per unit of output, E66c, a 1/500 scale effect) outweighs the input. (H2) Output per cell is near 1, as in the static check that gives 0.58, and the loss comes from something static competition lacks: membrane time (tau 50 ms against a 56 ms window), the join rule (one spike anywhere in the window), or adaptation.

## The check

One background list per overlap level (seed 0, list 0), state S47, intact arm, recall only; nothing in the model changes. A hook on the recall window's dynamics call records, for every test item, the feedforward input, the cells that join and each cell's spikes in the window. From these:

1. Spikes per joined cell, thorny and athorny separately, and the athorny share of joined cells.
2. u_eff: mean output per joined cell (0.97 × spikes).
3. Static competition from the same inputs at u_eff, with the model's record and with the top-edge record of E73 (plateau 0.09, f 0.737).
4. Overlap of the joined cells with the 68 most driven by feedforward input alone.
5. Sanity: exact copies' overlap computed from the hook must reproduce 0.41 and 0.38 (± 0.02), or the hook is wrong and nothing else is read.

## Predictions

Under H1:
1. u_eff is 3 or more at both overlap levels.
2. Static competition at u_eff gives exact copies within 0.05 of the dynamics in all four cases: 0.41 and 0.49 (overlap 0.07, model and top-edge record), 0.38 and 0.39 (overlap 0.19).

Under H2:
1. u_eff is 2 or less.
2. Static competition at u_eff gives 0.52 or more, above the dynamics by 0.10 or more.

Reading: H1 places the fault in the size of the random wiring's spread at this scale (ledger 7.2) times the recorded output per cell, and the next check is the spread shrunk to its human-size value (0.28) in the dynamics. H2 places it in the dynamics' timing or join rule, and the next link is the time course of joining within the window. A result between the two (u_eff 2 to 3, or a static match on one level only) is reported as such, with the arithmetic.
