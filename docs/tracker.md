# Experiment tracker

Every problem the model has, what was tried on it and why, what worked and what did not. Problems follow the items of `docs/checklist_regions.md`. The full list of experiments, with dates and commits, is `docs/experiment_index.md` (generated; rebuild with `scripts/build_experiment_index.py`).

## How an entry is kept

Each attempt is one row, added before it runs and completed after:

| Field | What goes in it |
|---|---|
| Exp | The experiment number, as in the index |
| Kind | Arithmetic (saved results only), range test (a part across its range, to see where it breaks), run (the model, predictions written first), source search |
| State | The state of every module when it was tried, from the Model states table, plus any change made for that attempt only |
| Measured before | The measured state of every node in that state: a panel in `docs/node_panels.md` (cells active, similarity to the source, recall overlap, signals and answers, for repeats, lures and foils), generated from the saved per-item files |
| Why tried | The observation or earlier result that made this the next thing to try, and what it was expected to show |
| Tried | The part or value, and its range |
| Result, by node | What the attempt measured, named by node; where the attempt saved per-item data, its own panel holds every node after the change |
| Verdict | **Worked** (fixed or matched), **Partly**, **Failed** (did not do what was predicted), **Ruled out** (cannot work, shown), **Superseded** (true then, overtaken by a later change), **Open** |
| Tried again | Left empty until the attempt is run again; then the new experiment number, date, reason and result, so every rerun is traceable to the first try |

Each problem also keeps: its status, the wrong outcome with its number, the current explanation, what not to try again, and the next link.

Status words: **Open**, **Cause found** (the failing part is named, not fixed), **Fixed** (fixed and the matched items rerun), **Parked** (waiting on another problem).

Rationale for experiments before E38 is taken from their result files and protocols, not from notes made at the time; where a file was not re-read for this table, the row says so.

## Experimental design rules

1. **Tests are cleaner than life (Jake, 2026-11-27).** Unless a source says its context was controlled, a real study never presents an item alone: other images, sounds and context arrive with it and load the memory. When the model is more accurate than people or animals, check this first. Every presentation carries varying background input on top of the item, and lists carry background memories. The size of the background is set from neural recordings (repeat-to-repeat reliability of entorhinal input, 0.18 to 0.40 run to run and 0.67 for averages; `docs/sources/repeat_reliability.md`), never tuned to the behaviour being tested, and is declared as fitted.

## Fix order: a cascading sweep

Every known fault, what kind of wrong it is, how it could be fixed and on what basis, how hard, and what it waits on and opens. Basis: **measured** (a recorded value exists or replaces an assumed one), **theoretical** (a known mechanism, its value not yet in hand), **hypothetical** (no known mechanism). Ease: **easy** (a setting or input change, arithmetic first, hours), **medium** (a new rule or readout, a day or two), **hard** (a new part or region with values to find).

| # | Fault (model against real) | Kind of wrong | Fix | Basis | Ease | Waits on | Opens |
|---|---|---|---|---|---|---|---|
| F1 | **Done in a run (E71), repeat half; background memories not yet:** repeats are exact copies; the lists hold only test items | Input design | Background input on every presentation and background memories in every list, sized to recorded entorhinal repeat reliability | Measured target, fitted size | Easy | Nothing | F3, F4, F8, F11; gives varied repeats for P2 |
| F2 | **Reopened (E85): at 21,500 cells the mossy drive at recall × 1 raises exact copies from 0.56 and 0.44 to 0.88 and 0.85 (T 0.74); E68's static ruling at 3,400 cells did not carry to the dynamics; keep ratio under × 1 is next.** Was: done (E68), not the cause: mossy drive at recall × 0.2, a drug-induced cut used as the normal drive; repeat completion fell from 0.57 to 0.36 when it went in | Value | Range test from × 0.2 to × 1 on paper (E66 method), then a run | Theoretical (normal recall drive unmeasured) | Easy | Nothing | F5; tells whether part of F5 is this value |
| F3 | **In place:** repeats have used the recorded 1.42 since E52; proportional and line rules for lures differ by at most 0.013 (E52). Was: lure familiarity scaled by keep gives repeats 1.00 against 1.42 | Value (rule) | The line through recorded points (E51), already scored in E52 | Measured points | Easy | Nothing | F10 in part |
| F4 | **Cause found, half fixed on 32 pairs (E69, E70):** MST bins ordered poorly by the vision network's similarity (0.20 of a full ordering; unrelated to people's ratings) | Input value | Order pairs by a similarity people rated, or a network that tracks it | Measured if ratings exist | Medium (source search) | Nothing; runs beside the rest | F10 |
| F5 | **On paper (E72): top-edge recorded binding completes exact copies to 0.83 to 0.87; a run in the dynamics is next.** CA3 does not complete: binds only plateau cells (30%), random wiring louder than learning | Learning rule and scale | Recorded share of CA3 cells bound by one brief viewing; potentiation for cells without a plateau | Theoretical until the source search | Medium | F2 first (cheap, may be part of it) | F6, F7, F8, F9, F11, F12; reopens E41 to E45 |
| F6 | Recall read from CA3, CA1 output noiseless; CA1 lesion changes nothing | Architecture (readout) | Read "recalled" from CA1's output with recorded per-cell variability | Theoretical; variability to find | Medium | F1, F5 | F13 |
| F7 | **Decides recall at human size (E88): with the mossy drive at full strength, variable repeats recall 0.27 to 0.45 against 0.81 recorded; lures share the cause (E86, E87).** DG lowers repeat reliability (0.8 in, 0.59 out; recorded about 0.9 out, granule cells above their entorhinal input in every study read) | Architecture (missing mechanism) | Check first whether F5 supplies it: human imaging measures CA3 and DG together | Hypothetical | Unknown | F5 | F9 |
| F8 | Repeats never called "new" (0.00 against 0.04) | Behaviour | Expected to follow from F1 and F5 | Theoretical | Comes free | F1, F5 | |
| F9 | High overlap, less similar lures: a quarter "new" against 0.08 | Behaviour | Expected to follow from F5 (lures not recalled) | Theoretical | Comes free | F5 | |
| F10 | Lure answers flat across bins (0.43 to 0.40 against 0.66 to 0.18) | Behaviour | F4 plus F3 | Measured and theoretical | Follows | F3, F4 | |
| F11 | DG patient's foils called old 17%; model without the DG 0% to 5% | Behaviour | Background load (F1) raises false alarms; then recheck | Theoretical | Comes free or narrows | F1, F5 | |
| F12 | CA3 pattern 2% (recorded about 1% per event); burst probability 0.30 (recorded 0.05 to 0.09) | Values | Set the recorded values once competition lets them matter | Measured | Easy, after F5 | F5 | F5 checked at recorded values |
| F13 | CA1 lesion against patient BR | Lesion | Rerun after F6 | Measured target | Follows | F6 | |
| F14 | Half the DG removed changes nothing; surviving cells fire in place of lost ones | Lesion, DG inhibition | After F1 and F5, recheck; then the injury's loss of inhibitory and hilar cells | Hypothetical | Hard | F1, F5 | F15 |
| F15 | Size of the whole-DG lesion effect (far above the patient's 6 to 1) | Lesion | Follows F14 | Hypothetical | Follows | F14 | |
| F16 | Similar contexts stay apart without new neurons; recorded overlap | Missing part | Adult-born granule cells | Theoretical | Hard | F5 | |
| F17 | **E82: the model needs athorny inhibition 2.26 times thorny for memory cells to win at 21,500 cells; functional recordings give 0.52 to 0.91, so inhibition alone is not the fix; athorny excitation is next.** Moved up after E73: needed with F5, not after it. CA3 inhibition one pooled current, 1.6 times excitation; recorded several times, by cell type | Architecture | Interneuron types, only if completion still fails after F5 | Theoretical | Hard | F5 | |
| F18 | Familiarity computed from patients' answers | Missing region | Perirhinal module from `results/source_data/perirhinal.md` | Theoretical (partial values) | Hard | F1 to F10 | |
| F19 | 9.6 mV slice mossy input; 280 mossy inputs per cell; one 56 ms window for a 2 s viewing; no rhythms, CA2 or subiculum | Values and missing parts | When a test starts to depend on them | Mixed | Hard | Later | |

**The sweep, in order.**

1. **No waiting, cheap: F1, F2, F3, with F4's source search alongside.** F1 is the biggest: it turns the exact-copy repeats into realistic ones by a recorded quantity, the design rule above. F2 is a range test of one mismatched value that the node panels already implicate.
2. **The keystone: F5, CA3 completion.** One source search with a named quantity, then a change, then the regression set. It opens most of the list.
3. **What F5 opens: F6, F7, F8, F9, F11, F12.** Several of these should fix themselves; the rest become testable.
4. **Lesions: F13, then F14 and F15.**
5. **New parts only where still needed: F16, F17, F18, F19.**

After each step the matched items (the regression set: E52 and E53's predictions, the whole-DG direction, E47's keep ratio, E44's no-DG checks, E65's recall table) are rerun and the node panels regenerated before the next step.

## Model states

The state of every module when an attempt was made. Each attempt names one of these, plus any change made for that attempt only. When the model changes, a new state is added here; old states are never edited. Reconstructed for states before S38 from protocols and result files; the protocol of each experiment holds the full settings.

| State | Used in | Measured (panel) | Input | DG | Mossy fibres | Perforant path to CA3 | CA3 | CA1 | Familiarity | Decision |
|---|---|---|---|---|---|---|---|---|---|---|
| S1 | E1 to E9 | none | Omniglot drawings through a vision network | An earlier model's (AHA) parts replaced in turn by local, one-shot rules | Fixed random weights | One-shot local rule from E3 | Local recurrent rule; size 1/500 of human from E8b | One-shot CA1 (BTSP) | None | One-shot matching (E1 to E4), then the MST (E8 on) |
| S10 | E10, E12 to E16 | N10 | Vision code of Omniglot drawings (overlap between unrelated drawings about 0.37 to 0.40) | 2% active, feedback inhibition levelling at 4%; 65% bursts | 280 per cell, 9.6 mV per input, one feedforward inhibition per event; recall at study strength | 710 synapses per cell, potentiation × 1.567 | 3,400 cells, two types, recorded connection rates, recurrent potentiation × 1.78, plateau rule p 0.30 (`cand_p0.30`), one pooled inhibition, 56 ms windows | 0.5% active, one-shot return path | None | R1 (match between test code and CA1's returned code) with an old and a new threshold |
| S11 | E11 to E31 | N12 (E12's measured entorhinal layer); familiarity runs not panelled | As S10; E12 adds a measured entorhinal layer; E16 photographs | As S10 | As S10 | As S10 | As S10 | As S10 | A perirhinal familiarity module, changed experiment by experiment (see each file) | R1 with familiarity, rule varied (E31 compares five) |
| S34 | E34 to E36 | N34 | Synthetic entorhinal codes with recorded statistics: unrelated overlap 0.07 or 0.19, lure keep 0.29 or 0.41 | As S10 | As S10 | As S10 | As S10 | As S10 | Drawn at recorded strengths (E36) | R1 with thresholds; E36 solves three rules |
| S37 | E37 | N37 | As S34, with lure keep spread across pairs | As S10 | Recall × 0.2 | Potentiation after a plateau × 3 (fitted) | As S10 | As S10 | Drawn at patients' strengths (repeats 1.42, lures 0.68), independent of recall | Gated rule: old above a threshold, or familiarity above its criterion; new below a threshold |
| S38 | E38, E39, E41 to E46 | N38 | As S37, lure keep 0.59 or 0.68 | As S10 | As S37 | As S37 | As S10 | As S10 | As S37 | As S37 on R1 |
| S40 | E40, E41, E44 scoring | N38 (same lists, read as B) | As S38 | As S10 | As S37 | As S37 | As S10 | As S10 | As S37 | As S37 on CA3's retrieval strength B in place of R1 |
| S47 | E47 on | N47 | As S38 | As S10 | As S37 | 3,750 synapses per cell (the rat's count), potentiation × 1.567 (measured); × 3 dropped | As S10 | As S10 | As S37 | As S40 |
| S52 | E48 to E53, and arithmetic on their saved lists | N52; E54's half lesion N54 | As S38 | As S10 | As S37 | As S47 | As S10 | As S10 | Proportional to lure keep, or a line through recorded points (E51) | Two-question rule: recalled if B passes n; a recalled item is old if the DG support signal passes s or familiarity passes c, otherwise similar; not recalled is new. Criteria from background lists |

"none" in the State column marks a source search, which uses no model.

## Problems at a glance

| ID | Problem | Status | Next link |
|---|---|---|---|
| P1 | CA3 does not complete a stored pattern | Cause found (E66) | Source search: share of CA3 cells bound by one brief viewing; CA3 completion after one viewing |
| P2 | Repeats are shown as exact copies | Fixed at overlap 0.07 (E71, unseen lists); overlap 0.19 waits on P1 | Background memories in the list, once a recorded number is found |
| P3 | Dentate gyrus lesions against patients | Whole DG matched in direction; partial loss open | After P1 and P2 |
| P4 | CA1 lesion against patient BR | Cause found (E58, E59) | After P2: noisy CA1 output |
| P5 | Lures called old do not fall with similarity | Cause found (E69); half fixed on 32 pairs (E70) | A pair similarity for all 1,152 pairs that predicts people's ratings |
| P6 | Familiarity is computed, not built | Open | Perirhinal module from recordings |
| P7 | Decision rule for old, similar and new | Works on unseen lists (E52, E53); rests on P2 | Rerun once P2 is fixed |
| P8 | Entorhinal input statistics and lure similarity | Mostly built from recordings; units differ | As each problem reaches it |
| P9 | One-shot storage in CA3 | Built (E10); binds only plateau cells (E66) | Merged into P1 |

## Findings reached more than once

These came back from separate chains. Read them before starting a new one.

- **Repeats as exact copies decide the result.** E14 (repeats vary too little), E39 (the lists never needed CA3 because a repeat is an exact copy), E60 (the DG tells repeat from lure only above 0.95 kept).
- **CA3 completes less than recorded CA3.** E13 (no measured CA3 part in its range completes as fully as recorded), E42 and E43 (recall follows mean recurrent strength, not what was stored), E65 and E66 (only plateau cells are bound).
- **The model's CA3 inhibition is weak and pooled.** E42, E43, E44 (inhibition per firing cell 1.6 times recurrent excitation, recorded several times higher).
- **Lure answers do not grade with similarity.** E31, E50, E51, E52.

## P1. CA3 does not complete a stored pattern

**Status:** cause found, not fixed. Checklist: CA3 recurrent synapses, CA3 inhibition.

**Wrong outcome:** an exact copy brings back 0.41 of its stored pattern in the dynamics (E65); a repeat that keeps 0.8 of its code brings back 0.35. Recorded: CA3 overlap 0.81 on a second visit after a 6-minute exposure (`docs/sources/one_shot_completion.md`).

**Current explanation (E66):** only cells with a plateau, 30% of a pattern, receive learned input from the whole pattern (about 53 units); the rest receive about 4, no more than cells outside. The unlearned wiring's spread across cells (sd 31) is larger than all the learned input into a pattern (20), a result of the 1/500 scale (34 pattern-mates per cell; a human cell has about 430).

| Exp | Kind | State | Measured before | Why tried | Tried | Result, by node | Verdict | Tried again |
|---|---|---|---|---|---|---|---|---|
| E12 | Arithmetic | S10 | panel N10 | The model called almost no lures old; the question was whether more completion, or only a lower threshold, would give people's 40% | Completion people's false "old" answers would need | **Answers:** Lowering the old threshold reaches 40% of lures but calls 8.8% of foils old | Failed |  |
| E13 | Run (probes) | S10 | panel N10 | E12 said completion, not the threshold, was short; each CA3 part with a recorded range was a candidate | Ten CA3 parts, each at both ends of its recorded range | **CA3 at recall:** None raises completion of similar drawings to recorded CA3's | Ruled out |  |
| E41 | Probe | S38 | panel N38 | Arithmetic said the recurrent signal grows with the number of pattern-mates per cell, which the 1/500 scale cuts | Network twice as large | **CA3 at recall:** No change | Ruled out |  |
| E42 | Arithmetic, probe | S38 | panel N38 | A recall trace showed recurrent input was mostly unlearned wiring; human size would shrink its random spread | Random wiring spread shrunk to human size; potentiated share up to 1.0 | **CA3 at recall:** No change under pooled inhibition | Ruled out (under pooled inhibition) |  |
| E42 | Range test | S38 | panel N38 | If the pooled inhibition hides the learned part, strict competition should reveal it | Strict competition, 68 winners | **CA3 at recall:** Up to 0.77 of a repeat's pattern at twice the model's potentiated share | Partly |  |
| E43 | Probe | S38 | panel N38 | E42's static test helped; sources showed one CA3 spike can fire an interneuron, so fast strong inhibition is plausible | k-winners at recall, k 68 and 34 | **CA3 at recall:** Repeats rise (B 0.37 to 0.55); without the DG every item falls into one shared state | Partly |  |
| E41 | Probe | S38 | panel N38 | E42 named overlap between stored patterns (crosstalk); recorded per-event CA3 shares are about 1%, not 2% | Patterns at 1% instead of 2% | **CA3 at recall:** No change | Ruled out (under pooled inhibition) |  |
| E44 | Arithmetic, probe | S38 | panel N38 | Inhibition per firing cell came out at 1.6 times recurrent excitation, below recorded ratios | Recall inhibition gain × 3 and × 10 | **CA3 at recall:** Fewer cells join (37 to 4); own-pattern overlap 0.51 to 0.59; retrieval strength B falls | Failed |  |
| E45 | Arithmetic | S38 | panel N38 | Sources propose that inhibition timing within a gamma cycle picks winners (E%-max rule) | Gamma-cycle E%-max rule on the model's recall inputs | **CA3 at recall:** 2 to 22 cells fire, not the stored ones; at most 0.31 of a pattern | Ruled out (on these inputs) |  |
| E65 | Arithmetic | S52 | panel N52 | E64 showed the DG cannot supply the needed step; CA3 is the circuit's associative network, so its recall curve by similarity was the next link | Recall overlap by similarity, saved lists | **CA3 at recall:** Rises evenly from 0.22 to 0.41, no step | Confirms the fault |  |
| E66 | Range test | S47 | panel N47 | To find what strength of recurrent input completion needs, and where it breaks | Recurrent output 0 to 4 per cell, learned part × 1 to × 4, k 68 and 34, athorny excluded, in-degree removed | **CA3 at recall:** Recurrent input never improves recall; more of it lowers recall and raises foils | Ruled out (strength alone) |  |
| E66c | Arithmetic | S47 | panel N47 | E66 said strength was not the issue, so the question became whether a stored pattern holds itself at all | A stored pattern as the starting state, learned weights only | **CA3 recurrent weights:** Keeps 0.11 to 0.20 of itself | Cause found |  |
| Panels | Comparison of node panels | S34 against S37 | panels N34 and N37 | The node panels made it possible to compare CA3 on the same inputs (overlap 0.07, lure keep 0.41) before and after E37's changes (mossy drive at recall × 0.2, perforant potentiation after a plateau × 3) | No run; `results/node_panels.json` | **CA3 at recall, intact:** repeats bring back 0.57 of their pattern with 69 cells firing before, 0.36 with 37 cells after; lures 0.13 before, 0.12 after. **CA3 at recall, no DG:** 2.8 cells fire before (CA3 nearly silent), 18 after | Cause found (in part): E37's recall changes cut repeat completion from 0.57 to 0.36; every attempt in states S37 to S52 inherited it. Which of the two changes did it is not separated |  |
| E68 | Range test | S47 | panel N47 | F2 of the sweep: the panels tied the fall in repeat completion (0.57 to 0.36) to E37's recall changes, and × 0.2 is a drug-induced cut used as the normal drive | Mossy drive at recall × 0.2 to × 1, static competition | **CA3 at recall:** exact copies 0.58 to 0.67; repeat stand-ins 0.44 to 0.30; lures (0.6 to 0.7) 0.33 to 0.17; foils 0.13 to 0.10 | Ruled out as the completion fault: a stronger drive separates more and completes less. The 0.57 to 0.36 drop stays open (dynamics or perforant × 3) |  |
| E72 | Range test | S47 | panel N47 | F5 of the sweep: E66 found only plateau cells bound; the source search gave the recorded range of one-viewing binding (1.02% to 2.13% per spike, 2 to 27 spikes, plateau 0.05 to 0.09) | Potentiated record rebuilt across that range, static competition | **CA3 at recall:** exact copies 0.61 (low ends) to 0.83 to 0.87 (top ends); repeats at 0.8 kept 0.42 to 0.58; lures 0.21 to 0.28; pattern pairs potentiated 0.08 to 0.77 | Partly: completion reaches the recorded 0.8 only at the top edge of the recorded range; varied repeats gain less; dynamics untested |  |
| E73 | Run (check) | S47, top-edge binding at recall | panel N47 | E72 worked in static competition; E42 had found the dynamics ignore which pairs are potentiated, so check the dynamics before anything else changes | Recurrent weights rebuilt at plateau 0.09, f 0.737, recall only, one list per level | **CA3 at recall:** exact copies 0.41 to 0.49 (overlap 0.07) and 0.38 to 0.39 (0.19); cells firing 62 to 71 and 70 to 78; foils unchanged | Partly: the dynamics pass on about half the gain at low overlap, almost none at high overlap; the competition rule is the next link |  |
| E74 | Run (measure) | S47, unchanged | panel N47 | Saved files show the dynamics recall less than feedforward input alone (0.41 against 0.62); static competition matches the dynamics only at a recurrent output of about 4 per cell, so measure that output before choosing between scale (spread of random wiring) and timing | Hook on the recall window: spikes per joined cell, athorny share, static competition at the measured output, one list per level (`docs/e74_protocol.md`) | **CA3 at recall:** 1.6 spikes per joined cell, no athorny cells; static competition at that output keeps 0.54 and 0.49 against the dynamics' 0.41 and 0.39; only 0.61 to 0.64 of joined cells are among the 68 most driven by input | Scale of the random wiring ruled out as the dynamics' loss (H1 failed); the dynamics reorder cells away from their input; next link: membrane time, join rule, adaptation or the rate rule's division by rheobase |  |
| E75 | Run (measure) | S47, unchanged | panel N47 | E74: the dynamics reorder cells away from their input; the rate rule divides input by each cell's rheobase (log-sd 0.73) while static competition subtracts it | Same hook; rank thorny cells by (input − h) / rheobase over a grid of h, compare with the joined cells; save captured tensors for offline links (`docs/e75_protocol.md`) | **CA3 at recall:** input about 29 × rheobase, c 0.24 to 0.27; joined cells have about half the typical rheobase; best ratio ranking agrees with joined cells at 0.68 and 0.67 (static rule 0.62) and recalls 0.51 to 0.52 against the dynamics' 0.41 to 0.39 | Predictions 1 and 2 failed, 3 held: rheobase biases joining but a third of joined cells follow no ranking of input; next link is timing within the window (first-spike times, membrane time, join rule, adaptation) |  |
| E76 | Arithmetic (offline) | S47, unchanged | panel N47 | E75: a third of joined cells follow no static ranking; recall starts from the perforant-only steady state while study starts from silence, so perforant input has a head start at recall | Rank thorny cells by input weighted by its mean share over the window (perforant 1.0, mossy 0.86, single 0.33, feedforward inhibition 0.30) from E75's captures; grid of dentate weight (`docs/e76_protocol.md`) | **CA3 at recall:** time-weighted ranking agrees with joined cells at 0.85 and 0.83 (static weights 0.68, 0.67); best dentate weight 0.3 to 0.4 (filters 0.33 to 0.39); its exact copies recall 0.42 and 0.40 against the dynamics' 0.41 and 0.39; dentate input at full weight would give 0.51 to 0.52 | All three predictions held (grade B): the perforant head start from the recall start state is the dynamics' loss; the start state is an assumed part; next link: recorded timing of perforant and dentate input to CA3 within theta, then recall from silence as at study |  |
| E77 | Run (check a link) | S47 with recall started from silence, as at study (check only, no model change) | panel N47 | E76: the perforant head start from the recall start state explains which cells join; the same arithmetic predicts exact copies 0.50 and 0.52 from silence | Recall from the silent state study uses, recall gain unchanged, one list per level (`docs/e77_protocol.md`) | **CA3 at recall:** from silence 42 and 45 cells join (S47 start 62, 70); share of joined cells that are stored 0.62 and 0.55 (S47 start 0.45, 0.38); exact copies 0.38 and 0.36 (0.41, 0.39); silence-weighted ranking at the observed counts predicts 0.39 and 0.40, agreement 0.84 and 0.81 | Predictions 2 and 3 held, 1 not scored (count outside 50 to 90); grade B: selection improves from silence, the level falls because the recall gain was fitted for the old start; next link: refit the recall gain for the silent start (predicted exact copies about 0.53, 0.52), and read the recorded input timing in full text |  |
| E78 | Run (check a link) | S47 with recall from silence and the recall gain fitted on recall to 68 cells (check only) | panel N47 | E77: from silence selection improves but 42 to 45 cells join; the recall gain was fitted on study dynamics, never on recall | Bisect a multiplier on the in-force recall gain so 68 cells join on average, rerunning only the captured recall window (`docs/e78_protocol.md`) | **CA3 at recall:** fitted m 0.80 and 0.83; exact copies 0.46 and 0.42 (S47 0.41, 0.39); stored share of joined 0.43 and 0.40; of about 32 extra cells only 6 are stored; count rises from 35 at m 1 to 814 at m 0.5 | Prediction 1 held, 2 and 3 failed (grade B): the extra cells come in through recurrent input, not feedforward ranking; silence start plus refit gains only 0.03 to 0.05; next link: binding of the stored pattern's own recurrent weights (F5) |  |
| E79 | Run (check a link) | CA3 alone, synthetic patterns, model wiring rule (check only) | none | F5 chain: a stored cell is held only if nearly all its pattern inputs are potentiated; d' = 5.8 f √(N/3,400) predicts binding against size | Grid of CA3 size (3,400, 10,000, 21,500), plateau share (0.09, 0.30, 0.70) and per-event share (0.0785, 0.164): d', first-round and held keep (`docs/e79_protocol.md`) | **CA3 alone:** held share after 8 rounds equals the plateau share from 10,000 cells up (P 0.30 gives 0.31 to 0.35 at 21,500 cells; P 0.70 gives 0.71 to 0.74); at 3,400 cells patterns fall to chance unless P is 0.70; at the recorded P 0.09 every size falls to chance; f 0.0785 or 0.164 barely matters | Predictions 1 and 4 held, 2 and 3 held at 16 of 18 settings (grade B): binding is set by the share of cells with one-event potentiation of all pattern inputs, with size as the condition; next link: recorded share of a CA3 ensemble so potentiated in one experience (plateau 0.05 to 0.09 against Arc about 0.70) |  |
| E80 | Run (check the equation) | CA3 alone, synthetic memories, model wiring rule, no plateau split (check only) | none | Binding condition r s √n ≥ 5.1, with D* 4.61 derived from the k-winners fixed point, predicts which settings hold | Grid of size (3,400, 10,000, 21,500) and strengthened share f (0.38 to 0.94) on every memory cell; measured d' and held share against the equation (`docs/e80_protocol.md`) | **CA3 alone:** measured d' within 9% of the equation at all 12 settings; held share switches between d' about 4 and 5.7 (0.16 at 3.94, 0.85 at 5.16, 0.96 at 5.71) against the derived sharp threshold 4.61 | Prediction 1 held, 2 failed at 3 of 11 scored settings, all near the threshold (grade B): the equation stands, the working threshold for 0.9 held is about 5.4, so r s √n ≥ 6.0; binding at r 4.9% still works with 6 to 11 spikes per viewing |  |
| E81 | Run (check a link) | S47 recall from silence, recurrent weights rebuilt per arm at recall; 3,400 cells and a 21,500-cell copy (check only) | panel N47 | E79 and E80 confirmed T √n ≥ 6.0 under k-winners; E73 showed the dynamics recall less than k-winners on the same weights, so check the condition in the dynamics before the model changes | Step-rule strengthening on every memory cell at recorded adult ends T 0.23 and 0.74 (0.29 shown), control (model rule) and no recurrent input, at n 68 and 430; gain fitted on recall to 2% (`docs/e81_protocol.md`) | **CA3 at recall:** 3,400 cells: T 0.23 and 0.29 recall as the model's rule (0.50, 0.46), T 0.74 adds 0.04 to 0.07; 21,500 cells: every arm with recurrent input recalls 0.00 (no recurrent input 0.48, 0.44), because athorny cells take all of the 2% of places (athorny share of joined 1.00, against 0.00 at 3,400) | Predictions 1 and 5 held, 3 failed, 2 failed at 4 of 12 (strong T, crosstalk from other memories) (grade B): at the human input count the blocker is inhibition by cell type (F17), not the binding values |  |
| E82 | Run (check a link) | S47 recall from silence, 21,500-cell copy as E81; athorny inhibition factor set per arm (check only) | panel N47 | E81: athorny cells take every place at 21,500 cells; the chain gives the need s ≥ s_A, which tends to 0.15 / 0.04 = 3.75 where recurrent input dominates, against the model's 1.83 and declared ends 0.92 and 3.66 | Part a: drive budget by cell type at E81's state; part b: factor 0.92 and 3.66, control and T 0.29, both levels, gain fitted to 2%; part c: bisection only if the ends bracket (`docs/e82_protocol.md`) | **CA3 at recall (21,500 cells):** athorny cells take every place up to s 2.23 and none from 2.29 (s* 2.26); above it exact copies 0.47 and 0.40 (model rule), 0.53 and 0.45 (T 0.29); budget: athorny recurrent input onto athorny cells 3.92 times that onto thorny, 0.98 of their excitation. **Recorded inhibition, athorny over thorny:** 0.52 and 0.91 functional (B), 1.83 to 2.08 synapse counts (C) | Predictions 1 to 5 and 7 held, 6 at 3 of 4, 8 failed (s* 2.26 against 2.65 to 3.59; recall from silence is a race at onset) (grade B): the model needs 2.26, functional recordings give at most 0.91, so inhibition by type is not the fix; next link: athorny excitation (recorded sEPSC 0.29 of thorny, model 1.70) |  |
| E83 | Run (check a link) | As E82, with the recurrent wiring drawn from Watson 2025 rates (declared range `rates_watson`) (check only) | panel N47 | E82: the need 2.26 under Sammons rates is outside recorded inhibition; Watson's rates give athorny cells no extra recurrent input and a loop one third as strong, so the need scales to about 0.74 | s 1.83 (control, T 0.29, both levels); s 0.52 and 0.91 (control, overlap 0.07); gain fitted to 2% (`docs/e83_protocol.md`) | **CA3 at recall (21,500 cells, Watson wiring):** s 1.83: athorny share 0.00, exact copies 0.48 and 0.39 (model rule), 0.49 and 0.40 (T 0.29); s 0.91 and 0.52: athorny share 1.00, overlap 0.00 | Predictions 1, 3, 4 held, 2 failed (need between 0.91 and 1.83, not 0.74) (grade B): under the better-supported wiring the model's own inhibition lets memory cells win; the need is still above functional recorded inhibition; recall is limited by binding (d' 4.4 to 4.8) |  |
| E84 | Run (check a link) | As E83: Watson wiring, s 1.83 (check only) | panel N47 | E83: thorny memory cells win under Watson wiring at the model's inhibition, recall 0.48 to 0.49; only T 0.74 gives d' above 5.4 at 21,500 cells | T 0.74 and 0.23, the declared ends of recorded adult strengthening, both levels (`docs/e84_protocol.md`) | **CA3 at recall (21,500 cells, Watson wiring, s 1.83):** T 0.74 (d' 8.8, 7.8): exact copies 0.56 and 0.44; T 0.23: 0.48 and 0.39; athorny share 0.00; stored share of joined 0.37 to 0.46 | Predictions 1, 3, 4 held, 2 failed (0.56 and 0.44 against ≥ 0.70) (grade B): binding no longer limits recall; the recall dynamics pass on little of d' 8.8, as in E73; next link: the join condition with rheobase spread |  |
| E85 | Run (check a link) | As E84: Watson wiring, s 1.83 (check only) | panel N47 | E84: recall needs d'_rec 3.54 (stored share 0.81 of 430 joined of 21,500) and has 2.0 to 2.2; the mossy drive at recall × 0.2 is a drug cut used as the normal drive, and × 1 added 0.09 to 0.12 at 3,400 cells (E68, E76) | Mossy drive at recall × 1, T 0.74 and the model rule, both levels (`docs/e85_protocol.md`) | **CA3 at recall (21,500 cells, Watson wiring, s 1.83, mossy × 1):** T 0.74: exact copies 0.88 and 0.85 (recorded 0.81); model rule 0.67 and 0.65; athorny share 0.00; foils 0.10 to 0.13 | Predictions 1, 4, 5 held, 2 and 3 failed above (grade B): the drug-cut mossy drive was the part limiting recall at human size; in the dynamics stored cells cross first and recruit the rest; next link: the CA3 lure keep ratio under × 1 (the recording × 0.2 and × 3 were set for) |  |
| E86 | Run (check a link) | As E85 (check only) | panel N47 | E85: mossy × 1 at recall recalls at the recorded level, but × 0.2 was set with the fitted entorhinal × 3 for the recorded lure keep ratio (0.72 to 1.23); E68's arithmetic puts × 1 at 0.38 to 0.62 | Lure keep ratio, mossy × 0.2 and × 1, T 0.74 and the model rule, both levels (`docs/e86_protocol.md`) | **CA3 lure keep ratio (21,500 cells, Watson wiring):** × 0.2: 0.61 to 0.65; × 1: 0.39 to 0.47 (recorded 0.72 to 1.23); lures bring back the same at both strengths (φ 0.18 to 0.27), repeats far more at × 1 (0.62 to 0.80 against 0.36 to 0.50) | Predictions 3, 4 held, 1 failed, 2 held at 0.07 and failed narrowly at 0.19 (grade B): × 0.2 no longer buys the recorded lure similarity at human size; lures need 1.5 to 1.7 times more of their source back; next link: feedforward lure overlap against the end of the window |  |
| E87 | Run (check a link) | As E85, mossy × 1 (check only) | panel N47 | E86: lures bring back φ 0.23 to 0.27 of their source against about 0.40 needed; repeats are completed and lures are not | Feedforward ranking against the full dynamics, and dynamics with no recurrent synapses, T 0.74 and the model rule, both levels (`docs/e87_protocol.md`) | **CA3 lure keep (21,500 cells, mossy × 1):** no recurrent synapses 0.26 and 0.31, full dynamics 0.27 to 0.32 (ratio 0.37 to 0.47); the loop scales repeats and lures alike; static ranking by input over rheobase recovers only 0.15 of a repeat | Predictions 2 and 4 failed with the static ranking (an unusable stand-in, as E75); read from the no-recurrent arm (grade B): the lure's recall is lost in the inputs, as one sparse threshold with exact-copy repeats must lose it (ratio 0.44 by arithmetic); next link: repeats as variable as recorded (E88) |  |
| E88 | Run (check a link) | As E85, mossy × 1, with E71's repeat variability (check only) | panel N47 | E87: lure keep is set by the inputs; with exact-copy repeats one sparse threshold gives ratio 0.44; with repeats keeping R the arithmetic gives 0.68 (R 0.8) and 0.75 (R 0.67) | R 0.8 and 0.67 (E71's recorded ends), T 0.74 and the model rule, both levels (`docs/e88_protocol.md`) | **CA3 at recall (21,500 cells, mossy × 1, recorded repeat variability):** exact copies 0.44 and 0.45 (R 0.8, T 0.74), 0.27 and 0.30 (R 0.67); model rule 0.21 to 0.35; keep ratio 0.37 to 0.53, × 0.92 to × 1.13 of E86 | Predictions 2 and 4 held, 1 and 3 failed (grade B): with the dentate input at full strength CA3's input is the DG's code, and the model's random sparse DG loses a variable repeat's similarity as it loses a lure's (F7: recorded granule cells repeat more reliably than their input); next link: what the DG must do, from recordings |  |

**Do not try again:** scaling recurrent strength, inhibition gain, network size or pattern sparsity on their own (E41 to E44, E66). Raising athorny cells' share of the pooled inhibition above the recorded values to make recall work (E82: needed 2.26, functional recordings 0.52 to 0.91).

**Also found from the panels:** repeat completion was 0.57 before E37's recall changes and 0.36 after, on the same inputs; the cut to the mossy drive at recall (× 0.2, ledger 4.12, a drug-induced cut used as the normal drive) is the first suspect, and the panels cannot separate it from the perforant × 3.

**Next link:** the recorded share of CA3 cells bound in one brief experience (plateau probability per viewing, potentiated share per cell without a plateau), and whether CA3 completes after one 2-second viewing at all. The 0.81 target comes from a 6-minute exposure.

## P2. Repeats are shown as exact copies

**Status:** parked on P1. Checklist: entorhinal input. Ledger 2.10, contradicted.

**Wrong outcome:** with repeats that keep 0.8 of their code, lures called old rise from about 0.40 to 0.55 to 0.58 (people 0.40), and repeats are never called "new" (people 0.04).

**Current explanation (revised after E67):** E60 left lures at their recorded keep while lowering repeats, but the recorded keep is a share of a repeat's similarity. With both scaled, repeats varying inside the recorded range keep people's answers at overlap 0.07 (E67). At overlap 0.19 lures are not recalled and come out "new", which is P1. Earlier: the DG's support signal rises steeply only above 0.95 of the code kept (E60). The recorded DG makes repeats more reliable than its input (0.8 in, about 0.9 out); the model's makes them less (0.8 in, 0.59 out) (E62). The mechanism that would pull a close match the rest of the way is CA3 completion, which fails (P1).

| Exp | Kind | State | Measured before | Why tried | Tried | Result, by node | Verdict | Tried again |
|---|---|---|---|---|---|---|---|---|
| E14 | Arithmetic | S10 | panel N10 | E13 ruled out CA3 parts; the remaining question was whether the lure signal was weak or the repeats too uniform | Why lures are not called old | **CA1 signal:** Repeats vary too little, not a weak lure signal | Cause found (early form) |  |
| E38 | Arithmetic | S38 | panel N38 | E38's predictions held but the lists did not test the circuit; it asked what repeats and bins would have to be | What repeats and bins would need, against recordings | **Input:** Recorded repeats vary far more than exact copies; all nodes in panel N38 | Confirms |  |
| E39 | Arithmetic | S38 | panel N38 | Removing CA3 or the DG cost nothing; the question was why every lesion arm gave the same answers | Every lesion arm on saved lists | **CA1 signal, every arm:** No arm changes the signal; the lists never needed CA3 | Cause found |  |
| E59 | Arithmetic | S38 | panel N38 | E58 said BR's CA1 lesion needs a noisy CA1 output; first check the model's own CA1 signal | CA1 signal discriminability | **CA1 signal:** Repeats separate from foils 5 to 16 times better than people's | Confirms |  |
| E60 | Arithmetic | S52 | panel N52 | E59 named exact repeats as the first change; saved lures with keep 0.8 could stand in for varied repeats without a run | Saved lures as stand-ins for repeats at 0.8 | **Answers:** Lure match lost (lures old 0.55 to 0.58) | Failed (fix cannot go in alone) |  |
| Sources | Search | none | none (source search) | E60 left two options: entorhinal repeats far more stable than 0.8, or a DG too sharp; recordings decide | Repeat reliability in entorhinal cortex and DG | **Recordings:** Entorhinal 0.18 to 0.40 run to run, DG 0.30 to 0.54; DG above its input (B) | Target found |  |
| E61 | Range test | S47 | panel N47 | Learning at entorhinal-to-granule synapses is the simplest way a DG could steady a repeat | Learning at entorhinal-to-granule synapses, p 0 to 16 | **DG:** Steadies repeats and lures alike at overlap 0.07; collapses at 0.19 | Ruled out |  |
| E62 | Arithmetic | S52 | panel N52 | After E61, the requirement needed numbers before any other mechanism | What the DG must do | **DG, required:** Repeat 0.73 to 0.84 of its granule cells, lure at most 0.36 | Requirement set |  |
| E63 | Range test | S47 | panel N47 | E62 asked for a step with a threshold; the DG's mossy cell loop was a known associative loop | A DG loop with a threshold, strength 1 to 16, threshold 0 to 0.5 | **DG:** Threshold near 0.5 works at both overlaps | Worked on paper |  |
| Sources | Search | none | none (source search) | E63 works only if the real loop is associative with a threshold | Mossy cell loop against recordings | **Recordings:** Its potentiation does not need the granule cell to fire; inhibitory at rest; axons go to distant granule cells | Ruled out (as the mechanism) |  |
| E64 | Range test | S47 | panel N47 | A recorded alternative at the same synapses: potentiation of active inputs with depression of silent ones | Learning at granule synapses with depression of silent inputs | **DG:** Never sharpens; strong depression destroys exact copies | Ruled out |  |
| E67 | Arithmetic | S52, background input | panel N52 | F1 of the sweep: real presentations carry background input (design rule 1), and the recorded lure keep turned out to be a share of a repeat's similarity, so lures had been too similar whenever repeats varied | Repeats at R 0.5 to 1.0 of their code, lures at keep × R, saved items resampled by keep | **Answers (overlap 0.07, keep 0.68, R 0.8):** repeats 0.88 / 0.12 / 0.01, lures 0.47 / 0.47 / 0.07, foils 0.04 / 0.13 / 0.83 (people 0.81 / 0.12 / 0.04, 0.40 / 0.48 / 0.08, 0.03 / 0.12 / 0.82). **Answers, no DG:** lures 0.85 / 0.00 / 0.16 (BL 0.75 / 0.125 / 0.125). **Overlap 0.19:** lures "new" 0.33 | Worked at overlap 0.07; failed at 0.19 (points to F5). E60's conclusion withdrawn |  |
| E71 | Run | S52, background input (R 0.67 and 0.8) | panel N52 | E67's resampling said background input keeps people's answers at overlap 0.07; a run checks the resampling's assumption (an item at keep k behaves the same whatever its type) | Repeats keep R × (1 + 0.197 z), lures T × R; R at both recorded ends; 96 lists per condition, evaluation seeds 500 to 509; predictions in `docs/e71_protocol.md` | **Answers (overlap 0.07, R 0.8):** repeats 0.87 / 0.13 / 0.01, lures 0.46 / 0.47 / 0.07, foils 0.04 / 0.12 / 0.85; **no DG:** lures 0.85 / 0.00 / 0.15; **overlap 0.19:** lures new 0.32 (R 0.8), 0.51 (R 0.67); all nodes in panel N71 | Worked: all three predictions held (largest difference 0.02) |  |

**Do not try again:** dentate input-synapse learning in either form (E61, E64); the mossy cell loop (sources).

**Next link:** varied repeats after P1, rerunning the E52 test.

## P3. Dentate gyrus lesions against patients

**Status:** whole-DG removal matches patient BL in direction; partial loss open. Checklist: dentate gyrus.

**Wrong outcomes:** half the DG removed changes nothing (BL, about half lost: lures 75 / 12.5 / 12.5; model with half lost: as intact). BL calls foils old 17% against 4% in controls; the model without the DG gives 0% to 5%.

| Exp | Kind | State | Measured before | Why tried | Tried | Result, by node | Verdict | Tried again |
|---|---|---|---|---|---|---|---|---|
| E39 | Arithmetic | S38 | panel N38 | DG removal cost the model nothing; the readout was the first suspect | Signal R1 under DG removal | **CA1 signal:** R1 cannot give BL's error by construction | Ruled out (readout) |  |
| E40 | Run | S40 | panel N38 | E39 said a readout of CA3's retrieval strength would let CA3 and the DG matter | Retrieval-strength readout B | **Answers, no DG:** DG removal turns lures "new", not "old" | Failed |  |
| E41 | Arithmetic, probes | S40 | panel N38 | E40's lesion went the wrong way; worked backwards from BL's answers to what CA3 would need | What BL's answers need under the gated rule | **CA3 at recall, no DG:** Out of reach at the model's size | Failed |  |
| E44 | Comparison | S40 | panel N38 | Before changing the no-DG arm, check it against recordings after DG loss | No-DG arm against recordings after DG loss | **CA3 at recall, no DG:** Fewer active cells and distinct patterns as recorded; similar contexts stay apart where recorded they overlap | Partly |  |
| E46, E47 | Arithmetic, run | S38, then S47 | panel N38 | Ledger review found 710 perforant synapses per CA3 cell where the rat has 3,750 | Perforant synapses at the rat's count, measured potentiation | **CA3 at recall:** CA3 keeps the recorded lure similarity; all nodes in panel N47 | Worked (for that check) |  |
| E48 | Arithmetic | S47 | panel N47 | Forward probes E41 to E46 had failed; the backward chain from BL's answers was started instead | Back from BL's answers | **Decision:** The failing part is the assumed meaning of "similar" | Cause found |  |
| E49 | Run | S47 | panel N47 | E48 said "similar" needs a signal that the recalled memory is not this picture, present with the DG and absent without | A DG support signal read in CA3 | **DG support signal:** Exists with the DG, absent without | Worked |  |
| E52, E53 | Run, unseen lists | S52 | panel N52 | The rule from E48 to E50 was found on seen lists; it had to predict unseen ones | Two-question rule | **Answers, no DG:** DG removal: lures 0.60 to 0.93 old, 0.00 to 0.01 similar; all nodes in panel N52 | Worked (direction) |  |
| E54 | Run | S52, half of DG removed | panel N52 | BL kept about half his DG; the model's lesion removed all of it | Half the granule cells removed | **Answers:** lures 0.41 / 0.58 / 0.01 and 0.39 / 0.54 / 0.07 (intact criteria), as intact; **DG:** 530 of 15,130 cells active against 600 of 30,000; all nodes in panel N54 | Failed (predicted) |  |
| E55 | Arithmetic | S52, half of DG removed | panel N52 | E54 named mossy density and strength as the likely cause | Mossy density and strength | **DG:** Survivors fire in place of the lost (530 of 600) | Ruled out (as the cause) |  |
| E56 | Arithmetic | S52 | panel N52 | His injury may have taken inhibitory cells, making the remaining DG less sparse | Less sparse DG | **DG to CA3:** Mossy stage separates at every firing level | Ruled out |  |
| Sources | Search | none | none (source search) | No source in the notes measured a graded DG loss | Graded DG loss | **Recordings:** Lure discrimination falls with DG volume (Hanert 2019, Dillon 2017, B) | Target found |  |
| E57 | Arithmetic | S52 | panel N52 | The sources said loss is graded; the model needed a way for partial loss to matter | What a graded lesion needs | **DG to CA3, required:** Three assumed changes together; one setting fits at overlap 0.19, none at 0.07 | Open |  |

**Do not try again:** mossy density or strength, DG sparseness, for the half lesion (E55, E56).

**Next link:** after P1 and P2, how surviving granule cells respond to loss (no recorded value yet; Mody 1995 not readable).

## P4. CA1 lesion against patient BR

**Status:** cause found. Checklist: CA1.

**Wrong outcome:** BR, CA1 about 57% smaller, calls 42% of repeats and 68% of lures "new"; the model with 57% of CA1 removed does not change.

| Exp | Kind | State | Measured before | Why tried | Tried | Result, by node | Verdict | Tried again |
|---|---|---|---|---|---|---|---|---|
| E39 | Arithmetic | S38 | panel N38 | Every lesion arm was scored together on saved lists | 57% of CA1 removed, saved lists | **CA1 signal, CA1 partial:** Signal for repeats 0.97 against 0.98 intact | Failed |  |
| E58 | Arithmetic | S52 | panel N52 | BR's printed answers became available (Mitchnick 2024); the CA1 lesion was next on the lesion list | BR's loss of discriminability | **Answers, patient:** × 0.72 (repeats), × 0.58 (lures), around √0.43 = 0.66 | Cause found: recall must be read through CA1 with per-cell noise |  |
| E59 | Arithmetic | S38 | panel N38 | Before adding noise, check how clean the model's CA1 signal already is | The model's CA1 discriminability | **CA1 signal:** Lesion costs lures 4% against BR's 42%; repeats far too clean | Cause found: P2 first |  |

**Next link:** after P2, recorded trial-to-trial variability of CA1 cells.

## P5. Lures called old do not fall with similarity

**Status:** open. Checklist: behaviour.

**Wrong outcome:** lures old by bin 0.43 to 0.40 (model), 0.66 to 0.18 (people).

| Exp | Kind | State | Measured before | Why tried | Tried | Result, by node | Verdict | Tried again |
|---|---|---|---|---|---|---|---|---|
| E16 | Arithmetic | S10, photographs as input | panel N10 | Drawings might be too unlike everyday objects; photographs could give closer lures | Photographs in an object network | **Input:** Lure overlaps 0.11 to 0.94; the model would need about 0.97 | Ruled out |  |
| E31 | Arithmetic | S11 | no node panel (familiarity module runs use another file layout); see the result file | No recording gives the rule that combines recollection and familiarity, so the published rules were compared | Five published combination rules | **Answers:** None gives the gradient, the lesion result and a rising ROC together | Failed |  |
| E50 | Arithmetic | S52 | panel N52 | Under the two-question rule, familiarity answers the recalled lures that are not flagged; it could carry the gradient | Familiarity for the gradient | **Familiarity, required:** Supplies lures old, not their gradient | Failed |  |
| E51 | Arithmetic | S52 | panel N52 | E50's needed familiarity values fell steeply; a curve through recorded points might give them | Familiarity curve from recorded points | **Familiarity:** Two-thirds of the gradient if bins were sorted by similarity; the lists order bins at 0.20 of a full ordering | Cause found (in part) |  |
| E69 | Arithmetic | S52 | panel N52 | F4 of the sweep: E51 said the lists order the bins at 0.20 of a full ordering; people's ratings of 32 Set 1 pairs became available | Vision network similarity against rated dissimilarity | **Input:** Spearman −0.17 to 0.08 (people's ratings against bins 0.52 to 0.58) | Cause found: the input's pair similarity is unrelated to people's |  |
| E70 | Arithmetic | S52, background input | panel N52 | With the cause found, rank the rated pairs by perception and redo the gradient | 32 rated pairs ranked by ratings, keep × R, line familiarity | **Answers:** lures old by bin 0.58, 0.50, 0.43, 0.40, 0.33 at R 0.8 (people 0.66 to 0.18; vision ranking 0.43 to 0.40) | Partly: half the gradient |  |

**Next link:** how the vision network's similarity tracks the MST bins, from the saved per-pair file.

## P6. Familiarity is computed, not built

**Status:** open. Checklist: beyond the hippocampus.

| Exp | Kind | State | Measured before | Why tried | Tried | Result, by node | Verdict | Tried again |
|---|---|---|---|---|---|---|---|---|
| E11 to E11c | Runs, arithmetic | S11 | no node panel (familiarity module runs use another file layout); see the result file | People's false "old" answers to lures need a familiarity route; perirhinal cortex is where it is recorded | Perirhinal familiarity module beside the hippocampus | **Familiarity:** Results in `results/e11*.md`; not re-read for this table | Open |  |
| E12 | Arithmetic | S11, measured entorhinal layer | panel N12 | Familiarity gave too few false "old" answers; the question was how similar lures must stay at its input | Lure overlap familiarity needs | **Input:** Similar drawings must stay similar; the measured layer II keeps too little | Failed |  |
| E17 to E24 | Sources, arithmetic, runs | S11 | no node panel (familiarity module runs use another file layout); see the result file | Each step tried the next recorded part of the familiarity route: depression at study, the firing rule, selectivity, the input from IT | Depression at study, firing rules, selectivity, a TE stand-in | **Familiarity:** Shared depression spreads foils; a code matched to recorded IT gives patients' separation at 30 pictures | Partly |  |
| E25 to E30 | Sources, runs | S11 | no node panel (familiarity module runs use another file layout); see the result file | Recorded IT and perirhinal neurons replaced stand-ins, with their single-trial noise | Recorded IT and perirhinal decrements, trial noise | **Familiarity:** Reaches people's lure answers only far stronger than patients' familiarity | Failed |  |
| E36 | Arithmetic | S34 | panel N34 | With E34's input, three rules over measured familiarity could still give people's answers | Three rules over measured familiarity | **Answers:** No rule gives young adults' lure answers | Failed |  |
| E51 | Arithmetic | S52 | panel N52 | The lure familiarity rule had no source; checked against the recorded repeat strength | Lure familiarity scaled by keep | **Familiarity:** Gives repeats 1.00 against the recorded 1.42 | Contradicted |  |

**Next link:** a perirhinal module built from `results/source_data/perirhinal.md`, after P1 to P5.

## P7. Decision rule for old, similar and new

**Status:** works on unseen lists; rests on P2.

| Exp | Kind | State | Measured before | Why tried | Tried | Result, by node | Verdict | Tried again |
|---|---|---|---|---|---|---|---|---|
| E31 | Arithmetic | S11 | no node panel (familiarity module runs use another file layout); see the result file | No recording gives the combination rule; compare the published ones on the same signals | Five combination rules | **Answers:** Lesion result favours recollection threshold with familiarity fallback | Partly |  |
| E37 | Run | S37 | panel N37 | E36 found no rule with measured values; one fitted value was allowed and declared | One fitted value | **Answers:** Close to people in one input condition; all nodes in panel N37 | Partly |  |
| E40 | Run | S40 | panel N38 | E39 showed the old readout ignored the circuit | Retrieval-strength readout | **Answers:** CA3 and DG matter; DG removal gives "new" | Failed (for the lesion) |  |
| E48 to E50 | Arithmetic | S52 | panel N52 | The backward chain from BL's answers named "similar" as recall plus a detected difference | Recalled, then old or similar by a DG signal | **Answers:** Fits saved lists | Worked (post hoc) |  |
| E52, E53 | Runs, unseen lists | S52 | panel N52 | A post hoc rule is a hypothesis; the test is unseen lists with predictions written first | Same rule, criteria from background lists | **Answers:** 16 of 16 predictions held; all nodes in panel N52 | Worked, with exact-copy repeats |  |
| E58 | Arithmetic | S52 | panel N52 | BR's answers gave an independent check of the rule's order | Order of the rule against BR | **Answers, patient:** Familiarity did not rescue her unrecalled repeats: recall first, as the rule says | Supports |  |

## P8. Entorhinal input statistics and lure similarity

**Status:** mostly built from recordings, with unit differences (ledger section 2).

| Exp | Kind | State | Measured before | Why tried | Tried | Result, by node | Verdict | Tried again |
|---|---|---|---|---|---|---|---|---|
| E12 | Run | S11, measured entorhinal layer | panel N12 | The vision code's overlap between drawings was far above recorded entorhinal overlap | A measured entorhinal layer | **Input:** Recorded overlap between drawings; almost no lures called old | Partly |  |
| E34 | Run | S34 | panel N34 | To feed the hippocampus input with recorded statistics instead of a vision code | Synthetic codes with recorded statistics | **Answers:** Repeats old, lures similar, graded by similarity; all nodes in panel N34 | Partly |  |
| E35 | Arithmetic | S34 | panel N34 | E34's DG and CA3 kept less lure similarity than recorded hippocampal units | DG and CA3 at their recorded ends | **DG and CA3:** Model keeps less lure similarity than recorded; part of the gap is how active cells are counted | Partly |  |
| E38 | Run | S38 | panel N38 | E37 had used the binary lure keep; the graded recorded measure (0.59, 0.68) had never been run | Graded recorded lure keep (0.59, 0.68) | **Answers:** Predictions held; the lists do not test the circuit; all nodes in panel N38 | Partly |  |
| E46, E47 | Arithmetic, run | S38, then S47 | panel N38 | The perforant count was a scaled share, not the rat's count, and potentiation was fitted above every recording | Perforant synapses at the rat's 3,750, measured potentiation | **CA3 at recall:** CA3 keeps 0.89 to 1.05 of IT's lure similarity (recorded 0.72 to 1.23); all nodes in panel N47 | Worked |  |

## P9. One-shot storage in CA3

**Status:** built (E10); merged into P1 after E66.

| Exp | Kind | State | Measured before | Why tried | Tried | Result, by node | Verdict | Tried again |
|---|---|---|---|---|---|---|---|---|
| E1 to E9 | Runs | S1 | no node panel; see the result files | Replace the parts of an earlier hippocampal model (AHA) that have no counterpart in the brain with local, one-shot rules, then test on the MST | Local learning rules, settling, one-shot CA1, the MST on drawings | See the index | Superseded by E10 |  |
| E10 | Runs, amendments 1 to 25 | S10 | panel N10 | Build CA3 from measured parts only, one amendment per part whose recorded value replaced a stand-in | Measured CA3 parts, plateau rule, spiking cells, cortical inhibition | **CA3 at study:** Distinct stored patterns; candidate `cand_p0.30` | Worked (storage); plateau probability later contradicted |  |
| E66c | Arithmetic | S47 | panel N47 | P1's chain asked what the plateau rule actually binds | What the plateau rule binds | **CA3 recurrent weights:** Only plateau cells, 30% of a pattern | Cause of P1 |  |
