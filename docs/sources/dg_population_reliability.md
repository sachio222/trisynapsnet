# Granule-cell populations repeat about as reliably as their entorhinal input on first exposure, and become more reliable only with days of experience

These notes collect recorded values for one quantity: how much of a population code the dentate gyrus (DG) keeps from its entorhinal input, on a repeat of the same stimulus and on a similar one. The model needs an exponent near 0.5 (out = in^k, where in and out are the shares of a population code kept; `results/e89.md`). The support so far compared single medial entorhinal (MEC) axons with single granule cells, which gives k 0.48 to 0.67 (`docs/sources/repeat_reliability.md`). A cell summing many inputs is more reliable than one input only if its weights line up with the shared signal, so a single-unit gain need not hold for the population.

Two studies measure entorhinal and granule-cell populations with the same analysis in the same task. Where the stimulus is new or newly learned, the granule-cell population is about as reliable as its input. Mice smelling six odours give a trial-to-trial population correlation of 0.165 in granule cells and 0.145 in lateral entorhinal (LEC) neurons, a difference the authors found not significant; that is k about 0.93 (0.87 to 1.04 over the reading error). Mice on a newly met virtual track give the same population decoding error from 75 granule cells as from 75 MEC axons on day 1 (context error 0.278 against 0.287, chance about 0.49). Granule-cell decoding then improves over three days while MEC decoding does not (0.196 against 0.260 on day 5), and on tracks familiar for ten days granule cells decode better than their MEC input from the start. So the single-unit gain behind k 0.5 shows up in the population only after days of experience, which fits weights that line up with the signal through learning. For a picture seen once, the recorded population exponent is near 1, not 0.5.

For similar stimuli the one paired population measure (different odours, not designed lures) gives granule cells keeping less of the input overlap than LEC: k 1.11 on raw correlations, 1.59 when each region's overlap is divided by its own repeat value. Granule-cell studies without input recordings agree in direction: identified granule cells keep 0.48 to 0.74 of a repeat's similarity between two virtual tracks, and that share did not change between a small and a large change of track, while CA1's share did.

Three unit caveats apply throughout. Population correlations and decoding errors here come from calcium signals in 100 ms bins, single trials or block averages, so they mix real variability with measurement noise, and the noise is not the same in axons and somata. Decoding error is a population measure but not a share of a code kept, and it does not convert to an exponent. In both paired studies the input and the granule cells were imaged in different mice.

Terms. Granule cells (GCs) are the DG's principal cells. Mossy cells (MCs) are the other excitatory DG cell type, in the hilus below the granule layer. The entorhinal cortex has a medial part (MEC, mostly spatial signals) and a lateral part (LEC, mostly odour and object signals); both project to granule cells through the perforant path. A population vector (PV or PoV) is the list of activity values of all recorded cells at one position or time; two population vectors are compared by their Pearson correlation. A population decoder predicts position, context or stimulus from population vectors; its error is the share of time bins assigned to the wrong context or stimulus, or the distance to the true position.

This note extends `docs/sources/repeat_reliability.md` (Cholvin 2021 and 2026 single-unit values, Deng 2013, Lacy 2011) and `docs/sources/dg_ca3_lure_similarity.md` (Hainmueller 2018, Danielson 2016, Madar 2019, GoodSmith 2017 and 2019, Neunuebel and Knierim 2014, Pofahl 2021). Values from those notes are reused by reference.

---

## 1. Cholvin and Bartos 2026: population decoding over five days

**Reference.** Cholvin T, Bartos M (2026). The dentate gyrus efficiently converges LEC and MEC inputs into multimodal, highly specific and reliable environmental representations. *Nature Neuroscience* 29:1166-1180.
**DOI.** [10.1038/s41593-026-02240-0](https://doi.org/10.1038/s41593-026-02240-0). Crossref record matches title, first author, journal, volume and pages.
**How read.** Full text, open access, from Europe PMC (PMC13156041). Figures 2 and 3 downloaded from the publisher and read by eye. Source Data workbook (Supplementary file MOESM6, a spreadsheet of the statistics behind each figure panel) downloaded from the publisher and read; it gives exact group means for Figure 3e and 3g and exact between-day differences for Figure 2g, but only test statistics for Figure 2b.

**Preparation.** Head-fixed mice, two-photon calcium imaging (GCaMP6s) of LEC and MEC axons in the DG molecular layer, and of granule cells in a separate cohort, on 4 m virtual tracks; one track familiar after about 10 days of training, the other new on day 1; 30 runs per day for five days in blocks of five. 12 LEC, 15 MEC and 14 granule-cell datasets; 1,310, 1,389 and 2,027 axons or cells.

**What was measured.** A population-vector decoder: templates are mean activity per 5 cm bin on each track from half the runs; each 100 ms population vector from the other half is matched to the template bin with the highest correlation. "Context error for each time bin was either 0 if the decoded location was in the correct environment or 1 otherwise" (Methods, "Population-vector-based decoding"). Samples are drawn at random from all units, active or not, with matched sizes across regions. Chance is the error on shuffled data.

**Values.**

- Context error, 75 units, mean over datasets (Source Data, Figure 3e, exact): MEC day 1 to 5: 0.287, 0.269, 0.252, 0.257, 0.260 (no day effect, P = 0.077). Granule cells: 0.278, 0.255, 0.212, 0.214, 0.196 (day effect P < 0.001). LEC: 0.474 to 0.500, at chance (dashed line at about 0.49, by eye). MEC against granule cells, all days pooled: difference 0.044, P = 0.164; day 5 alone: 0.066, P = 0.038.
- Spatial error, 75 units, mean (Source Data, Figure 3g, exact): MEC 86.4, 81.9, 80.2, 80.8, 82.8 cm; granule cells 80.5, 73.9, 61.7, 61.7, 60.4 cm; LEC 131.6 to 122.9 cm. Chance about 137 cm (Figure 3g dashed line, by eye).
- Time to 90% context accuracy, 75 units (text, Results): "more than 100 seconds for LEC inputs (approximately 112 seconds) but only 7.3 seconds for MEC axons and 8.5 seconds for GCs. This duration decreased across days only in GCs, from 14.9 seconds (day 1) to 4.3 seconds (day 5)".
- Text summary: "decoding accuracy was similar for MEC inputs and GCs but improved selectively in GCs" (Results, "Decoding of spatial location and context improves over days in GCs but not in EC inputs").
- Share of units active, more than 1 event per minute, among all imaged units (Figure 2b, by eye): MEC 0.86 to 0.92, LEC 0.76 to 0.83, granule cells 0.28 to 0.35. So a 75-unit sample holds about 64 to 69 active MEC axons and about 21 to 26 active granule cells (75 × 0.86 to 0.92 and 75 × 0.28 to 0.35).
- Share with a place field among active units, familiar track (Figure 2d, by eye): MEC 0.35 to 0.40, granule cells 0.55 to 0.63.
- Single-run reliability of place-tuned units rises only in granule cells: day 4 above day 1 by 0.068 (P = 0.021), day 5 above day 1 by 0.060 (P = 0.023) (Source Data, Figure 2g, exact differences; group means are in the figure only).
- Second experiment, two tracks with the same walls and objects in a different order: "context decoding errors did not differ between MEC inputs and GCs, regardless of the day" (Results); spatial decoding diverged over days. Values in Extended Data Figure 8, not read.

**Reading for the model link.** At matched sample size the granule-cell population is no more reliable than its MEC input on the first day with a new track, even though its place-tuned cells repeat better one by one (0.44 against 0.35, `repeat_reliability.md`). Per active unit the granule cells carry more (about 23 active against 66 for the same error), but the model's quantity is the share of a whole population code. The population advantage appears over days 3 to 5 and only in granule cells. Decoding error does not convert to a share kept, so no exponent is computed.

**Grade B.** Large n, input and output in one design with one analysis, exact means from source data for the decoding values; decoding error is not the model's quantity, input and granule cells in different mice, axonal and somatic calcium signals differ in noise.

---

## 2. Cholvin, Hainmueller and Bartos 2021: population decoding on familiar tracks

**Reference.** Cholvin T, Hainmueller T, Bartos M (2021). The hippocampus converts dynamic entorhinal inputs into stable spatial maps. *Neuron* 109(19):3135-3148.e7.
**DOI.** [10.1016/j.neuron.2021.09.019](https://doi.org/10.1016/j.neuron.2021.09.019). Crossref record matches.
**How read.** Full text on PubMed Central (PMC8516433) through a browser. Figure 4 downloaded from PubMed Central (727 × 765 pixels) and read by eye. Table S1 not read.

**Preparation.** As in `repeat_reliability.md` section 2: MEC boutons in the DG middle molecular layer and granule cells in separate mice, two tracks both familiar for at least 10 days. Granule cells were selected "based on small soma size and location within the granule cell layer" to exclude GABAergic and mossy cells (Results).

**What was measured.** The same population-vector decoder as in section 1, with "subsamples from all recorded cells or boutons" (Results, "Hippocampal output representations are more reliable than their MEC inputs").

**Values.**

- Text: "decoding errors for both space and context were always substantially smaller for hippocampal PCs than for an equally sized sample of MEC boutons (Figure 4C and 4D)."
- Figure 4D, context error at 50 units, DG, medians by eye: MEC boutons about 0.455, granule cells about 0.39; chance 0.5.
- Figure 4C, spatial error at 50 units, DG, medians by eye: MEC boutons about 127 cm, granule cells about 105 cm.
- Time to 90% context accuracy, 50 units, medians (text): "21.9 s in the DG" and, for MEC boutons in the DG, "57.4 s".
- Decoding was predicted best by single-unit trial-to-trial reliability, spatial information and block consistency for space, and by rate differences between tracks for context (Figure 4E, 4F; ratios in figure only).

**Reading for the model link.** On tracks learned over ten days the granule-cell population decodes context and position better than an equal number of MEC boutons. Together with section 1, the population advantage of granule cells over their input depends on how long the environment has been known.

**Grade B.** Large n, same design for input and output; medians by eye from a small figure, decoding error not convertible, different mice for input and output.

---

## 3. Woods, Stefanini and colleagues 2020: population vectors in LEC and granule cells for odours

**Reference.** Woods NI, Stefanini F, Apodaca-Montano DL, Tan IMC, Biane JS, Kheirbek MA (2020). The dentate gyrus classifies cortical representations of learned stimuli. *Neuron* 107(1):173-184.e6.
**DOI.** [10.1016/j.neuron.2020.04.002](https://doi.org/10.1016/j.neuron.2020.04.002). Crossref record matches.
**How read.** Author manuscript on PubMed Central (PMC7426196) through a browser, main text and Methods up to the odour-delivery section. Figures 3 and 5 downloaded from PubMed Central (1050 × 682 and 889 × 1050 pixels) and read by eye. Supplementary figures and Table S1 not read.

**Preparation.** Head-fixed mice, two-photon imaging through a GRIN lens (a thin rod lens for deep imaging) of GCaMP6f-expressing cells in the DG granule cell layer (CaMKII promoter) or in LEC, in separate mice; a third group had LEC-to-DG transmission silenced with tetanus toxin. Six monomolecular odours, 4 s each, 20 trials. Cells were not identified as granule cells beyond their location in the granule layer, and LEC cells were not identified as DG-projecting.

**What was measured.** Odour identity decoded by a linear classifier from matched numbers of cells (189); and "population vectors of DG GCs or LEC activity during odor presentations" compared "trial by trial" (Results, "Representations of Olfactory Stimuli in LEC and DG"), as Pearson correlations between trials of the same odour and between trials of different odours. The unit of n is the mouse (8 DG, 7 LEC, 3 silenced).

**Values.**

- Figure 3E, mean Pearson correlation of trial population vectors, by eye: same odour, LEC 0.145, granule cells 0.165, "NS" marked in the figure; different odours, LEC 0.07, granule cells 0.052, P < 0.05. Silenced mice: same odour 0.07, different 0.045, not different.
- Figure 3C, decoding accuracy, six odours, 189 matched cells, by eye: LEC about 52%, granule cells about 77%, silenced about 27%; chance 16.7%.
- Text: "responses across odors were less correlated in DG when compared to LEC".
- Learning (Figure 5, three odours, two of them chemically similar: ethyl butyrate and methyl butyrate; n = 3 mice per region): within-session decoding, by eye, granule cells about 66% before and 87% after learning, LEC about 54% and 67%, chance 33% (Figure 5M). Across-session decoding (trained before, tested after) LEC about 60%, granule cells about 50% (Figure 5N). Granule cells responding to both the rewarded odour and the similar unrewarded odour fell from about 6.8% of cells (chance about 3.5%) to about 4.8% (chance about 4.5%); in LEC they rose from about 4.3% to about 7.5% (Figure 5F, 5G, by eye).
- Model check by the authors: random LEC-to-DG connectivity "was not sufficient to obtain the high decoding performance we observed in our DG recordings" (Results).

**Reading for the model link.** This is the only paired population measure on repeats found. On a repeat of the same odour the granule-cell population correlates 0.165 from trial to trial, its LEC input 0.145: k = ln 0.165 / ln 0.145 = 0.93. For different odours the granule cells keep less of the overlap than LEC, k 1.11 on raw correlations, 1.59 relative to each region's repeat value (arithmetic in section 9). Learning raised decoding more in granule cells than in LEC, and changed the granule-cell code more, which is what weights lining up with a learned signal would do. The single-trial correlations are low (0.15) in both regions, so measurement noise sets much of their size.

**Grade C.** Values by eye from bar charts, n of 3 to 8 mice, single-trial calcium correlations near the noise floor, LEC cells not restricted to DG-projecting neurons, different mice for input and output, odours not designed as graded lures.

---

## 4. Hainmueller and Bartos 2018: granule-cell population vectors within and between tracks

**Reference.** Hainmueller T, Bartos M (2018). Parallel emergence of stable and dynamic memory engrams in the hippocampus. *Nature* 558:292-296.
**DOI.** [10.1038/s41586-018-0191-2](https://doi.org/10.1038/s41586-018-0191-2). Crossref record matches.
**How read.** Author manuscript on PubMed Central (PMC7115829) through a browser, main text and figure legends. Figure 2 and the Extended Data page on remapping between days downloaded from PubMed Central (800 pixels wide) and read by eye. Earlier notes cite this paper for directions only; this section adds the population values.

**Preparation.** Head-fixed mice, two-photon imaging of CA1, CA2/3 and DG cells on a familiar 4 m virtual track and a new one, in blocks of five runs. The authors describe the imaged granule cells as "mostly mature". No entorhinal recording.

**What was measured.** "PoVs for both contexts from the mean calcium activity maps of all cells" (main text), correlated between blocks on the familiar track (F against F′) and between tracks (F against N), and between days.

**Values.**

- Figure 2e, mean PoV correlation over experiments, by eye: DG F-F′ about 0.42, F-N about 0.31 (n = 12, not significant, P = 0.051 in text); CA2/3 about 0.43 and 0.08 (n = 7); CA1 about 0.48 and 0.22 (n = 15).
- Kept share of the within-track value: DG 0.31 / 0.42 = 0.74; CA2/3 0.08 / 0.43 = 0.19; CA1 0.22 / 0.48 = 0.46.
- Extended Data, PoV correlation between day 1 and day 2, by eye: DG about 0.31, CA2/3 about 0.13, CA1 about 0.25.

**Reading for the model link.** The granule-cell population repeat value, over all cells and block-averaged, is 0.42, well below the 0.77 of place-tuned granule cells measured the same way (`repeat_reliability.md`), because most granule cells carry little spatial signal. The population keeps 0.74 of its repeat similarity between two different tracks. With no input recorded, no exponent follows.

**Grade B.** Large n of cells, population measure on all cells; values by eye, no input measure, the two tracks are not graded.

---

## 5. Allegra, Posani, Gómez-Ocádiz and Schmidt-Hieber 2020: granule cells for a small and a large change of track

**Reference.** Allegra M, Posani L, Gómez-Ocádiz R, Schmidt-Hieber C (2020). Differential relation between neuronal and behavioral discrimination during hippocampal memory encoding. *Neuron* 108(6):1103-1112.e6.
**DOI.** [10.1016/j.neuron.2020.09.032](https://doi.org/10.1016/j.neuron.2020.09.032). Crossref record matches.
**How read.** Full text, open access, from Europe PMC (PMC7772055). Figures not downloaded; values are those printed in legends.

**Preparation.** Head-fixed mice, two-photon imaging of DG cells (GCaMP6f) and, in other mice, CA1 cells, on a familiar virtual corridor (F, vertical gratings) and a similar one (N, oblique gratings), and in some mice a very different one (N∗). Granule cells were selected as "small, densely packed cell bodies"; "large isolated cell bodies were discarded in order to exclude putative interneurons and mossy cells" (Methods). Whole-cell recordings from 7 granule cells during the task.

**What was measured.** Mean correlation of single-cell spatial maps for spatially modulated cells, within F (even against odd laps) and between F and N; "decorrelation" is their difference. Binary population decoders of F against N in 120 ms bins.

**Values.**

- Figure 1I legend, printed: DG "F even-odd, 0.62 ± 0.05; FN, 0.30 ± 0.03, n = 7 mice"; CA1 "0.51 ± 0.03; FN, 0.48 ± 0.02, n = 7 mice". Kept share: DG 0.30 / 0.62 = 0.48; CA1 0.48 / 0.51 = 0.94.
- Figure 3E and 3G legends, printed: DG decorrelation for the similar and the very different track "FN, 0.32 ± 0.06, n = 7; FN∗, 0.29 ± 0.04, n = 3 mice; LMM, p = 0.99"; paired sessions "FN, 0.33 ± 0.07; FN∗, 0.37 ± 0.06; n = 8 sessions". CA1 "FN, 0.03 ± 0.05, n = 7 mice; FN∗, 0.18 ± 0.05, n = 6 mice; LMM, p = 0.0004". LMM is a linear mixed model.
- Figure 2D legend, printed: population decoder AUC (area under the receiver operating curve; 0.5 is chance) "DG, 0.65 ± 0.04, n = 7 mice; CA1, 0.56 ± 0.02, n = 6 mice".
- Spatially modulated granule cells were "20.5% [F] and 20.9% [N] of all active cells" (Results).
- Silent granule cells (whole-cell): selectivity for F or N from thresholded membrane potential "FN, 0.073 ± 0.012; S, 0.035 ± 0.004; n = 7 cells" (Figure 4E legend), where S is shuffled laps.

**Reading for the model link.** Granule cells keep about half of their repeat similarity for a small change of track and the same share for a large one; CA1 keeps nearly all for the small change and less for the large. If the entorhinal input changed more for the larger change, as CA1's response suggests, granule-cell output did not follow it in proportion. That is a step, not a power law with one exponent. The input was not recorded, so this stays a direction.

**Grade B.** Printed values, granule cells selected by soma shape with mossy cells excluded; single-cell map correlations averaged over spatially modulated cells, not a population vector; no input measure; n = 3 to 7 mice.

---

## 6. Jung, Kim, Sariev, Sharif, Kim and Royer 2019: one added cue, identified granule and mossy cells

**Reference.** Jung D, Kim S, Sariev A, Sharif F, Kim D, Royer S (2019). Dentate granule and mossy cells exhibit distinct spatiotemporal responses to local change in a one-dimensional landscape of visual-tactile cues. *Scientific Reports* 9:9545. A correction was published (Sci Rep 9:20225).
**DOI.** [10.1038/s41598-019-45983-6](https://doi.org/10.1038/s41598-019-45983-6). Crossref record matches.
**How read.** Full text, open access, from Europe PMC (PMC6606600). Figures not downloaded; values are those printed in the text.

**Preparation.** Head-fixed mice on a treadmill belt carrying visual-tactile cues, silicon probes in the DG; granule and mossy cells separated by spike features and optogenetic tagging (POMC-Cre for young granule cells, DRD2-Cre for mossy cells). After 10 to 15 laps a new cue was fixed to the belt. Cells above 0.5 Hz with stable fields: 40 granule cells and 40 mossy cells from 5 mice.

**What was measured.** Population vector correlation at each belt position between laps after the cue was added and the laps before ("pre rate maps as references").

**Values.** Printed (Results, "Spatiotemporal profiles of changes for GC and MC population vectors"):

- Laps 1 to 8 after the cue: granule cells "0.7 ± 0.01" before the cue position, "0.4 ± 0.02" within it, "0.6 ± 0.01" after it; mossy cells 0.5, 0.2 and 0.4.
- Within the cue against more than 10 cm away: granule cells "0.6 ± 0.05 versus 0.8 ± 0.01"; mossy cells "0.2 ± 0.04 versus 0.6 ± 0.01".
- Granule-cell correlation fell further over laps (all positions, P = 0.0003); mossy-cell correlation did not change (P = 0.81).

**Reading for the model link.** For a local change, identified granule cells keep more population similarity than mossy cells, and lose it gradually over laps. The pre-against-pre repeat value is not printed and the input was not recorded, so no kept share or exponent follows.

**Grade C.** Identified cell types, but 40 cells per type pooled across mice, no repeat baseline in text, no input measure.

---

## 7. Evidence that entorhinal-to-granule weights line up with experience

### Kim, Jung and Royer 2020

**Reference.** Kim S, Jung D, Royer S (2020). Place cell maps slowly develop via competitive learning and conjunctive coding in the dentate gyrus. *Nature Communications* 11:4550.
**DOI.** [10.1038/s41467-020-18351-6](https://doi.org/10.1038/s41467-020-18351-6). Crossref record matches.
**How read.** Full text, open access, from Europe PMC (PMC7486408), Results and Discussion. Figures not downloaded.

**Preparation and values.** Putative granule and mossy cells (spike features, gamma coupling, optotagged subsets) recorded over 27 days as mice ran on one treadmill belt. Printed: on day 1, "1.6 ± 0.5% single and 5.8 ± 2.2% multiple-field cells (n = 14 GCs)"; for days 13 to 20, "20.2 ± 3.3% single and 11.8 ± 1.6 multiple-field cells (n = 41 GCs)". Mossy cells active on the belt: "70.6 ± 10.7% of MCs compared to 7.3 ± 2.7% of GCs on day 1", with no change over days for mossy cells. Granule-cell spatial representation grew "370.1 ± 82.4%" between days 1 to 3 and 13 to 20, against 151.5% for putative CA3 cells. Field emergence rate fell from 43.1% (days 1 to 7) to 19.9% (days 10 to 20). A competitive network with Hebbian entorhinal-to-granule learning and partial weight normalisation reproduced the slow growth.

**Reading.** Granule-cell spatial firing takes one to two weeks to form on a new belt, while mossy cells fire from the first day. This is the slow, experience-dependent tuning that would let population reliability rise above the input's; the paper does not record the input.

**Grade B.** Classified cells, values printed, small n of cells on day 1; no input or population reliability measure.

### Hansen and Manahan-Vaughan 2015

**Reference.** Hansen N, Manahan-Vaughan D (2015). Hippocampal long-term potentiation that is elicited by perforant path stimulation or that occurs in conjunction with spatial learning is tightly controlled by beta-adrenoreceptors and the locus coeruleus. *Hippocampus* 25(11):1285-1298.
**DOI.** [10.1002/hipo.22436](https://doi.org/10.1002/hipo.22436). Crossref record matches.
**How read.** Full text, open access, from Europe PMC (PMC6680149), Methods and Results. Figures not downloaded.

**Values.** Freely moving rats, field potentials at medial perforant path to DG synapses. A weak stimulus (three 200 Hz bursts) gave potentiation lasting under 3 hours; given during 10 minutes in a new holeboard it gave potentiation lasting "at least 24 h" (24 h population spike, F(1,13) = 26.5, P < 0.0005; n = 9 against 6). In the same holeboard a week later, now familiar, the weak stimulus "failed to elicit LTP". Propranolol blocked the effect. Sizes are in figures only, not read.

**Reading.** Exploring a new place lets perforant-path synapses onto granule cells potentiate lastingly. The potentiation here is driven by electrical stimulation of a fibre bundle, so it shows that novelty enables lasting plasticity at these synapses, not that the potentiated synapses are the ones carrying the shared signal.

**Grade C** for this link (field potentials, stimulus-driven, no measure of which synapses or of reliability).

### Cholvin and Bartos 2026 and Woods 2020

Both report gains with experience only on the granule-cell side: decoding and single-unit reliability rise over days in granule cells and not in MEC or LEC axons (section 1), and odour learning raises granule-cell decoding from about 66% to 87% against 54% to 67% in LEC, with a larger change in the granule-cell code (section 3).

### Not read

- Moser EI, Moser MB, Andersen P (1994). Potentiation of dentate synapses initiated by exploratory learning in rats: dissociation from brain temperature, motor activity, and arousal. *Learning & Memory* 1:55-73. doi 10.1101/lm.1.1.55, DOI checked on Crossref. The journal site served a bot check; not read, no values used.

---

## 8. Other papers read

**Stefanini F, Kushnir L, Jimenez JC and colleagues (2020).** A distributed neural code in the dentate gyrus and in CA1. *Neuron* 107(4):703-716.e4. doi [10.1016/j.neuron.2020.05.022](https://doi.org/10.1016/j.neuron.2020.05.022), Crossref record matches. Author manuscript on PubMed Central (PMC7442694), read through a browser up to the Discussion. Miniscope imaging of granule cells in freely moving mice in one open field: "1109 DG cells across 3 animals, among which 352 (32%) were significantly tuned to position". Position decoded from a few tens of granule cells with median error "comparable to the animal size"; cells not tuned to position still decoded it; decoding held across training and test periods up to 18 minutes apart. No input recording, no repeat-against-similar design, values in figures. Not convertible; grade B for what it measures.

**Gómez-Ocádiz R and colleagues (2022).** A synaptic signal for novelty processing in the hippocampus. *Nature Communications* 13:4122. doi 10.1038/s41467-022-31775-6, Crossref record matches. Full text from Europe PMC (PMC9287442), Results read. Granule cells depolarise by about 1 mV on entering a new virtual environment, blocked by atropine. Not a reliability or weight-alignment measure; not used.

**Leutgeb JK, Leutgeb S, Moser MB, Moser EI (2007).** Pattern separation in the dentate gyrus and CA3 of the hippocampus. *Science* 315:961-966. doi 10.1126/science.1135801, DOI checked on Crossref. No open full text found, as in `dg_ca3_lure_similarity.md`. Its morphed-box population correlations, the closest rodent graded series, remain unread.

**Danielson 2016 and Pofahl 2021** were read for `dg_ca3_lure_similarity.md`. Danielson 2016 gives population vectors of mean rates for granule cells on contexts A, B, B with values in figures only and no input; Pofahl 2021 gives event rates, not reliability. Neither adds a population input-output value.

---

## 9. Arithmetic

Exponent from a paired measure: k = ln(out) / ln(in), with in and out the same quantity in the input region and in granule cells.

- Woods 2020, same odour, raw population correlation: in 0.145, out 0.165. k = ln 0.165 / ln 0.145 = −1.802 / −1.931 = 0.93. Reading error ±0.01 on each bar: k from ln 0.175 / ln 0.135 = 0.87 to ln 0.145 / ln 0.155 = 1.04.
- Woods 2020, different odours, raw: in 0.07, out 0.052. k = −2.956 / −2.659 = 1.11 (1.05 to 1.18 for ±0.005).
- Woods 2020, different odours relative to each region's repeat: in 0.07 / 0.145 = 0.48, out 0.052 / 0.165 = 0.32. k = ln 0.315 / ln 0.483 = 1.59 (1.15 to 2.24 over the reading error).

What a granule-cell exponent means for CA3's lure keep ratio, using `results/e89.md`: exponents add over stages, CA3 adds 0.68 to 1.05, and the keep ratio is 0.681^(k_total − 1), which reproduces E89's table (k_total 1.00, 1.27, 1.86 give 1.00, 0.90, 0.72). The recorded CA3 ratio is 0.72 to 1.23 (`dg_ca3_lure_similarity.md`).

| DG k | k_total | CA3 keep ratio | Against recorded 0.72 to 1.23 |
|---|---|---|---|
| 0.93 (Woods, repeat) | 1.61 to 1.98 | 0.79 to 0.69 | at the lower edge |
| 1.11 (Woods, different odours, raw) | 1.79 to 2.16 | 0.74 to 0.64 | at or below the edge |
| 1.59 (Woods, different odours, relative) | 2.27 to 2.64 | 0.61 to 0.53 | below |
| 0.48 to 0.67 (Cholvin, single units, E89) | 1.16 to 1.72 | 0.94 to 0.76 | inside |
| 2.3 (model) | 2.98 to 3.35 | 0.47 to 0.40 | below |

## Summary table

| Quantity | Recorded value | Unit | Converts to out = in^k? | k, with arithmetic | Source | Grade |
|---|---|---|---|---|---|---|
| LEC and granule-cell population, same odour, trial to trial | LEC 0.145, GC 0.165 (by eye, NS) | Pearson r of single-trial population vectors over all cells, mean over 7 and 8 mice | Yes, as raw shares | ln 0.165 / ln 0.145 = 0.93 (0.87 to 1.04) | Woods 2020, Fig. 3E | C |
| Same, different odours | LEC 0.07, GC 0.052 (by eye) | Same | Yes, raw; or relative to own repeat | raw ln 0.052 / ln 0.07 = 1.11; relative ln 0.315 / ln 0.483 = 1.59 | Woods 2020, Fig. 3E | C |
| Odour decoding, six odours, 189 cells | LEC about 52%, GC about 77%; chance 16.7% (by eye) | Share of test trials classified correctly | No | | Woods 2020, Fig. 3C | C |
| Odour decoding before and after learning, three odours | GC 66% to 87%, LEC 54% to 67%; chance 33% (by eye) | Same | No | | Woods 2020, Fig. 5M | C |
| Context decoding, MEC axons against GCs, 75 units, days 1 to 5 | MEC 0.287 to 0.260; GC 0.278 to 0.196; LEC 0.47 to 0.50 (exact) | Share of 100 ms bins assigned to the wrong track; chance about 0.49 | No | | Cholvin 2026, Fig. 3e source data | B |
| Spatial decoding, same | MEC 86.4 to 82.8 cm; GC 80.5 to 60.4 cm (exact) | Mean distance from true position; chance about 137 cm | No | | Cholvin 2026, Fig. 3g source data | B |
| Share of imaged units active | MEC 0.86 to 0.92, LEC 0.76 to 0.83, GC 0.28 to 0.35 (by eye) | More than 1 event per minute, all imaged units | No | | Cholvin 2026, Fig. 2b | B |
| Context and spatial decoding, familiar tracks, 50 units, DG | context MEC about 0.455, GC about 0.39; spatial about 127 and 105 cm (by eye) | As above; chance 0.5 | No | | Cholvin 2021, Fig. 4C,D | B |
| Time to 90% context accuracy | 2026: MEC 7.3 s, GC 8.5 s, GC day 1 14.9 s to day 5 4.3 s; 2021: MEC 57.4 s, GC 21.9 s (printed) | Seconds of observation, 75 or 50 units | No | | Cholvin 2026 and 2021, text | B |
| GC population, familiar track blocks and between tracks | F-F′ about 0.42, F-N about 0.31; kept 0.74; CA2/3 0.19, CA1 0.46 | PoV correlation of block-averaged maps, all cells | No input | | Hainmueller 2018, Fig. 2e | B |
| GC population, day to day | about 0.31; CA2/3 0.13, CA1 0.25 | PoV correlation between days | No input | | Hainmueller 2018, Extended Data | B |
| GC single-cell maps, similar track and very different track | kept 0.48 (0.30 / 0.62); decorrelation 0.32 and 0.29, not different; CA1 0.03 and 0.18 (printed) | Mean map correlation of spatially modulated cells | No input | | Allegra 2020, Figs. 1I, 3E, 3G | B |
| Identified GC and MC population after one added cue | GC 0.7, 0.4, 0.6; MC 0.5, 0.2, 0.4 before, at and after the cue (printed) | PV correlation to pre-cue laps, laps 1 to 8 | No input, no repeat baseline | | Jung 2019, text | C |
| GCs with place fields over days on a new belt | 7.3% day 1 to about 32% days 13 to 20 (printed) | Share of putative GCs | No | | Kim 2020, text | B |
| Perforant-path potentiation with new exploration | weak stimulus gives LTP over 24 h in a new holeboard, not in a familiar one (statistics printed) | Field EPSP and population spike | No | | Hansen 2015, text | C |
| MEC axon against single GC, repeat (carried over) | k 0.48 to 0.67 | Single-unit map correlations | Yes | from `results/e89.md` | Cholvin 2021, 2026 | B |

## Still unknown

- A population repeat value for MEC input and granule cells on the same track after one exposure. Cholvin 2026 gives decoding, not population correlation; a population-vector correlation from its data would settle the k for spatial input directly.
- Granule-cell population similarity for graded, designed lures with the input measured. The only paired similar-stimulus value is across six different odours.
- Leutgeb 2007's morphed-box population correlations. Closed access.
- Whether the LEC neurons imaged by Woods and colleagues are the ones projecting to the DG, and how their noise compares with granule-cell somata.
- Moser 1994's size of exploration-induced potentiation. Behind a bot check.
