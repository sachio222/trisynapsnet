# Experiment tracker

Every problem the model has, what was tried on it and why, what worked and what did not. Problems follow the items of `docs/checklist_regions.md`. The full list of experiments, with dates and commits, is `docs/experiment_index.md` (generated; rebuild with `scripts/build_experiment_index.py`).

## How an entry is kept

Each attempt is one row, added before it runs and completed after:

| Field | What goes in it |
|---|---|
| Exp | The experiment number, as in the index |
| Kind | Arithmetic (saved results only), range test (a part across its range, to see where it breaks), run (the model, predictions written first), source search |
| Why tried | The observation or earlier result that made this the next thing to try, and what it was expected to show |
| Tried | The part or value, and its range |
| Result | The number that decides it |
| Verdict | **Worked** (fixed or matched), **Partly**, **Failed** (did not do what was predicted), **Ruled out** (cannot work, shown), **Superseded** (true then, overtaken by a later change), **Open** |
| Retry if | The change that would make the attempt worth running again, so a ruled-out idea is reopened only for a stated reason. "No" means it is replaced for good |

Each problem also keeps: its status, the wrong outcome with its number, the current explanation, what not to try again, and the next link.

Status words: **Open**, **Cause found** (the failing part is named, not fixed), **Fixed** (fixed and the matched items rerun), **Parked** (waiting on another problem).

Rationale for experiments before E38 is taken from their result files and protocols, not from notes made at the time; where a file was not re-read for this table, the row says so.

## Problems at a glance

| ID | Problem | Status | Next link |
|---|---|---|---|
| P1 | CA3 does not complete a stored pattern | Cause found (E66) | Source search: share of CA3 cells bound by one brief viewing; CA3 completion after one viewing |
| P2 | Repeats are shown as exact copies | Parked on P1 | Varied repeats once CA3 completes |
| P3 | Dentate gyrus lesions against patients | Whole DG matched in direction; partial loss open | After P1 and P2 |
| P4 | CA1 lesion against patient BR | Cause found (E58, E59) | After P2: noisy CA1 output |
| P5 | Lures called old do not fall with similarity | Open | Per-pair similarity of MST pairs |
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

| Exp | Kind | Why tried | Tried | Result | Verdict | Retry if |
|---|---|---|---|---|---|---|
| E12 | Arithmetic | The model called almost no lures old; the question was whether more completion, or only a lower threshold, would give people's 40% | Completion people's false "old" answers would need | Lowering the old threshold reaches 40% of lures but calls 8.8% of foils old | Failed | Superseded by the two-question rule; only if the rule goes back to one signal with two thresholds |
| E13 | Run (probes) | E12 said completion, not the threshold, was short; each CA3 part with a recorded range was a candidate | Ten CA3 parts, each at both ends of its recorded range | None raises completion of similar drawings to recorded CA3's | Ruled out | After CA3 binds more than plateau cells: every part was tested on a CA3 that binds 30% of a pattern (E66) |
| E41 | Probe | Arithmetic said the recurrent signal grows with the number of pattern-mates per cell, which the 1/500 scale cuts | Network twice as large | No change | Ruled out | After binding is fixed and competition is selective: size then raises the learned signal by about √2 per doubling |
| E42 | Arithmetic, probe | A recall trace showed recurrent input was mostly unlearned wiring; human size would shrink its random spread | Random wiring spread shrunk to human size; potentiated share up to 1.0 | No change under pooled inhibition | Ruled out (under pooled inhibition) | After binding is fixed: the random spread (sd 31) then decides whether the learned input (20) can act |
| E42 | Range test | If the pooled inhibition hides the learned part, strict competition should reveal it | Strict competition, 68 winners | Up to 0.77 of a repeat's pattern at twice the model's potentiated share | Partly | After the share potentiated per viewing changes: recall under strict competition should then rise |
| E43 | Probe | E42's static test helped; sources showed one CA3 spike can fire an interneuron, so fast strong inhibition is plausible | k-winners at recall, k 68 and 34 | Repeats rise (B 0.37 to 0.55); without the DG every item falls into one shared state | Partly | After binding is fixed, or if the no-DG stored patterns stop sharing broadly driven cells |
| E41 | Probe | E42 named overlap between stored patterns (crosstalk); recorded per-event CA3 shares are about 1%, not 2% | Patterns at 1% instead of 2% | No change | Ruled out (under pooled inhibition) | If inhibition becomes selective: overlap between stored patterns then matters |
| E44 | Arithmetic, probe | Inhibition per firing cell came out at 1.6 times recurrent excitation, below recorded ratios | Recall inhibition gain × 3 and × 10 | Fewer cells join (37 to 4); own-pattern overlap 0.51 to 0.59; retrieval strength B falls | Failed | Only with a recorded form of CA3 inhibition; a gain sets how many cells fire, not which |
| E45 | Arithmetic | Sources propose that inhibition timing within a gamma cycle picks winners (E%-max rule) | Gamma-cycle E%-max rule on the model's recall inputs | 2 to 22 cells fire, not the stored ones; at most 0.31 of a pattern | Ruled out (on these inputs) | If recall's feedforward input loses its few outlier cells (for example a changed mossy drive at recall, ledger 4.12) |
| E65 | Arithmetic | E64 showed the DG cannot supply the needed step; CA3 is the circuit's associative network, so its recall curve by similarity was the next link | Recall overlap by similarity, saved lists | Rises evenly from 0.22 to 0.41, no step | Confirms the fault | After any CA3 change, as a regression check (saved lists, seconds) |
| E66 | Range test | To find what strength of recurrent input completion needs, and where it breaks | Recurrent output 0 to 4 per cell, learned part × 1 to × 4, k 68 and 34, athorny excluded, in-degree removed | Recurrent input never improves recall; more of it lowers recall and raises foils | Ruled out (strength alone) | After binding changes: recurrent strength may then help |
| E66c | Arithmetic | E66 said strength was not the issue, so the question became whether a stored pattern holds itself at all | A stored pattern as the starting state, learned weights only | Keeps 0.11 to 0.20 of itself | Cause found | After any change to the plateau rule or one-viewing potentiation: it is the direct test of P1 |

**Do not try again** unless the row's "Retry if" condition is met: scaling recurrent strength, inhibition gain, network size or pattern sparsity on their own (E41 to E44, E66).

**Next link:** the recorded share of CA3 cells bound in one brief experience (plateau probability per viewing, potentiated share per cell without a plateau), and whether CA3 completes after one 2-second viewing at all. The 0.81 target comes from a 6-minute exposure.

## P2. Repeats are shown as exact copies

**Status:** parked on P1. Checklist: entorhinal input. Ledger 2.10, contradicted.

**Wrong outcome:** with repeats that keep 0.8 of their code, lures called old rise from about 0.40 to 0.55 to 0.58 (people 0.40), and repeats are never called "new" (people 0.04).

**Current explanation:** the DG's support signal rises steeply only above 0.95 of the code kept (E60). The recorded DG makes repeats more reliable than its input (0.8 in, about 0.9 out); the model's makes them less (0.8 in, 0.59 out) (E62). The mechanism that would pull a close match the rest of the way is CA3 completion, which fails (P1).

| Exp | Kind | Why tried | Tried | Result | Verdict | Retry if |
|---|---|---|---|---|---|---|
| E14 | Arithmetic | E13 ruled out CA3 parts; the remaining question was whether the lure signal was weak or the repeats too uniform | Why lures are not called old | Repeats vary too little, not a weak lure signal | Cause found (early form) | No; reached again by E39 and E60 |
| E38 | Arithmetic | E38's predictions held but the lists did not test the circuit; it asked what repeats and bins would have to be | What repeats and bins would need, against recordings | Recorded repeats vary far more than exact copies | Confirms | If recorded repeat variability changes (a single-picture entorhinal recording) |
| E39 | Arithmetic | Removing CA3 or the DG cost nothing; the question was why every lesion arm gave the same answers | Every lesion arm on saved lists | No arm changes the signal; the lists never needed CA3 | Cause found | After any change to inputs or readout, to check that lesions matter |
| E59 | Arithmetic | E58 said BR's CA1 lesion needs a noisy CA1 output; first check the model's own CA1 signal | CA1 signal discriminability | Repeats separate from foils 5 to 16 times better than people's | Confirms | After CA1 or repeat changes |
| E60 | Arithmetic | E59 named exact repeats as the first change; saved lures with keep 0.8 could stand in for varied repeats without a run | Saved lures as stand-ins for repeats at 0.8 | Lure match lost (lures old 0.55 to 0.58) | Failed (fix cannot go in alone) | After CA3 completes (P1): the stand-in method then predicts varied repeats without a run |
| Sources | Search | E60 left two options: entorhinal repeats far more stable than 0.8, or a DG too sharp; recordings decide | Repeat reliability in entorhinal cortex and DG | Entorhinal 0.18 to 0.40 run to run, DG 0.30 to 0.54; DG above its input (B) | Target found | If a recording of entorhinal repeat reliability for single pictures appears (these are for a track) |
| E61 | Range test | Learning at entorhinal-to-granule synapses is the simplest way a DG could steady a repeat | Learning at entorhinal-to-granule synapses, p 0 to 16 | Steadies repeats and lures alike at overlap 0.07; collapses at 0.19 | Ruled out | If a recorded rule at these synapses leaves out input shared by all pictures |
| E62 | Arithmetic | After E61, the requirement needed numbers before any other mechanism | What the DG must do | Repeat 0.73 to 0.84 of its granule cells, lure at most 0.36 | Requirement set | After CA3 changes: the requirement rests on the feedforward table |
| E63 | Range test | E62 asked for a step with a threshold; the DG's mossy cell loop was a known associative loop | A DG loop with a threshold, strength 1 to 16, threshold 0 to 0.5 | Threshold near 0.5 works at both overlaps | Worked on paper | If a recording shows an associative DG loop with a threshold; or as a template for CA3 |
| Sources | Search | E63 works only if the real loop is associative with a threshold | Mossy cell loop against recordings | Its potentiation does not need the granule cell to fire; inhibitory at rest; axons go to distant granule cells | Ruled out (as the mechanism) | If new recordings show Hebbian potentiation at mossy cell synapses, or local mossy cell targets |
| E64 | Range test | A recorded alternative at the same synapses: potentiation of active inputs with depression of silent ones | Learning at granule synapses with depression of silent inputs | Never sharpens; strong depression destroys exact copies | Ruled out | If a recorded depression rule acts only on inputs shared across stored pictures |

**Do not try again** unless the row's "Retry if" condition is met: dentate input-synapse learning in either form (E61, E64); the mossy cell loop (sources).

**Next link:** varied repeats after P1, rerunning the E52 test.

## P3. Dentate gyrus lesions against patients

**Status:** whole-DG removal matches patient BL in direction; partial loss open. Checklist: dentate gyrus.

**Wrong outcomes:** half the DG removed changes nothing (BL, about half lost: lures 75 / 12.5 / 12.5; model with half lost: as intact). BL calls foils old 17% against 4% in controls; the model without the DG gives 0% to 5%.

| Exp | Kind | Why tried | Tried | Result | Verdict | Retry if |
|---|---|---|---|---|---|---|
| E39 | Arithmetic | DG removal cost the model nothing; the readout was the first suspect | Signal R1 under DG removal | R1 cannot give BL's error by construction | Ruled out (readout) | No; that readout was replaced |
| E40 | Run | E39 said a readout of CA3's retrieval strength would let CA3 and the DG matter | Retrieval-strength readout B | DG removal turns lures "new", not "old" | Failed | No; replaced by the two-question rule. Only if retrieval strength alone is used again |
| E41 | Arithmetic, probes | E40's lesion went the wrong way; worked backwards from BL's answers to what CA3 would need | What BL's answers need under the gated rule | Out of reach at the model's size | Failed | After network size or CA3 binding changes |
| E44 | Comparison | Before changing the no-DG arm, check it against recordings after DG loss | No-DG arm against recordings after DG loss | Fewer active cells and distinct patterns as recorded; similar contexts stay apart where recorded they overlap | Partly | After any CA3 or no-DG change, as a regression check |
| E46, E47 | Arithmetic, run | Ledger review found 710 perforant synapses per CA3 cell where the rat has 3,750 | Perforant synapses at the rat's count, measured potentiation | CA3 keeps the recorded lure similarity | Worked (for that check) | After any perforant change, as a regression check |
| E48 | Arithmetic | Forward probes E41 to E46 had failed; the backward chain from BL's answers was started instead | Back from BL's answers | The failing part is the assumed meaning of "similar" | Cause found | If a second DG patient is found or BL's answers are re-graded |
| E49 | Run | E48 said "similar" needs a signal that the recalled memory is not this picture, present with the DG and absent without | A DG support signal read in CA3 | Exists with the DG, absent without | Worked | After CA3 weights change: the signal is read from potentiated pairs |
| E52, E53 | Run, unseen lists | The rule from E48 to E50 was found on seen lists; it had to predict unseen ones | Two-question rule | DG removal: lures 0.60 to 0.93 old, 0.00 to 0.01 similar | Worked (direction) | After every fix, as the main regression test |
| E54 | Run | BL kept about half his DG; the model's lesion removed all of it | Half the granule cells removed | Answers as intact | Failed (predicted) | After P1 and P2, or if the DG's inhibition rule changes |
| E55 | Arithmetic | E54 named mossy density and strength as the likely cause | Mossy density and strength | Survivors fire in place of the lost (530 of 600) | Ruled out (as the cause) | If the DG's inhibition no longer lets surviving cells make up the loss |
| E56 | Arithmetic | His injury may have taken inhibitory cells, making the remaining DG less sparse | Less sparse DG | Mossy stage separates at every firing level | Ruled out | After CA3 completes (P1): a less sparse DG may then matter |
| Sources | Search | No source in the notes measured a graded DG loss | Graded DG loss | Lure discrimination falls with DG volume (Hanert 2019, Dillon 2017, B) | Target found | If a study counts surviving granule cells |
| E57 | Arithmetic | The sources said loss is graded; the model needed a way for partial loss to matter | What a graded lesion needs | Three assumed changes together; one setting fits at overlap 0.19, none at 0.07 | Open | After P1: the three changes it needs may reduce to one |

**Do not try again** unless the row's "Retry if" condition is met: mossy density or strength, DG sparseness, for the half lesion (E55, E56).

**Next link:** after P1 and P2, how surviving granule cells respond to loss (no recorded value yet; Mody 1995 not readable).

## P4. CA1 lesion against patient BR

**Status:** cause found. Checklist: CA1.

**Wrong outcome:** BR, CA1 about 57% smaller, calls 42% of repeats and 68% of lures "new"; the model with 57% of CA1 removed does not change.

| Exp | Kind | Why tried | Tried | Result | Verdict | Retry if |
|---|---|---|---|---|---|---|
| E39 | Arithmetic | Every lesion arm was scored together on saved lists | 57% of CA1 removed, saved lists | Signal for repeats 0.97 against 0.98 intact | Failed | After CA1 noise is added |
| E58 | Arithmetic | BR's printed answers became available (Mitchnick 2024); the CA1 lesion was next on the lesion list | BR's loss of discriminability | × 0.72 (repeats), × 0.58 (lures), around √0.43 = 0.66 | Cause found: recall must be read through CA1 with per-cell noise | If a second CA1 patient is found, or BR's loss is measured as cells |
| E59 | Arithmetic | Before adding noise, check how clean the model's CA1 signal already is | The model's CA1 discriminability | Lesion costs lures 4% against BR's 42%; repeats far too clean | Cause found: P2 first | After P2: CA1 loss may then show in repeats |

**Next link:** after P2, recorded trial-to-trial variability of CA1 cells.

## P5. Lures called old do not fall with similarity

**Status:** open. Checklist: behaviour.

**Wrong outcome:** lures old by bin 0.43 to 0.40 (model), 0.66 to 0.18 (people).

| Exp | Kind | Why tried | Tried | Result | Verdict | Retry if |
|---|---|---|---|---|---|---|
| E16 | Arithmetic | Drawings might be too unlike everyday objects; photographs could give closer lures | Photographs in an object network | Lure overlaps 0.11 to 0.94; the model would need about 0.97 | Ruled out | If human similarity ratings for the MST pairs, or another object network, become available |
| E31 | Arithmetic | No recording gives the rule that combines recollection and familiarity, so the published rules were compared | Five published combination rules | None gives the gradient, the lesion result and a rising ROC together | Failed | If a recording measures how recollection and familiarity combine |
| E50 | Arithmetic | Under the two-question rule, familiarity answers the recalled lures that are not flagged; it could carry the gradient | Familiarity for the gradient | Supplies lures old, not their gradient | Failed | After P1 and P2 change which lures are recalled |
| E51 | Arithmetic | E50's needed familiarity values fell steeply; a curve through recorded points might give them | Familiarity curve from recorded points | Two-thirds of the gradient if bins were sorted by similarity; the lists order bins at 0.20 of a full ordering | Cause found (in part) | If a per-pair similarity that orders MST bins better is built |

**Next link:** how the vision network's similarity tracks the MST bins, from the saved per-pair file.

## P6. Familiarity is computed, not built

**Status:** open. Checklist: beyond the hippocampus.

| Exp | Kind | Why tried | Tried | Result | Verdict | Retry if |
|---|---|---|---|---|---|---|
| E11 to E11c | Runs, arithmetic | People's false "old" answers to lures need a familiarity route; perirhinal cortex is where it is recorded | Perirhinal familiarity module beside the hippocampus | Results in `results/e11*.md`; not re-read for this table | Open | When the perirhinal module is rebuilt (after P1 to P5) |
| E12 | Arithmetic | Familiarity gave too few false "old" answers; the question was how similar lures must stay at its input | Lure overlap familiarity needs | Similar drawings must stay similar; the measured layer II keeps too little | Failed | If the entorhinal stage changes |
| E17 to E24 | Sources, arithmetic, runs | Each step tried the next recorded part of the familiarity route: depression at study, the firing rule, selectivity, the input from IT | Depression at study, firing rules, selectivity, a TE stand-in | Shared depression spreads foils; a code matched to recorded IT gives patients' separation at 30 pictures | Partly | When the perirhinal module is rebuilt from `results/source_data/perirhinal.md` |
| E25 to E30 | Sources, runs | Recorded IT and perirhinal neurons replaced stand-ins, with their single-trial noise | Recorded IT and perirhinal decrements, trial noise | Reaches people's lure answers only far stronger than patients' familiarity | Failed | Same, with the single-trial noise of any new recordings |
| E36 | Arithmetic | With E34's input, three rules over measured familiarity could still give people's answers | Three rules over measured familiarity | No rule gives young adults' lure answers | Failed | No; superseded by the two-question rule |
| E51 | Arithmetic | The lure familiarity rule had no source; checked against the recorded repeat strength | Lure familiarity scaled by keep | Gives repeats 1.00 against the recorded 1.42 | Contradicted | When familiarity is built instead of drawn |

**Next link:** a perirhinal module built from `results/source_data/perirhinal.md`, after P1 to P5.

## P7. Decision rule for old, similar and new

**Status:** works on unseen lists; rests on P2.

| Exp | Kind | Why tried | Tried | Result | Verdict | Retry if |
|---|---|---|---|---|---|---|
| E31 | Arithmetic | No recording gives the combination rule; compare the published ones on the same signals | Five combination rules | Lesion result favours recollection threshold with familiarity fallback | Partly | If a recording measures the combination rule |
| E37 | Run | E36 found no rule with measured values; one fitted value was allowed and declared | One fitted value | Close to people in one input condition | Partly | No; superseded |
| E40 | Run | E39 showed the old readout ignored the circuit | Retrieval-strength readout | CA3 and DG matter; DG removal gives "new" | Failed (for the lesion) | No; superseded |
| E48 to E50 | Arithmetic | The backward chain from BL's answers named "similar" as recall plus a detected difference | Recalled, then old or similar by a DG signal | Fits saved lists | Worked (post hoc) | No; superseded by E52 and E53 |
| E52, E53 | Runs, unseen lists | A post hoc rule is a hypothesis; the test is unseen lists with predictions written first | Same rule, criteria from background lists | 16 of 16 predictions held | Worked, with exact-copy repeats | After every fix, as the main regression test |
| E58 | Arithmetic | BR's answers gave an independent check of the rule's order | Order of the rule against BR | Familiarity did not rescue her unrecalled repeats: recall first, as the rule says | Supports | If another lesion patient with printed answers is found |

## P8. Entorhinal input statistics and lure similarity

**Status:** mostly built from recordings, with unit differences (ledger section 2).

| Exp | Kind | Why tried | Tried | Result | Verdict | Retry if |
|---|---|---|---|---|---|---|
| E12 | Run | The vision code's overlap between drawings was far above recorded entorhinal overlap | A measured entorhinal layer | Recorded overlap between drawings; almost no lures called old | Partly | No; superseded by synthetic codes (E34). Only if a vision code feeds the model again |
| E34 | Run | To feed the hippocampus input with recorded statistics instead of a vision code | Synthetic codes with recorded statistics | Repeats old, lures similar, graded by similarity | Partly | If new entorhinal statistics are recorded |
| E35 | Arithmetic | E34's DG and CA3 kept less lure similarity than recorded hippocampal units | DG and CA3 at their recorded ends | Model keeps less lure similarity than recorded; part of the gap is how active cells are counted | Partly | After DG or CA3 changes, as a regression check |
| E38 | Run | E37 had used the binary lure keep; the graded recorded measure (0.59, 0.68) had never been run | Graded recorded lure keep (0.59, 0.68) | Predictions held; the lists do not test the circuit | Partly | No; superseded by E47's model |
| E46, E47 | Arithmetic, run | The perforant count was a scaled share, not the rat's count, and potentiation was fitted above every recording | Perforant synapses at the rat's 3,750, measured potentiation | CA3 keeps 0.89 to 1.05 of IT's lure similarity (recorded 0.72 to 1.23) | Worked | After any CA3 change, as a regression check of the keep ratio |

## P9. One-shot storage in CA3

**Status:** built (E10); merged into P1 after E66.

| Exp | Kind | Why tried | Tried | Result | Verdict | Retry if |
|---|---|---|---|---|---|---|
| E1 to E9 | Runs | Replace the parts of an earlier hippocampal model (AHA) that have no counterpart in the brain with local, one-shot rules, then test on the MST | Local learning rules, settling, one-shot CA1, the MST on drawings | See the index | Superseded by E10 | No |
| E10 | Runs, amendments 1 to 25 | Build CA3 from measured parts only, one amendment per part whose recorded value replaced a stand-in | Measured CA3 parts, plateau rule, spiking cells, cortical inhibition | Distinct stored patterns; candidate `cand_p0.30` | Worked (storage); plateau probability later contradicted | If a recorded one-viewing potentiation replaces ledger 7.5 to 7.7: rerun its storage checks |
| E66c | Arithmetic | P1's chain asked what the plateau rule actually binds | What the plateau rule binds | Only plateau cells, 30% of a pattern | Cause of P1 | Same as P1's E66c |
