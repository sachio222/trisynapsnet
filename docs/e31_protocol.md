# E31 protocol: how the hippocampal answer and perirhinal familiarity combine into one decision

Written 2026-11-24, before any E31 number is computed. Never edited after that; later text goes in dated additions at the end.

## Question

The mnemonic similarity task (MST) shows pictures once, then tests exact repeats, similar lures and unrelated foils, each answered "old", "similar" or "new". Young adults (ages 20 to 39) score REC = p(old | repeat) − p(old | foil) = 0.786, LDI = p(similar | lure) − p(similar | foil) = 0.360 and p(old | lure) = 0.403 (Stark, Yassa, Lacy and Stark 2013, Table 2; `docs/e8_sources.md`). Three patients with hippocampal damage called 0.80 of repeated objects, 0.54 of lures and 0.28 of foils "old" (Kirwan and colleagues 2012).

The model has two parts that answer. E10's hippocampus (`cand_p0.30`) gives a continuous CA1 comparator signal h (readout R1) per test picture, turned into old, similar or new by two thresholds set on people's rates (θ_old 0.914 so p(old | repeat) is 0.812, θ_new 0.640 so p(new | foil) is 0.820). E30's perirhinal stage gives a familiarity signal F per picture under three readouts: P1, the mean count of all cells; P2, the mean count of decrementing cells; P3, one minus the decrementing mean over the other cells' mean. E30 ran it at two shared-noise ends (r 0.02 and 0.13), two count windows (200 ms and 2 s), two response shares, two lure transfers and two decrementing shares.

How the two signals combine is unmeasured. E30 used rule B and found the intact model calls 0.034 to 0.048 of lures "old" at the high noise end over 200 ms, and that under rule B lure "old" answers rise as lures grow less similar, the reverse of people. E31 sources the candidate combination rules from the literature, scores each one on E30's cached signals, and reports them side by side. No rule is chosen by its fit to people's rates.

## Rules scored

Notation: R = (R_old, R_sim, R_new), the hippocampal answer probabilities from h and E10's thresholds (ties take E10's tie shares); p_F, the probability that F passes its criterion θ_F.

- **(a1) Summed strength, one variable.** The continuous dual-process account: recollection and familiarity each give a continuous strength and the two add into one memory-strength variable that one set of criteria reads (Wixted and Mickes 2010, as the literature step reads it). D = z_h + z_F, with z_x = (x − mean of x over background foils) / (sd of x over background foils). Weights are 1 each in foil standard deviations, the only scaling fixed by foils alone. Answers: old if D > θ_old^D, new if D < θ_new^D, similar between. θ_old^D is set so p(old | foil) on background lists equals the anchor; θ_new^D so p(new | foil) equals people's 0.820.
- **(a2) Summed strength for old, hippocampus for similar and new.** Old if D > θ_old^D (as a1). Otherwise similar if h ≥ θ_new (E10's), new if h < θ_new. A variant for the MST's third answer, which a one-variable old/new account does not define.
- **(b) Recall-to-reject, veto form.** Familiarity is the route to "old"; a recalled mismatch (the hippocampus's "similar") vetoes it. old = p_F (R_old + R_new); similar = R_sim; new = (1 − p_F)(R_old + R_new).
- **(B) Rule B, recall first** (E11's): the hippocampal "old" and "similar" stand; familiarity decides only what the hippocampus calls "new". old = R_old + R_new p_F; similar = R_sim; new = R_new (1 − p_F). This is recall-to-reject in which a recalled match also gives "old".
- **(c) High-threshold recollection, familiarity as fallback.** Yonelinas's dual-process signal detection: an item recollected (the hippocampus's "old") is called old; otherwise familiarity decides. old = R_old + (1 − R_old) p_F; similar = (1 − R_old)(1 − p_F) R_sim / (R_sim + R_new) when R_sim + R_new > 0; new the rest. Algebraically this equals rule A whenever R_old + R_sim + R_new = 1; the script computes both and checks they agree.
- **(A) Rule A, familiarity or recall** (E11's): old = p_F + (1 − p_F) R_old; similar = (1 − p_F) R_sim; new = (1 − p_F) R_new.

If the literature step reads a source whose rule differs from these forms, the form is added in a dated addition before it is computed.

## Criteria (foils only)

Every criterion is set on background lists (seeds 0 to 9, E30's cached signals), on foils alone. No criterion or weight is set from repeats or lures.

- **Familiarity anchor 0.026.** θ_F so familiarity alone calls 0.026 of background foils old (E30's rule). People's p(old | foil) in Stark 2013 Table 2 is 2.6% (SD 2.8), so this anchor is people's foil rate applied to familiarity alone.
- **Combined anchor 0.026.** θ_F so that the intact combined model's p(old | foil) on background lists is 0.026, people's own rate for the whole answer. For rules A, B, b and c this uses R on background foils. For a1 and a2 the two anchors coincide (one criterion on D), so a1 and a2 are scored once.
- **Hippocampus removed.** R = (0, 0, 1) and z_h = 0 (h at its foil mean). Criterion on familiarity alone (or on D = z_F) at 0.026 and at the patients' 0.28. Against the patients' 0.80, 0.54 and 0.28.

## Readouts and settings

All of E30's settings: noise end (low, high) × window (200 ms, 2 s) × readout (P1, P2, P3), each cell a range over response share, lure transfer and decrementing share. Every readout is reported, labelled. No readout is picked because it matched.

## Measures

REC, LDI, p(old | lure), p(old | foil) and p(old | repeat), on E10's closer lures C1 to C5, evaluation seeds 300 to 309 (80 lists of 128 studied drawings). Direction across lures by the model's own input similarity: each lure's cosine similarity to its studied source in the vision code (E10's `similarity` field). Two measures: p(old | lure) in quintiles of that similarity, with quintile edges from the evaluation lures' own similarity values; and the least-squares slope of each lure's p(old) on its similarity. People's direction is "old" answers falling as similarity falls (Stark 2019: Lure Bin 1 "elicit false alarms quite often", Bin 5 "very few"), so a positive slope matches people's direction. The MST bins themselves are not used, because they are defined from young adults' p(old | lure).

Lesion contrast: intact p(old | lure) minus hippocampus-removed p(old | lure), at the same anchor, against the sign of controls' 0.46 against patients' 0.54 for objects (Kirwan 2012, as E11 reads it).

## Fail fast and stop rules

1. Arithmetic from the cached per-trial signals (`trisynapsnet-e30/results/logs/e30_{bg,eval}_*.json`) and E10's per-trial h. Nothing is rerun.
2. One list (seed 300, list 0), every rule, setting and anchor. **Stop rule:** a rule whose intact p(old | lure) is below 0.10 at every setting and anchor is dropped from the ten-seed table and reported as dropped with its probe numbers.
3. Ten seeds for the rest.

## Predictions

1. **Hippocampus removed, every rule gives the same old rates**, equal to E30's: with R = (0, 0, 1) and z_h = 0, every rule reduces to familiarity against its criterion. High end, 200 ms, at 0.28: P2 repeats 0.78 to 0.81, lures 0.39 to 0.46. The lesion old rates cannot tell the rules apart.
2. **Rule B** reproduces E30's intact numbers at the familiarity anchor (p(old | lure) 0.034 to 0.048 at the high end over 200 ms under P3; 0.416 at the low end under P3) and its lure "old" answers rise as similarity falls, people's reverse: slope negative wherever p_F for lures exceeds about 0.1.
3. **Rule b (veto)** gives p(old | lure) = p_F (1 − R_sim), below rule B's, with the same negative slope; REC falls where p_F for repeats is below 1 (high end, 200 ms: REC near 0.3 to 0.4).
4. **Rules A and c** agree to 1e-9. Their lure direction is nearly flat (old = R_old + (1 − R_old) p_F, with R_old 0.069 at C1 and 0 beyond): small positive slope. At the low end under P3 they call nearly every lure old and LDI falls below 0.1.
5. **Rules a1 and a2** give a positive slope (falling "old" answers as similarity falls) at every setting where z_F does not swamp z_h, because h falls with similarity and F is flat across lures in E30's stage. Where z_F of lures is tens of foil sd (low end; 2 s window) every lure is called old and the slope is near zero.
6. **Combined anchor** moves rule B's θ_F so that familiarity passes about 0.026 / 0.82 = 0.032 of the hippocampus's "new" foils, raising lure "old" by at most 0.02 against the familiarity anchor.
7. **Stop rule:** at least one rule (b) will be dropped if no setting reaches 0.10; rules A, B, c, a1 and a2 pass at the low end.
8. **Lesion contrast:** A, c and a1 give intact ≥ removed (removing the hippocampus lowers or keeps lure "old"); B and b give intact < removed where p_F is large, the patients' direction.

## Outputs

`scripts/e31_rules.py` (rules, criteria, scoring), `tests/test_e31_rules.py`, `results/e31_probe.json`, `results/e31_scores.json`, `results/e31_tables.md`, `results/e31.md` (answer first), `docs/e31_sources.md` (sources read in full text).

## Addition, 2026-11-24, after the probe and the ten-seed scores

- **Probe and stop rule.** Seed 300, list 0: no rule met the stop rule (largest intact p(old | lure): a1, a2, A and c 1.000; b and B 0.419). All rules went to ten seeds. The cached background signals for seed 0 sit in E30's `e30_probe_bg.json`; the first ten-seed pass left them out (criteria from seeds 1 to 9) and was rerun with seed 0 before anything was written up. Rule B and the hippocampus-removed arm then reproduce E30's ten-seed scores to 2e-16, and A and c agree exactly.
- **Direction verdict, added after seeing the ten-seed table.** One least-squares slope over all lures is set mostly by the most similar quintile, where the hippocampus gives its only "old" answers to lures (0.07). The verdict is therefore read from the five similarity quintiles, per setting: "falls" if p(old) never rises by more than 0.005 from one quintile to the next and Q1 − Q5 > 0.02; "rises" if it never falls by more than 0.005 from Q2 on and Q5 − Q2 > 0.02 (rising after a higher Q1 is reported as "falls at Q1, then rises"); otherwise "flat". The slope stays reported.
- **ROC shape, before computing.** For each rule, intact model, the familiarity criterion (or D's old criterion for a1 and a2) is swept over 41 background-foil quantiles (familiarity alone, or D, passing 0 to 1 of background foils), with every other criterion fixed. Each step gives p(old | foil), p(old | repeat) and p(old | lure) on the evaluation lists: an ROC of repeats against foils, lures against foils and repeats against lures. Reported: area under each ROC; the hit rate at the strictest criterion (the y-intercept, which a threshold recollection process sets); the zROC slope fitted by least squares over points with both rates between 0.01 and 0.99. Settings: every end, window and readout, the middle response share 0.24, T 0.41, f 9% key and its range over the 8 keys. Script: `scripts/e31_roc.py`.
- **Lesion contrast band.** Kirwan 2012 report no difference in "old" answers to lures between patients and controls on the old/similar/new test (both stimulus types 0.38 and 0.37; objects 0.54 and 0.46). A rule is called consistent with the lesion data where |intact − removed p(old | lure)| at the same criterion is at most 0.08, the objects' difference, and inconsistent otherwise.
- **Needed weight for a1 (diagnostic, never scored).** The familiarity weight w in D = z_h + w z_F at which intact p(old | lure) first reaches 0.403 at the high end over 200 ms, with criteria re-set on foils at each w, for each readout. It uses lure rates, so it is a needed value to set beside sources, never a setting. `scripts/e31_rules.py need`.
