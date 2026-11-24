# E15 protocol: can a concept channel, sized by human recordings, make the model call similar lures "old" as often as people do?

Written on 2026-11-24, before any E15 step. This file is never edited after the first step; later changes are appended as dated additions, each written before the step it covers.

E10's hippocampus (`cand_p0.30`) scores REC 0.75, LDI 0.34 and p(old | lure) 0.015 on the mnemonic similarity task; people score 0.786, 0.360 and 0.403 (Stark and colleagues 2013). E14 found that the model's repeats cluster too tightly: their R1 varies only 0.25 to 0.31 as much as closer lures' R1, and no repeat completes as poorly as a typical lure (`results/e14.md`). One lead was left open. A concept channel, which answers a lure of a studied item almost as it answers the item and varies from trial to trial, closed the gap in E14's grid (`results/e14_concept_channel.json`) at one cell only, with E14's bar (p(old | lure) ≥ 0.253, REC and LDI within 0.10 of people's):

- answer weight g = 0.6 (g 0.4 and 0.8 fail);
- lure response iota 0.75 to 1 of a repeat's;
- trial sd sigma = 0.5 of the repeat-to-foil gap (sigma 0.25 and 1.0 fail).

E15 asks whether each of these lies inside a recorded range for the kind of picture people are tested on, and whether people's own test pictures could be given to the model. Arithmetic and sources first; no model run without an addition.

## Terms

- **MST.** People study pictures of everyday objects, then answer "old", "similar" or "new" to repeats, lures (similar pictures) and foils (new pictures). REC = p(old | repeat) − p(old | foil); LDI = p(similar | lure) − p(similar | foil).
- **Lure bins.** The MST image sets assign each lure pair to one of five bins of similarity, bin 1 the most similar.
- **Concept-invariant cell.** A human medial temporal lobe unit that responds to several different pictures of one person, place or object (and, in some, to its written or spoken name), as against a unit that responds to one picture only.
- **Answer weight g.** In E14's grid the answer is (1 − g) · v + g · C, with v the model's R1 and C the concept response, each on a scale where a list's foils sit at 0 and its repeats at 1.
- **Hit rate.** The share of presentations of a unit's preferred picture on which the unit responds.

## Step 1. Stimulus match (sources, no run)

1. Find whether the MST image sets are released by their authors (the Stark laboratory's own site or repository), under what licence, and whether the lure-bin assignments and the similarity data behind them are released.
2. A set is usable only if a licence or written permission from the authors allows research use and adaptation. With no clear licence, no image is downloaded or used, and E15 reports that.
3. If usable, the cost of running E10's pipeline on them is worked out by arithmetic before anything is done: E10's front end is AHA's single-layer sparse convolution (121 filters of 10 × 10, pretrained on Omniglot drawings, 52 × 52 binary input, a 20,449-number code); it was never trained on photographs. The cost covers a new front end standing in for object-selective cortex (a pretrained object network), its code size against E10's, the parts of E10 calibrated to the code (gains set to 2% activity, perforant and EC3 plateau calibration, thresholds), the lure bins as closer-lure levels, and compute time from E10's logged run times.

## Step 2. Concept channel values (sources, then arithmetic)

4. Collected into `results/source_data/e15_sources_concept.json` (adding to, never copying over, E14's `e14_sources_concept.json`), each with denominator and window:
   - `share`: share of concept-invariant units among all recorded units and among responsive units, in human EC, hippocampus and perirhinal cortex (Quian Quiroga and colleagues 2005 and 2009, Mormann and colleagues 2008, Ison and colleagues 2015, Rey and colleagues 2020, Kreiman and colleagues 2000, and any object-stimulus study);
   - `hit_rate`: hit rate across repeated presentations of the preferred picture, per unit and, if any source gives it, for the population on one trial;
   - `object_invariance`: response of ventral-stream (inferior temporal, perirhinal) or human MTL units to different exemplars of one object category, for objects, not famous people.
5. **Mapping g to a cell share** (`scripts/e15_concept_solve.py`). If the answer sums the responses of the cells that respond to an item, each with the same repeat-to-foil gap, then g = n_c / (n_c + n_v), where n_c counts concept-invariant responders and n_v the other responders. So g maps onto the share s of responsive units that are invariant. This mapping is the one most generous to the lead: a share over all recorded units is smaller. The script reports s for every source, by stimulus type, beside 0.6.
6. **Mapping sigma to a hit rate.** A concept population of n cells per item, each responding with probability p on a trial, independently, gives a population sd of sqrt((1 − p) / (n p)) of its mean, which goes to 0 for the thousands of cells per concept implied by recorded sparseness. Only a trial factor shared by the whole population reaches the needed sigma. If the population responds in full with probability q and not at all otherwise, sigma = sqrt((1 − q) / q): sigma 0.5 needs q = 0.80, and the grid's failing neighbours bound the need between q = 0.50 (sigma 1) and q = 0.94 (sigma 0.25). The per-unit hit rate bounds q from below, since a shared miss is also a miss of each unit: recorded sigma lies between 0 and sqrt((1 − p) / p).
7. **Mapping iota.** E14 took iota from photographs of known people (0.78, Rey and colleagues 2020). For MST lures, iota must come from responses to another exemplar of the same everyday object, or the step reports it unmeasured.
8. **Stop rule 2.** The lead is ruled out if the recorded s for object stimuli, with both ends from read sources, has its upper end below 0.3, half the needed g. If no object source exists, s for photographs of people is reported as a stretch and the lead is reported as unbounded for objects. The lead is also ruled out if the recorded per-unit hit rate at MST viewing times has its lower end above 0.94, since then no shared factor can reach sigma 0.25 or more.

## Step 3. Probe plan, only if steps 1 and 2 pass

9. Only if g, iota and sigma each have a recorded range with both ends from read sources containing the needed value, and step 1 finds a usable stimulus set, a one-list probe plan with a stop rule is written as an addition here and committed before anything is run. Otherwise E15 runs no model.

## Run limits

10. At most three model processes at once. Every step is a committed script or source file plus a result file.

## Predictions (made before any E15 step)

- **P1.** The MST image sets and their lure bins are released publicly by the Stark laboratory; whether the licence allows adaptation is unclear.
- **P2.** For object stimuli, the recorded share of concept-invariant units among responsive units lies far below 0.6, so stop rule 2 rules the lead out.
- **P3.** No source gives a population hit rate on single trials; per-unit hit rates at the viewing times people had in the MST are 0.8 or higher.
- **P4.** Running E10 on photographs needs a new front end and fresh calibration of every part tied to the code, so the cost is a rebuild of E10's input stage, not a rerun.

## Addition 1, 2026-11-24, after the source search of step 2 and before its arithmetic

What was seen before this was written: step 1 (`results/e15_mst_stimuli.json`) and the two source files collected for step 2, merged into `results/source_data/e15_sources_concept.json`. No arithmetic of step 2 has run. Two mappings of the protocol meet sources that do not report the quantity the protocol named, so they are restated here, with the data in view.

11. **No source gives a per-unit hit rate** to the preferred picture, or a Fano factor. The second clause of stop rule 2 (per-unit hit rate above 0.94) cannot be applied. It is replaced by two read facts that bound the shared trial factor q of item 6 directly:
    - Quian Quiroga and colleagues 2007 permuted trials independently for each unit and found decoding never fell, so trial-to-trial correlations among MTL units were minor. The part of the trial spread that is independent across units averages out over the cells of a concept.
    - Quian Quiroga and colleagues 2008 found responses on 0.47 of trials at 33 ms and 0.96 at 264 ms, following whether the person recognised the picture. Recognition is a factor shared by the whole population, so q is at least 0.96 at viewing times of 264 ms or longer (MST pictures stay up longer), and sigma = sqrt((1 − q) / q) is at most 0.20.
    - **Stop rule 2b.** The lead is ruled out if the recorded upper end of sigma at MST viewing times is below 0.25, the grid's lowest failing sigma. The grid's rows at sigma 0.25 are reported beside it.
12. **Screened and unscreened shares.** The shares of invariant units from the Quian Quiroga laboratory come from pictures chosen in a screening session because they drove a unit. Valdez and colleagues 2015 used no screening, with three web photographs and the printed name for each of 33 items (animals, landmarks and people). The solve reports both kinds and classes Valdez's animals and landmarks as object stimuli under stop rule 2; because that choice is made with the data in view, the result states it beside the verdict, and the verdict is also given from sigma alone.
13. **iota for objects.** No source gives a response to another exemplar of an everyday object as a share of the preferred response. The solve reports the nearest read values (within- against between-category responses in inferior temporal cortex; category grouping of everyday objects in the IT population) and calls iota unmeasured for objects.
