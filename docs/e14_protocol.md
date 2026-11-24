# E14 protocol: how much should CA1's answer weight CA3 against the direct entorhinal input, and why does an exact repeat return only 55% of its CA3 pattern?

Written on 2026-11-24, before any E14 step. This file is never edited after the first step; later changes are appended as dated additions.

E10's hippocampus (`cand_p0.30`) scores REC 0.75, LDI 0.34 and p(old | lure) 0.015 on the mnemonic similarity task; people score 0.786, 0.360 and 0.403 (Stark and colleagues 2013, Table 2, ages 20 to 39). E13 found that no measured CA3 part, at either end of its range, raises the lure signal M2 above 0.81 lure sd, against 1.39 needed and 1.69 implied by people's rates (`results/e13.md`). Two facts from E13 set up E14. With CA3 removed, so that CA1 is driven by its direct entorhinal input alone, M2 on E10's evaluation lists is 1.46, above the bar (`results/e13_arm_signal.json`). And an exact repeat, whose dentate and perforant input are identical to study, returns only 0.545 of its stored CA3 pattern. E14 asks two questions about these facts, arithmetic first.

## Terms

- **Mnemonic similarity task (MST).** People study pictures, then answer "old", "similar" or "new" to repeats, lures (similar pictures) and foils (new pictures). REC = p(old | repeat) − p(old | foil). LDI = p(similar | lure) − p(similar | foil).
- **R1.** The cosine between the code CA1 returns and the test drawing's own code. "Old" above the old threshold, "new" below the new threshold, both set on background lists (seeds 0 to 9) to people's p(old | repeat) 0.812 and p(new | foil) 0.820, pooled over seeds, by E8c's `thresholds`.
- **Closer lures.** Distorted copies of a studied drawing at five levels, C1 the most similar. Lure rates and lure sd use closer lures throughout, as E10's "close" scores do.
- **M2, M3, M4.** M2 = (mean R1 of closer lures − mean R1 of foils) / sd of R1 over closer lures; people's rates imply 1.69. M3 = (repeats − foils) / foil sd; people 2.83. M4 = (repeats − closer lures) / lure sd; people 1.13. Computed per evaluation seed and averaged, as in `scripts/e13_arm_signal.py`.
- **Schaffer collateral (SC) and temporoammonic (TA) routes.** CA1 pyramidal cells receive CA3's output through Schaffer collaterals in strata radiatum and oriens, and entorhinal layer III's output through the temporoammonic path in stratum lacunosum-moleculare.
- **E10's CA1 at recall.** A CA1 cell's drive is its count of potentiated CA3 synapses from the final CA3 state, multiplied by 1.30 if the test drawing's EC3 input also reaches the plateau rule; a cell with no CA3 input stays silent; the 0.5% most driven cells fire (`CA1Quiet`, fix 5). E10's arm `no_ca3` instead makes the test drawing's EC3 plateau cells CA1's active cells. So `intact` is CA1 run on CA3 with a TA boost, and `no_ca3` is CA1 run on TA alone.
- **CA3 completion.** The symmetric overlap |A ∩ B| / max(|A|, |B|) of a test drawing's final CA3 state with its studied drawing's stored pattern. A repeat's median is 0.545 on evaluation lists.

## Question A. The route balance

### Step A1. Answer weight, arithmetic on E10's files (no run)

1. For each item of E10's background (seeds 0 to 9) and evaluation (seeds 300 to 309) files, R1_w = w · R1_intact + (1 − w) · R1_no_ca3, for w from 0 to 1 in steps of 0.05. w is the weight CA1's answer puts on the route through CA3; w = 1 is E10, w = 0 is CA1 on TA alone.
2. For each w, thresholds are set on R1_w on background lists (item above). On evaluation lists: M2, M3, M4, REC, LDI and p(old | lure), mean and sd over seeds. Also with E10's intact thresholds held fixed, as a secondary row.
3. Check of the arithmetic: at w = 1 with fixed thresholds the scores equal E10's "r1 close" intact scores in `results/e10_candidates_scores.json` (REC 0.753, LDI 0.336, p(old | lure) 0.014), and at w = 0 with fixed thresholds E10's `no_ca3` scores (0.939, 0.237, 0.085), each within 0.001. Any difference stops A1 until it is explained.
4. Solve, by linear interpolation between grid points, for the w at which M2 is 1.39 and 1.69, and report REC, LDI and p(old | lure) there.
5. A blend of cosines is not the cosine of a blend of returned codes. The vector blend, cos(c, w·a + (1 − w)·b) for unit returned codes a and b, divides the scalar blend by sqrt(w² + (1 − w)² + 2w(1 − w)ρ), where ρ is the cosine between the two returned codes, which E10's files do not hold. The scalar blend is exact only at ρ = 1. The result reports this beside the numbers.
6. **Stop rule A1.** If no w in [0, 1] gives p(old | lure) ≥ 0.253 (E10's H4 limit) with REC and LDI each within 0.10 of people's, under background-set thresholds, the route balance as an answer weight does not close the gap, and no model run of a route balance follows from step A1. If some w does, step A2 decides whether that w lies inside a recorded range.

### Step A2. Recorded route balance (sources, no run)

7. Collected into `results/source_data/e14_sources_routes.json`, groups: `sc_ta_strength` (somatic EPSP or EPSC from SC against TA in CA1 pyramidal cells, dendritic attenuation, whether TA alone fires the cell); `sc_ta_convergence` (synapses per CA1 pyramidal cell by layer, converging CA3 and EC3 cells); `theta_phase` (theta phase of each input and of CA3 against EC3 firing: Hasselmo, Bodelón and Wyble 2002; Colgin and colleagues 2009; Brankačk, Stewart and Fox 1993; Mizuseki and colleagues 2009); `ta_alone_lesion` (CA1 and behaviour with CA3 removed or silenced: Brun and colleagues 2002; Nakashiba and colleagues 2008; Nakazawa and colleagues 2002 and McHugh and Tonegawa 2009, CA3 NR1 knockout).
8. Each recorded value is turned into an SC share of CA1 drive with the arithmetic shown, with its denominator (per synapse, per cell, per stimulated pathway) and its window (a theta cycle, a phase of a cycle). A share computed from a compound pathway stimulus against another compound stimulus is labelled as such: stimulus strength is not matched between pathways.
9. **Mapping.** The answer weight w of step A1 and an SC share of somatic drive are different quantities. A1's w maps to the share of CA1's active cells chosen by the CA3 route only if returned codes add linearly over active cells (they do: CA1's return is activity × stored traces × stored codes) and the two returned codes are aligned (item 5). The result states w beside each recorded share and never treats them as equal without this caveat.
10. **Stop rule A2.** A route-balance model change is run only if a recorded share range, with both ends from read sources, contains a value at which step A1 meets the bar of item 6. Otherwise E14 reports the needed w beside the recorded range.

### Step A3. Probe, only if step A2 passes

11. The change: CA1's drive at recall becomes s · (SC drive / mean SC drive of the active cells) + (1 − s) · (TA drive / mean TA drive of the plateau cells), with the 0.5% most driven cells firing, at the two ends of the recorded share range. On the probe list (background seed 9, list 0, closer lures), then evaluation seed 300 lists 0 and 1 with thresholds from background seed 0 lists 0 and 1, then full seeds 300 to 309. At each step it goes on only if p(old | lure) ≥ 0.253 and REC and LDI are within 0.10 of people's. The exact form is fixed in an addition before any run.

## Question B. Why an exact repeat returns only 55%

### Step B1. Attribution from E10's logs and code (no run)

12. From E10's evaluation logs (`ca3` per arm, repeats only): final cells, starting cells, completion, the step of the last change in the active set (`rounds`, of 28 steps in the 56 ms recall window), the share of repeats at a fixed point (`fixed`), the share of the final state inside DG's mossy pattern (`dg_follow`), the mean adaptation of the final cells (`w_final_mean`, in units of rheobase) and the cells left after the inputs stop (`sustained_cells`), for the intact, no-recurrent and no-DG arms.
13. Four candidate caps, each read against the code and the logs:
    - **Recall cycles.** Whether the active set is still changing at the end of the window.
    - **Threshold rule.** E10 sets recall activity by pooled feedback inhibition with a gain set to 68 cells, not by k-winners; E13's probes of the recall gain, the athorny share and the encoding state are reread for their effect on repeat completion.
    - **Cue strength against stored weights.** The repeat's starting state (perforant input alone) against the stored pattern, the no-recurrent arm's completion and the share of the final state in DG's pattern; and whether the granule cells that burst at test are the same as at study (`granule_bursts` draws study and test events separately).
    - **Recurrent weights that depress.** Whether any short-term synaptic depression or spike-frequency adaptation acts within the recall window, and its size.

### Step B2. Recorded same-input reactivation (sources, no run)

14. Recorded CA3 reactivation of the same environment, with its denominator and window: Vazdarjanova and Guzowski 2004 (Arc, same box twice, CA3 similarity 0.81 ± 0.03 over two 5-minute epochs, about 18% of counted CA3 nuclei active; already in `results/source_data/e12_sources.json`), and short-window values (a theta cycle, a pass, a lap) collected into `results/source_data/e14_sources_completion.json` with CA3 recurrent short-term plasticity and gamma cycles per theta cycle.
15. A session value is not a per-event value. A cell counted active over 5 minutes may fire in only some theta cycles, so a per-session overlap is compared with the model's per-event completion only after a stated conversion with its arithmetic, or not at all.
16. **Stop rule B2.** If the recorded per-event reactivation (or its bound) is not above 0.65, the model's 0.545 is not shown to be low and no recall-rule change is run. If it is, the recall-rule parameter that would close it is solved for and set beside its recorded range; a model run follows only for a parameter with source-stated ends, and only after an addition fixes it.

## Run limits

17. At most three model processes at once. No run of either question goes ahead without its own addition naming the change, its source-stated ends and a stop rule.

## Predictions (made before any E14 step)

- **P1.** At w = 1 and w = 0 the arithmetic reproduces E10's intact and `no_ca3` scores within 0.001.
- **P2.** M2 rises as w falls and crosses 1.39 at some w between 0 and 1; but p(old | lure) under background-set thresholds stays below 0.253 at every w, because M4 at w = 0 (1.90) stays well above people's 1.13: CA1 on TA alone still separates repeats from lures by more than people do.
- **P3.** LDI under background-set thresholds falls as w falls.
- **P4.** No recorded route balance has both ends that place it inside a w that passes stop rule A1.
- **P5.** E10's recall does not reach a fixed point within the 56 ms window for most repeats, and the final cells carry adaptation above one rheobase; the redraw of bursting granule cells between study and test is a cap on repeat completion that no recurrent part can remove.
- **P6.** The recorded same-box Arc similarity (0.81) is a per-session value and cannot be compared with per-event completion without a conversion that no read source supplies.

## Addition 1, 2026-11-24, after step A1 and before the B steps are scored

What was seen before this was written: step A1 (`results/e14_route_blend.json`). Weighting CA1's answer toward the direct entorhinal route raises M2 past 1.39 at w = 0.13, but p(old | lure) stays between 0.014 and 0.026 at every w and the old threshold sits 1.81 to 2.25 lure sd above the lure mean, against 0.245 for people. Repeats' R1 varies only 0.25 to 0.31 as much as closer lures' R1. Stop rule A1 holds: no w passes, so no route-balance run follows from A1.

18. **Repeat spread becomes the measure for question B and for anything after it.** Repeat spread = sd of R1 over repeats / sd of R1 over closer lures, per evaluation seed, averaged. People's rates, read with equal spreads, imply 1; E10 gives 0.31. The arithmetic of B1 adds, per arm, the repeat sd of R1 and of CA3 completion and, over repeats, the slope of R1 on completion, and solves for the repeat sd of completion that would make the repeat spread 1 if R1 followed completion along that slope (`scripts/e14_repeat_spread.py`).
19. **Candidate sources of item-to-item spread**, each solved for its need and set beside its recorded range before any run: a per-item plateau or encoding probability (plateau rate per traversal; probability that one pass forms a place field); trial-to-trial variability in CA3 or CA1 reactivation of the same input, with its denominator and window; and the spread of hippocampal subsequent-memory effects across items, only if a source gives it in units that map onto completion or R1.
20. **Stop rule.** A candidate is run only if a read source gives both ends of a range that contains its need. If no read source gives item-level spread of reactivation in usable units, E14 reports that repeat spread has no recorded handle and runs nothing for it.

## Addition 2, 2026-11-24, forgetting with study-test lag, written after its two arithmetic steps ran

Both steps below are arithmetic on E10's scored files, with no model run. They were run before this addition was written, so they carry no stop rule set in advance. That is recorded here and not hidden.

21. **Lag in the model** (`scripts/e14_lag.py`). E10 stores 128 drawings 2.5 s apart and answers every test item from the state at the end of study. Lag therefore depends on study position alone, from 2.5 s to 320 s. CA3 potentiation never decays or reverses. Over repeats, lag explains 0.4% of the variance in completion and 0.1% of the variance in R1.
22. **Forgetting needed** (`scripts/e14_decay_solve.py`). Lags follow Stark and colleagues' timing: 2.5 s per study and test picture, the test starting "immediately", 192 test positions drawn at random, and untimed instructions set to 0 s. Each repeat's and closer lure's R1 advantage over the list's mean foil R1 decays as exp(−lag / tau), for tau from 60 s to 7,200 s and without decay. Thresholds are set again on background lists for every tau.
23. **Stop rule, applied from now on.** A forgetting rule is run in the model only if some tau gives p(old | lure) ≥ 0.253 with REC and LDI each within 0.10 of people's, and if a read source gives both ends of a range for that tau.

## Addition 3, 2026-11-24, a concept channel, written before its arithmetic ran

24. **Stimuli.** The model's test items already carry identity. Other-drawer lures are another person's drawing of a studied character, a different exemplar of the same object, as an MST lure is. Closer lures are distorted copies of the studied drawing. Foils are drawings of characters that were not studied (E8 and E8b protocols).
25. **Arithmetic** (`scripts/e14_concept_channel.py`). R1 is put on a foil-0, repeat-1 scale per list. A concept answer C is 1 for a repeat, iota for a lure of a studied character and 0 for a foil, plus normal noise of sd sigma per item. The answer is (1 − g) · R1 + g · C. The grid runs g from 0 to 0.8, iota over 0.5, 0.75 and 1, and sigma over 0, 0.25, 0.5 and 1. Thresholds are set again on background lists, and scores are taken on closer and other-drawer lures.
26. **Stop rule.** A concept channel is built only if a cell of the grid gives p(old | lure) ≥ 0.253 with REC and LDI each within 0.10 of people's, and if the recorded invariance, the recorded trial-to-trial variability and the recorded share of concept cells (`results/source_data/e14_sources_concept.json`) each have both ends of a range containing that cell's value.

## Addition 4, 2026-11-24, correction to the heading of addition 3

27. Addition 3's heading says it was written before its arithmetic ran. That is wrong: `scripts/e14_concept_channel.py` ran first, and addition 3 was written after its output was seen. The stop rule of item 26 was therefore set with the grid's results in view. It is kept as written, and its source test has not yet been applied.
