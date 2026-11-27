# Experiment tracker

Every problem the model has, what was tried on it, what worked and what did not. Problems follow the items of `docs/checklist_regions.md`. The full list of experiments, with dates and commits, is `docs/experiment_index.md` (generated; rebuild with `scripts/build_experiment_index.py`).

## How an entry is kept

Each attempt is one row, added before it runs and completed after:

| Field | What goes in it |
|---|---|
| Exp | The experiment number, as in the index |
| Kind | Arithmetic (saved results only), range test (a part across its range, to see where it breaks), run (the model, predictions written first), source search |
| Tried | The part or value, and its range |
| Result | The number that decides it |
| Verdict | **Worked** (fixed or matched), **Partly**, **Failed** (did not do what was predicted), **Ruled out** (cannot work, shown), **Superseded** (true then, overtaken by a later change), **Open** |

Each problem also keeps: its status, the wrong outcome with its number, the current explanation, what not to try again, and the next link.

Status words: **Open**, **Cause found** (the failing part is named, not fixed), **Fixed** (fixed and the matched items rerun), **Parked** (waiting on another problem).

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

| Exp | Kind | Tried | Result | Verdict |
|---|---|---|---|---|
| E12 | Arithmetic | Completion people's false "old" answers would need | Lowering the old threshold reaches 40% of lures but calls 8.8% of foils old | Failed |
| E13 | Run (probes) | Ten CA3 parts, each at both ends of its recorded range | None raises completion of similar drawings to recorded CA3's | Ruled out |
| E41 | Probe | Network twice as large | No change | Ruled out |
| E42 | Arithmetic, probe | Random wiring spread shrunk to human size; potentiated share up to 1.0 | No change under pooled inhibition | Ruled out (under pooled inhibition) |
| E42 | Range test | Strict competition, 68 winners | Up to 0.77 of a repeat's pattern at twice the model's potentiated share | Partly |
| E43 | Probe | k-winners at recall, k 68 and 34 | Repeats rise (B 0.37 to 0.55); without the DG every item falls into one shared state | Partly |
| E41 | Probe | Patterns at 1% instead of 2% | No change | Ruled out (under pooled inhibition) |
| E44 | Arithmetic, probe | Recall inhibition gain × 3 and × 10 | Fewer cells join (37 to 4); own-pattern overlap 0.51 to 0.59; retrieval strength B falls | Failed |
| E45 | Arithmetic | Gamma-cycle E%-max rule | 2 to 22 cells fire, not the stored ones; at most 0.31 of a pattern | Ruled out (on these inputs) |
| E65 | Arithmetic | Recall overlap by similarity, saved lists | Rises evenly from 0.22 to 0.41, no step | Confirms the fault |
| E66 | Range test | Recurrent output 0 to 4 per cell, learned part × 1 to × 4, k 68 and 34, athorny excluded, in-degree removed | Recurrent input never improves recall; more of it lowers recall and raises foils | Ruled out (strength alone) |
| E66c | Arithmetic | A stored pattern as the starting state, learned weights only | Keeps 0.11 to 0.20 of itself | Cause found |

**Do not try again:** scaling recurrent strength, inhibition gain, network size or pattern sparsity on their own (E41 to E44, E66).

**Next link:** the recorded share of CA3 cells bound in one brief experience (plateau probability per viewing, potentiated share per cell without a plateau), and whether CA3 completes after one 2-second viewing at all. The 0.81 target comes from a 6-minute exposure.

## P2. Repeats are shown as exact copies

**Status:** parked on P1. Checklist: entorhinal input. Ledger 2.10, contradicted.

**Wrong outcome:** with repeats that keep 0.8 of their code, lures called old rise from about 0.40 to 0.55 to 0.58 (people 0.40), and repeats are never called "new" (people 0.04).

**Current explanation:** the DG's support signal rises steeply only above 0.95 of the code kept (E60). The recorded DG makes repeats more reliable than its input (0.8 in, about 0.9 out); the model's makes them less (0.8 in, 0.59 out) (E62). The mechanism that would pull a close match the rest of the way is CA3 completion, which fails (P1).

| Exp | Kind | Tried | Result | Verdict |
|---|---|---|---|---|
| E14 | Arithmetic | Why lures are not called old | Repeats vary too little, not a weak lure signal | Cause found (early form) |
| E38 | Arithmetic | What repeats and bins would need, against recordings | Recorded repeats vary far more than exact copies | Confirms |
| E39 | Arithmetic | Every lesion arm on saved lists | No arm changes the signal; the lists never needed CA3 | Cause found |
| E59 | Arithmetic | CA1 signal discriminability | Repeats separate from foils 5 to 16 times better than people's | Confirms |
| E60 | Arithmetic | Saved lures as stand-ins for repeats at 0.8 | Lure match lost (lures old 0.55 to 0.58) | Failed (fix cannot go in alone) |
| Sources | Search | Repeat reliability in entorhinal cortex and DG | Entorhinal 0.18 to 0.40 run to run, DG 0.30 to 0.54; DG above its input (B) | Target found |
| E61 | Range test | Learning at entorhinal-to-granule synapses, p 0 to 16 | Steadies repeats and lures alike at overlap 0.07; collapses at 0.19 | Ruled out |
| E62 | Arithmetic | What the DG must do | Repeat 0.73 to 0.84 of its granule cells, lure at most 0.36 | Requirement set |
| E63 | Range test | A DG loop with a threshold, strength 1 to 16, threshold 0 to 0.5 | Threshold near 0.5 works at both overlaps | Worked on paper |
| Sources | Search | Mossy cell loop against recordings | Its potentiation does not need the granule cell to fire; inhibitory at rest; axons go to distant granule cells | Ruled out (as the mechanism) |
| E64 | Range test | Learning at granule synapses with depression of silent inputs | Never sharpens; strong depression destroys exact copies | Ruled out |

**Do not try again:** dentate input-synapse learning in either form (E61, E64); the mossy cell loop (sources).

**Next link:** varied repeats after P1, rerunning the E52 test.

## P3. Dentate gyrus lesions against patients

**Status:** whole-DG removal matches patient BL in direction; partial loss open. Checklist: dentate gyrus.

**Wrong outcomes:** half the DG removed changes nothing (BL, about half lost: lures 75 / 12.5 / 12.5; model with half lost: as intact). BL calls foils old 17% against 4% in controls; the model without the DG gives 0% to 5%.

| Exp | Kind | Tried | Result | Verdict |
|---|---|---|---|---|
| E39 | Arithmetic | Signal R1 under DG removal | R1 cannot give BL's error by construction | Ruled out (readout) |
| E40 | Run | Retrieval-strength readout B | DG removal turns lures "new", not "old" | Failed |
| E41 | Arithmetic, probes | What BL's answers need under the gated rule | Out of reach at the model's size | Failed |
| E44 | Comparison | No-DG arm against recordings after DG loss | Fewer active cells and distinct patterns as recorded; similar contexts stay apart where recorded they overlap | Partly |
| E46, E47 | Arithmetic, run | Perforant synapses at the rat's count, measured potentiation | CA3 keeps the recorded lure similarity | Worked (for that check) |
| E48 | Arithmetic | Back from BL's answers | The failing part is the assumed meaning of "similar" | Cause found |
| E49 | Run | A DG support signal read in CA3 | Exists with the DG, absent without | Worked |
| E52, E53 | Run, unseen lists | Two-question rule | DG removal: lures 0.60 to 0.93 old, 0.00 to 0.01 similar | Worked (direction) |
| E54 | Run | Half the granule cells removed | Answers as intact | Failed (predicted) |
| E55 | Arithmetic | Mossy density and strength | Survivors fire in place of the lost (530 of 600) | Ruled out (as the cause) |
| E56 | Arithmetic | Less sparse DG | Mossy stage separates at every firing level | Ruled out |
| Sources | Search | Graded DG loss | Lure discrimination falls with DG volume (Hanert 2019, Dillon 2017, B) | Target found |
| E57 | Arithmetic | What a graded lesion needs | Three assumed changes together; one setting fits at overlap 0.19, none at 0.07 | Open |

**Do not try again:** mossy density or strength, DG sparseness, for the half lesion (E55, E56).

**Next link:** after P1 and P2, how surviving granule cells respond to loss (no recorded value yet; Mody 1995 not readable).

## P4. CA1 lesion against patient BR

**Status:** cause found. Checklist: CA1.

**Wrong outcome:** BR, CA1 about 57% smaller, calls 42% of repeats and 68% of lures "new"; the model with 57% of CA1 removed does not change.

| Exp | Kind | Tried | Result | Verdict |
|---|---|---|---|---|
| E39 | Arithmetic | 57% of CA1 removed, saved lists | Signal for repeats 0.97 against 0.98 intact | Failed |
| E58 | Arithmetic | BR's loss of discriminability | × 0.72 (repeats), × 0.58 (lures), around √0.43 = 0.66 | Cause found: recall must be read through CA1 with per-cell noise |
| E59 | Arithmetic | The model's CA1 discriminability | Lesion costs lures 4% against BR's 42%; repeats far too clean | Cause found: P2 first |

**Next link:** after P2, recorded trial-to-trial variability of CA1 cells.

## P5. Lures called old do not fall with similarity

**Status:** open. Checklist: behaviour.

**Wrong outcome:** lures old by bin 0.43 to 0.40 (model), 0.66 to 0.18 (people).

| Exp | Kind | Tried | Result | Verdict |
|---|---|---|---|---|
| E16 | Arithmetic | Photographs in an object network | Lure overlaps 0.11 to 0.94; the model would need about 0.97 | Ruled out |
| E31 | Arithmetic | Five published combination rules | None gives the gradient, the lesion result and a rising ROC together | Failed |
| E50 | Arithmetic | Familiarity for the gradient | Supplies lures old, not their gradient | Failed |
| E51 | Arithmetic | Familiarity curve from recorded points | Two-thirds of the gradient if bins were sorted by similarity; the lists order bins at 0.20 of a full ordering | Cause found (in part) |

**Next link:** how the vision network's similarity tracks the MST bins, from the saved per-pair file.

## P6. Familiarity is computed, not built

**Status:** open. Checklist: beyond the hippocampus.

| Exp | Kind | Tried | Result | Verdict |
|---|---|---|---|---|
| E11 to E11c | Runs, arithmetic | Perirhinal familiarity module beside the hippocampus | Results in `results/e11*.md`; not re-read for this table | Open |
| E12 | Arithmetic | Lure overlap familiarity needs | Similar drawings must stay similar; the measured layer II keeps too little | Failed |
| E17 to E24 | Sources, arithmetic, runs | Depression at study, firing rules, selectivity, a TE stand-in | Shared depression spreads foils; a code matched to recorded IT gives patients' separation at 30 pictures | Partly |
| E25 to E30 | Sources, runs | Recorded IT and perirhinal decrements, trial noise | Reaches people's lure answers only far stronger than patients' familiarity | Failed |
| E36 | Arithmetic | Three rules over measured familiarity | No rule gives young adults' lure answers | Failed |
| E51 | Arithmetic | Lure familiarity scaled by keep | Gives repeats 1.00 against the recorded 1.42 | Contradicted |

**Next link:** a perirhinal module built from `results/source_data/perirhinal.md`, after P1 to P5.

## P7. Decision rule for old, similar and new

**Status:** works on unseen lists; rests on P2.

| Exp | Kind | Tried | Result | Verdict |
|---|---|---|---|---|
| E31 | Arithmetic | Five combination rules | Lesion result favours recollection threshold with familiarity fallback | Partly |
| E37 | Run | One fitted value | Close to people in one input condition | Partly |
| E40 | Run | Retrieval-strength readout | CA3 and DG matter; DG removal gives "new" | Failed (for the lesion) |
| E48 to E50 | Arithmetic | Recalled, then old or similar by a DG signal | Fits saved lists | Worked (post hoc) |
| E52, E53 | Runs, unseen lists | Same rule, criteria from background lists | 16 of 16 predictions held | Worked, with exact-copy repeats |
| E58 | Arithmetic | Order of the rule against BR | Familiarity did not rescue her unrecalled repeats: recall first, as the rule says | Supports |

## P8. Entorhinal input statistics and lure similarity

**Status:** mostly built from recordings, with unit differences (ledger section 2).

| Exp | Kind | Tried | Result | Verdict |
|---|---|---|---|---|
| E12 | Run | A measured entorhinal layer | Recorded overlap between drawings; almost no lures called old | Partly |
| E34 | Run | Synthetic codes with recorded statistics | Repeats old, lures similar, graded by similarity | Partly |
| E35 | Arithmetic | DG and CA3 at their recorded ends | Model keeps less lure similarity than recorded; part of the gap is how active cells are counted | Partly |
| E38 | Run | Graded recorded lure keep (0.59, 0.68) | Predictions held; the lists do not test the circuit | Partly |
| E46, E47 | Arithmetic, run | Perforant synapses at the rat's 3,750, measured potentiation | CA3 keeps 0.89 to 1.05 of IT's lure similarity (recorded 0.72 to 1.23) | Worked |

## P9. One-shot storage in CA3

**Status:** built (E10); merged into P1 after E66.

| Exp | Kind | Tried | Result | Verdict |
|---|---|---|---|---|
| E1 to E9 | Runs | Local learning rules, settling, one-shot CA1, the MST on drawings | See the index | Superseded by E10 |
| E10 | Runs, amendments 1 to 25 | Measured CA3 parts, plateau rule, spiking cells, cortical inhibition | Distinct stored patterns; candidate `cand_p0.30` | Worked (storage); plateau probability later contradicted |
| E66c | Arithmetic | What the plateau rule binds | Only plateau cells, 30% of a pattern | Cause of P1 |
