# E34 protocol: does E10's hippocampus answer appropriately when its entorhinal input has recorded statistics?

## Question

E10's best hippocampus (`cand_p0.30`) was built and scored on a vision network's code of Omniglot drawings. That code has an unrelated-pair overlap of 0.373, above the 0.07 to 0.19 recorded for entorhinal cells that project to CA3, and its lures are distorted drawings, not the pictures people see in the mnemonic similarity task (MST). E12, E16 and E33 found that the model's own relay stages compress lure similarity far below what the MST pictures would need. E34 sets the relay stages aside and hands the hippocampus synthetic entorhinal codes whose statistics come from recordings: active share, unrelated-pair overlap, and lure overlap graded by MST lure bin. The question is whether the hippocampus then answers as it should: repeats old, lures "similar" (graded by similarity), DG and CA3 lure similarity inside recorded ranges, "similar" answers gone when the hippocampus is damaged, and few "old" answers to lures.

E30 to E32 found that people's false "old" answers to lures need a cortical familiarity signal and a combination rule that no recording measures. So p(old | lure) near people's 0.403 is not a target for the hippocampus alone.

## Terms

- **Overlap.** E10's Arc similarity score, the phi coefficient of two binary patterns: 0 for independent patterns, 1 for identical ones (`trisynapsnet.model.entorhinal.pair_score`).
- **Keep fraction T.** E25's measure in phi form: T = (phi(lure, source) − phi(unrelated)) / (phi(repeat, source) − phi(unrelated)). With exact repeats, a lure's input overlap is phi_L = u + T (1 − u), u the unrelated overlap.
- **R1.** E10's decision signal: cosine between a test item's entorhinal code and the code CA1 returns. Two thresholds turn it into old, similar or new.
- **REC** = p(old | repeat) − p(old | foil); **LDI** = p(similar | lure) − p(similar | foil).
- **MST lure bins.** Five bins per lure pair, from a normative group's p(old | lure); bin 1 holds the most similar lures ("the more mnemonically similar lures in lure bin 1 (L1) and the least mnemonically similar lure items in lure bin 5 (L5)", Stark and colleagues 2013, Results; quoted in `docs/e8b_sources.md`).

## Input construction (`scripts/e34_inputs.py`)

Each item's code is a Gaussian latent over E10's 20,449 entorhinal units, z_i = √c g0 + √(1 − c) e_i, with g0 shared by every item in a list (one animal) and e_i private. The most driven share of units is active. Active units carry the vision code's active values in latent order, so E10's DG drive, perforant counts and CA1 plateaus see the same value distribution as before and E10's gains apply unchanged (checked by the probe, stop rule S2). c is solved so unrelated items overlap by u. A lure of studied item i has private part q e_i + √(1 − q²) e_new, with q solved so its overlap with i is u + T (1 − u). Repeats are the studied code. Foils are new items. Each list has 128 studied items, 64 repeats, 64 lures and 64 foils, as in E10. CA1's EC3 baseline is the mean code of 512 further items of the same list's g0. DG, CA3 and CA1 all receive the synthetic code (it stands for layers II and III together).

Each lure is assigned one of E33's 1,152 MST lure pairs (Sets 1 to 6) at random, with replacement. Its MST bin is that pair's bin. Its keep fraction comes from the pair's ResNet-50 layer4 overlap: s = (overlap − 0.311) / (1 − 0.311), 0.311 being E33's layer4 foil median, clipped at 0, then scaled so that the mean over all 1,152 pairs is T (capped at 0.99). This keeps E33's spread across pairs and bins and puts its level at each recorded end. Layer4 is used because it is the network's last stage, the stand-in for IT; its own mean keep, 0.34, lies inside the recorded 0.29 to 0.41.

## Values and their sources

| Value | Used | Source | Status |
|---|---|---|---|
| Active share per event | 0.0621 (the vision code's positive share) | per theta cycle 0.0275 to 0.075, from lateral EC median rates 0.22 and 0.6 Hz × 0.125 s (Deshmukh, Johnson and Knierim 2012, computed in `docs/e12_protocol.md`) | inside the computed range; one value, so E10's gains stay valid; not varied |
| Unrelated overlap u | 0.07 and 0.19 (both ends) | CA3-projecting lateral EC cells, Arc (E12 protocol, K1) | recorded range |
| Lure keep fraction T, mean over MST pairs | 0.29 and 0.41 (both ends) | IT single units, Jannuzi and colleagues 2026, binary measure over repeat: 0.29 to 0.32 all pairs, 0.34 to 0.41 most similar third (E25) | recorded at IT, the input of the perirhinal and entorhinal relay; entorhinal lure overlap for MST pictures is unmeasured, and hippocampal units on the same lures keep 0.25 to 0.39 (E25), so the entorhinal value is bracketed by the recordings on either side of it |
| Spread of T over pairs and bins | E33 per-pair ResNet-50 layer4 overlaps | E33 | stand-in, not a recording |
| Repeats | identical to the studied code | E10 convention | recorded repeats are noisier; T is defined relative to a repeat |

Conditions: `u0.07_T0.29`, `u0.07_T0.41`, `u0.19_T0.29`, `u0.19_T0.41`. No value between the ends is run.

Arithmetic (`scripts/e34_arithmetic.py`, `results/e34_arithmetic.json`): mean T per bin, bins 1 to 5, is 0.362, 0.294, 0.310, 0.242, 0.240 at T = 0.29 and 0.508, 0.414, 0.437, 0.341, 0.338 at T = 0.41. E33's layer4 bins are graded but not monotone (Spearman −0.19 over pairs). One list per condition reaches its targets: unrelated overlap 0.068 and 0.187 against 0.07 and 0.19, lure overlap per bin within 0.01 of target, active share 0.0621.

## The model

E10's `cand_p0.30`, through E10's own list runner (`foundations.run_list`) with its rules and gains (`scripts/e10_scored.py`, arm 1), unchanged. Arms: intact; no_recurrent; no_ca3; no_dg; ca1_partial (57% of CA1 removed); vc_baseline (logged only). Removing the whole hippocampus leaves no returned code, so every item is called new (E8), with no run. Added logs, never used to answer: the overlap of each test item's DG pattern and final CA3 state with its source's stored pattern and with an unrelated studied item's.

R1 thresholds: young adults' p(old | repeat) 0.812 and p(new | foil) 0.820 (Stark and colleagues 2013, Table 2), set per condition on background lists (repeats and foils only, never lures), applied to evaluation lists. Lesion arms are scored with the intact thresholds (primary: damage does not retune the criterion) and with their own (reported). The thresholds anchor p(old | repeat) and p(new | foil) to people's by design, so REC is partly held by the anchoring; lure answers are not.

Seeds: background seeds 0 to 4 and evaluation seeds 300 to 309, 8 lists each.

## Steps and stop rules

1. **Arithmetic and one list** (done above, before this protocol was committed; no model run).
2. **Probe**: one background list (seed 0, list 0) per condition, timed. Stop rule S2: if mean DG activity per studied item lies outside 1.5% to 2.5% of granule cells (E10 target 2%), or the mean stored CA3 pattern outside 58 to 78 cells (target 68), E10's gains do not carry over; then the gains are reset on background lists to the same physiology targets (E10's `gains` rule) before anything is scored, and this is recorded as an addition.
3. **A few seeds**: background seeds 0 and 1 and evaluation seeds 300 and 301 per condition, scored. Stop rule S3: a condition whose R1 thresholds are infeasible (the foils' new threshold above the repeats' old threshold) is not run further. If every condition gives p(similar | lure) below 0.05 or LDI below 0.05 on these seeds, the answer is already known (the hippocampus does not say "similar"), and the full seeds are not run.
4. **Full seeds**: the rest, at most 3 processes at once, scored by `scripts/e34_score.py`.

## Predictions (scored on evaluation seeds 300 to 309)

**People by lure bin.** Stark, Yassa, Lacy and Stark 2013 (Neuropsychologia 51:2442-2449, doi 10.1016/j.neuropsychologia.2012.12.014, checked on Crossref) plot 1 − p(old | item) by bin in Figure 3C; per-bin rates are not in the text or tables. Read by eye from the figure (axis calibrated on its tick marks, ±0.02), young adults aged 20 to 39 (N = 26):

| | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| 1 − p(old \| lure), people 20 to 39 | 0.34 | 0.48 | 0.62 | 0.70 | 0.82 |

The mean of the five, 0.593, agrees with Table 2's lure "old" 40.3%. The paper notes that the bins were made from another young group's p(old | lure), which "will virtually ensure a linear trend in younger individuals". Table 2 gives pooled lure answers only: old 40.3%, similar 47.6%, new 8.3%. Lacy and colleagues 2011 (Learning & Memory 18:15-18, doi 10.1101/lm.1971111, checked on Crossref; Supplemental Figure 1) use four bins, bin 1 most similar, made the same way; their norming group's per-pair 1 − p(old) runs from about 0.13 to 0.97 (bin means about 0.33, 0.53, 0.70 and 0.87, read by eye ±0.03), again the sorting variable itself. No source read gives people's p(similar | lure) per bin. Both papers state that bin 1 is the most similar (Stark 2013, Results and Figure 3 caption; Lacy 2011, Supplemental Figure 1 caption), which settles the direction E33 left open.

1. **Repeats completed and called old.** In every condition, the final CA3 state of at least 90% of repeats best matches its own stored pattern; p(old | repeat) within 0.05 of 0.812 and REC within 0.10 of 0.786. The second part is partly held by the anchoring (not independent).
2. **Lures called "similar", graded by bin.** (a) LDI within 0.10 of people's 0.360 in at least one condition per u end, and p(similar | lure) above p(new | lure) in at least one condition. (b) R1 for lures falls from bin 1 to bin 5 (Spearman of R1 against bin order positive, i.e. more similar lures give higher R1, in every condition), so the hippocampal lure signal is graded with similarity as people's answers are. (c) Shape against people (table above). People's gradient is in 1 − p(old | lure), 0.34 at L1 to 0.82 at L5, carried by "old" answers that fall with bin. The hippocampus alone gives lures almost no "old" answers (prediction 5), so its 1 − p(old | lure) is expected to stay above 0.90 in every bin and not to follow people's gradient; that is expected from E30 to E32, where the "old" answers come from cortical familiarity. Instead, a less similar lure moves from "similar" to "new", so the model's p(similar | lure) is expected to fall and p(new | lure) to rise from bin 1 to bin 5. Scored by the sign of the bin 1 minus bin 5 difference, in every condition. People's p(similar | lure) per bin is not available to compare with.
3. **DG and CA3 lure similarity inside the recorded ranges.** The keep fraction of DG patterns and of final CA3 states lies inside the hippocampal units' 0.25 to 0.39 (E25, Jannuzi and colleagues 2026) in at least the T = 0.29 conditions. Expected from E13's model curve (CA3 normalised completion about equal to the normalised input, 0.18 at an input of 0.25 and 0.40 at 0.45): CA3 0.2 to 0.4, DG at or a little above the input's T. Vazdarjanova and Guzowski 2004 (CA3 keeps 0.73 at an altered box, read by eye; input change unrecorded) is reported beside it, not scored, because its input change is not known.
4. **Hippocampal damage removes "similar" answers.** Whole hippocampus removed: p(similar | lure) = 0, by construction (reported, not a test). Partial damage, intact thresholds: in at least one of no_dg, no_ca3 and ca1_partial, LDI falls by at least half from the intact model in every condition, toward the patients' 0.10 against controls' 0.37 (Kirwan and colleagues 2012, Figure 2B), with p(old | lure) not rising above 0.10.
5. **The hippocampus alone does not give people's false "old" answers.** p(old | lure) below 0.253 (0.15 below people's 0.403) in every condition and arm; expected below 0.10. This is the expected outcome (E30 to E32), not a failure.

## What is not tested

The relay stages (E12), the familiarity module and any combination rule (E30 to E32). The entorhinal lure overlap of MST pictures, which stays unmeasured; E34 brackets it. Whether the per-event share and the Arc overlap belong to the same time window (Arc counts cells over minutes; the model's event is a theta half-cycle).

## Files

`scripts/e34_inputs.py`, `scripts/e34_arithmetic.py`, `scripts/e34_run.py`, `scripts/e34_score.py`; `results/e34_arithmetic.json`, `results/e34_value_quantiles.json`, `results/e33_mst_lure_overlap.json` (from branch e33-mst-pictures), `results/e34_{background,evaluation}_<condition>.json`, `results/e34_scores.json`, `results/e34.md`.

## Addition 1 (2026-11-25): probe outcome, stop rule S2 applied

On background seed 0, list 0, E10's gains gave DG 749.7 and 750.1 active granule cells per studied item (2.499% and 2.500% of 30,000) and stored CA3 patterns of 77.7 and 77.1 cells at u = 0.07 and 0.19, against E10's own 572 cells (1.91%) and 66.7 cells on the vision code. The u = 0.19 end crosses the 2.5% bound, and both ends sit 25% above the DG target and 13% above the CA3 target, so E10's gains do not carry over to this input. As S2 states, the gains are reset for both u ends (study codes do not depend on T) to E10's targets with E10's own rules: the DG gain to 2% of granule cells on every list of background seeds 0 to 4, then the candidate's CA3 study and recall gains to 68 cells on list 0 of background seeds 0 to 3 (`scripts/e34_run.py gains`, `results/e34_gains_u{0.07,0.19}.json`). Nothing else changes. The earlier probe files stay in `results/logs/` and are not scored.
