# Recorded entorhinal and dentate responses repeat far below 0.95 when the same environment is shown again

These notes collect recorded values for one quantity: how much of the response in entorhinal cortex (EC) and in the dentate gyrus (DG) is the same when an animal or a person meets the same stimulus a second time, and how that compares with a similar stimulus. Five papers were read in full. None of them measures the share of an entorhinal population code that a repeated picture reproduces, so every value below is a neighbouring measure with its own unit.

In mice running the same virtual track, the activity of a single medial entorhinal (MEC) axon correlates 0.2 to 0.4 from one run to the next, and a single granule cell 0.3 to 0.5. Averaging raises both: maps averaged over five runs correlate about 0.67 for MEC axons and 0.77 for granule cells, and maps averaged over a whole session correlate about 0.8 and 0.9 from one day to the next. A different track gives about 0 in both. In each study the granule cells repeat more reliably than their entorhinal input. In mice tagged with activity-dependent genes, re-exposure to the same context reactivates 11 to 15% of tagged granule cells, which equals the share of all granule cells active (chance), while a similar context reactivates 6% (below chance). In human fMRI, CA3/DG activity to a repeated picture is suppressed, and activity to a highly similar lure is close to that for a new picture.

Three unit caveats apply to every comparison with a model value. Correlations of calcium signals mix real variability with measurement noise, so they set a lower bound on repeatability; the bound rises with averaging and its ceiling was not measured. The mouse values come from units selected for spatial tuning on a track, with no pictures. The gene-tagging and fMRI values measure which cells or voxels respond, pooled over minutes or over many trials, and say nothing about one trial against the next.

---

## 1. Cholvin and Bartos 2026

**Reference.** Cholvin T, Bartos M (2026). The dentate gyrus efficiently converges LEC and MEC inputs into multimodal, highly specific and reliable environmental representations. *Nature Neuroscience* 29:1166-1180.
**DOI.** [10.1038/s41593-026-02240-0](https://doi.org/10.1038/s41593-026-02240-0). Crossref record matches title, authors, journal, volume and pages.
**How read.** Full text, open access, from PubMed Central (PMC13156041) through Europe PMC. Figure 2 and Extended Data Figure 10 downloaded from the publisher and read by eye. Supplementary Table 1 (exact statistics) not read.

**Preparation.** Head-fixed mice, two-photon calcium imaging (GCaMP6s) of lateral entorhinal (LEC) axons and MEC axons inside the DG, and of granule cells in a separate cohort, on 4 m virtual tracks, 30 runs per day for five days, alternating between a familiar and a novel track in blocks of five runs. "This experiment comprised 41 datasets (12 LEC, 15 MEC and 14 GC datasets), totaling 1,310, 1,389 and 2,027 axons/cells, respectively." (Results, "Multiday axonal recordings of LEC and MEC projections to the DG in familiar and novel virtual environments"). Figure 2 legend: "Forty-one datasets from 23 mice in total".

**What was measured.** "The trial-to-trial reliability was computed by calculating the pairwise cross-correlations between the calcium signals of all individual runs in one session on the same track and then averaging the obtained values for each cell." (Methods, "Spatial correlation (similarity between contexts/remapping) and trial-to-trial reliability"). Activity maps use 80 bins of 5 cm. Values are for axons or cells with a place field only. Chance is 0 for an untuned unit; no shuffle value is printed.

**Values.**

- Text, no number printed: "we computed the trial-to-trial reliability, which was lowest for LEC inputs, intermediate for MEC axons and highest for GCs (Fig. 2g) and improved over days only in GCs." (Results, "Activity and spatial tuning of LEC and MEC inputs in the DG improve less with learning than their target GCs").
- Figure 2g, means read by eye, familiar track, days 1 to 5: LEC axons 0.11 to 0.17; MEC axons 0.34 to 0.38; granule cells 0.49 to 0.54. Novel track: LEC 0.13 to 0.22; MEC 0.35 to 0.40; granule cells 0.44 on day 1 rising to 0.52.
- Figure 2m, same familiar track on consecutive days, session-average place-field map correlation, medians read by eye: LEC about 0.15 to 0.35 (n = 64 to 75 axons); MEC about 0.77 to 0.80 (n = 652 to 684); granule cells about 0.88 to 0.90 (n = 479 to 531).
- Figure 2p, printed in the figure, share of place units with day-to-day correlation r ≥ 0.6 on the familiar track: LEC 12 to 30%; MEC 70 to 73%; granule cells 77 to 85%. Share with r ≤ 0.1: MEC 5 to 8%; granule cells 5 to 10%.
- Figure 2o, familiar against novel track on the same day, medians read by eye: LEC 0.18 to 0.45; MEC about -0.05 to 0; granule cells about 0.03 to 0.06. Text: "Approximately 60% of MEC inputs and GCs exhibited strong global remapping (r ≤ 0.1), whereas approximately 20% of GCs showed high PF correlations, indicating context generalization (r ≥ 0.6; Fig. 2r)." (Results, "LEC/MEC inputs and GCs show different preferences for rate versus global remapping"). Figure 2r prints r ≥ 0.6 for 9 to 10% of MEC axons and 19 to 23% of granule cells.
- A second experiment used two tracks with the same walls and floor and the same four objects, odor, sound and reward in a different order (431 LEC axons, 632 MEC axons, 650 granule cells in five, seven and five mice). Extended Data Figure 10f,h,i, medians read by eye, familiar against rearranged track: MEC about 0.05 to 0.10; granule cells about 0 to 0.12; LEC about -0.1. Text: "MEC inputs showed higher spatial correlations in Exp2 than in Exp1, pointing to higher representational overlap in Exp2 (Extended Data Fig. 10h), an effect also observed in GCs although to a much lesser extent" (Results, "Comparisons between Exp1 and Exp2 confirm a higher ability of GCs to discriminate between contexts than their MEC/LEC inputs").

**Reading for the model link.** Same-track repeats give 0.35 (single runs) to 0.8 (session averages) in MEC input and 0.5 to 0.9 in granule cells. The paper's "similar" pair of tracks still gives correlations near 0, so it does not supply a lure value in the 0.6 to 0.7 range.

**Grade B.** Peer reviewed, large n, measures run-to-run repeatability of EC input and DG output directly in the same preparation; values read from figures, spatial track in place of a picture, place-tuned units only, calcium signals.

---

## 2. Cholvin, Hainmueller and Bartos 2021

**Reference.** Cholvin T, Hainmueller T, Bartos M (2021). The hippocampus converts dynamic entorhinal inputs into stable spatial maps. *Neuron* 109(19):3135-3148.e7.
**DOI.** [10.1016/j.neuron.2021.09.019](https://doi.org/10.1016/j.neuron.2021.09.019). Crossref record matches.
**How read.** Full text, open access, from PubMed Central (PMC8516433) through Europe PMC. Figures 2 and 3 downloaded from the publisher and read by eye. Table S1 not read.

**Preparation.** Head-fixed mice, two-photon calcium imaging of MEC boutons in CA1, CA3 and DG and, in a separate cohort, of principal cells in each area, on two different 4 m virtual tracks (A and B) familiar for at least 10 days. One session is 30 runs: three blocks of five runs on each track, alternating. "for MEC boutons, 12 experiments in 5 animals in CA1 (5593 boutons), 14 experiments in 4 animals in CA3 (7818 boutons), and 14 experiments in 4 animals in the DG (7455 boutons); for hippocampal PCs, 12 experiments in 7 animals in CA1 (1955 cells), 14 experiments in 5 animals in CA3 (2019 cells), and 23 experiments in 6 animals in the DG (3133 cells)." (STAR Methods, "Behavioral paradigm for imaging sessions").

**What was measured.** Trial-to-trial reliability: "calculating the pairwise cross-correlations between the calcium signals of all individual runs in one session on the same track and then averaging the obtained values for each cell / bouton." Consistency: "the cross-correlation between the average activity of the first and the second block of five consecutive runs on the same track and session (short-term consistency; A versus A')" and first against third block (A versus A''). Between tracks: "the correlation of mean activity maps for runs in context A and runs in context B". (STAR Methods, "Place field consistency, similarity between contexts and trial-to-trial reliability"). Place-tuned boutons and cells only. Chance is 0.

**Values.**

- Text, no number printed: "reliability considerably improved from MEC inputs to downstream place cells in the DG and CA1 but remained unchanged in CA3 (Figure 2C)." (Results, "Improved stability of spatial representation in CA1 and DG PCs compared with MEC inputs").
- Figure 2C, single-run reliability, medians read by eye: MEC boutons in CA1 0.15 (n = 207), in CA3 0.17 (n = 600), in DG 0.18 (n = 661); CA1 pyramidal cells 0.26 (n = 457); CA3 pyramidal cells 0.16 (n = 545); granule cells 0.30 (n = 263).
- Figure 2D to 2G, five-run block averages on the same track, medians read by eye. First against second block (A-A'): MEC boutons in CA1 0.49, in CA3 0.61, in DG 0.67; CA1 cells 0.67; CA3 cells 0.47; granule cells 0.77. First against third block (A-A''): MEC boutons 0.48, 0.58, 0.57; CA1 cells 0.54; CA3 cells 0.37; granule cells 0.73.
- Different track, all runs, printed: "MEC inputs showed low activity map correlations in all hippocampal subfields, with lowest values in the DG (CA1: 0.17 ± 0.03; CA3: 0.1 ± 0.01; DG: 0.06 ± 0.01; Table S1)" (Results, "MEC inputs differentially represent contexts when compared with hippocampal PCs"). Figure 3D medians by eye: granule cells about 0.2; CA1 cells 0.15; CA3 cells 0.06.
- Figure 3E, first block on A against first block on B, medians by eye: MEC boutons in DG about -0.02; granule cells about 0.15.
- Measurement check stated by the authors: "our simultaneous recordings from CA3 somata and their Schaffer-Collateral boutons revealed no difference in trial-to-trial reliability or place field stability in separate blocks of runs in the same environment" (same section).

**Reading for the model link.** On a repeat of the same track within one session, block-averaged MEC input to the DG correlates about 0.67 and granule-cell output about 0.77. Single runs correlate 0.18 and 0.30. The DG output is more repeatable than its MEC input in both measures.

**Grade B.** Peer reviewed, large n, direct comparison of MEC input and DG, CA3 and CA1 output on repeats of the same environment; medians read from figures, spatial track, place-tuned units, calcium signals, input and output imaged in different mice.

---

## 3. Quian Quiroga, Reddy, Koch and Fried 2007

**Reference.** Quian Quiroga R, Reddy L, Koch C, Fried I (2007). Decoding visual inputs from multiple neurons in the human temporal lobe. *Journal of Neurophysiology* 98(4):1997-2007.
**DOI.** [10.1152/jn.00125.2007](https://doi.org/10.1152/jn.00125.2007). Crossref record matches.
**How read.** Full text on the journal site, which marks the article free to read. Supplementary material not read.

**Preparation.** Single and multi units in epilepsy patients viewing pictures. "The data come from 34 sessions in 11 patients" and "we report data from sites in the hippocampus, amygdala, entorhinal cortex, and parahippocampal gyrus." Pictures "were displayed six times each in pseudorandom order for 1 s." (Methods, "Subjects and recordings").

**Values.** The paper pools all medial temporal lobe units. It prints no reliability or decoding value separately for entorhinal cortex or hippocampus.

- "we recorded from 1,547 MTL units (552 single units and 995 multiunits; with an average of 45.5 units per session). Of these units, 265 (17.1%; 131 single units and 134 multiunits) had a significant response (see methods) to at least one picture." (Results).
- Best session, 19 responsive units, 32 pictures, leave-one-out over six presentations, spike counts 300 to 1,000 ms: "The percentage of hits (mean across the diagonal) was 35.4%, which is significantly better than chance (1 of 32 images, i.e., 3.1%)" (Results, "Population decoding").
- "an average of 4.14 spikes (SD: 4.47; average number of spikes between 300 and 600 ms poststimulation over all responsive units for their corresponding responsive pictures) were sufficient to specify which image was present." (Results, "Results for all sessions").
- Figure 3 legend, on five hippocampal units: "Such patterns of responses were consistent across trials." No number is attached.

**Reading for the model link.** The paper shows that repeated presentations of a picture drive the same few medial temporal units often enough to decode identity at about ten times chance from a handful of cells. It gives no value for how much of an entorhinal or dentate population response repeats.

**Grade C.** Peer reviewed and human, but no value by region and no reliability measure; decoding accuracy from 2 to 19 pooled units is an indirect measure.

---

## 4. Deng, Mayford and Gage 2013

**Reference.** Deng W, Mayford M, Gage FH (2013). Selection of distinct populations of dentate granule cells in response to inputs as a mechanism for pattern separation in mice. *eLife* 2:e00312.
**DOI.** [10.7554/eLife.00312](https://doi.org/10.7554/eLife.00312). Crossref record matches.
**How read.** Full text, open access, from PubMed Central (PMC3602954) through Europe PMC. Figures 3 and 6 downloaded from PubMed Central and read by eye; the text prints statistics but no percentages.

**Preparation.** TetTag mice: cells active while doxycycline is withdrawn keep a lasting tag (tau-LacZ). Mice explored a context for 10 minutes on each of two days (tagging), went back on doxycycline, received an immediate shock two days later, and were tested for 3 minutes one day after that, then killed 1 hour later. Cells active in the test were marked by an immediate-early gene (FOS in CA1, EGR1 in the DG).

**What was measured.** "we designated the percentage of IEG positive neurons in the total numbers of neurons quantified as the activation rate" and "we quantified the percentage of LacZ+IEG double positive neurons in the LacZ tagged population (designated as the reactivation rate)." (Results, "Preferential reactivation of CA1 neuronal population involved in learning by memory recall"). Chance for the reactivation rate is the activation rate. The reactivation index is log10(reactivation rate / activation rate), with chance = 0 (Materials and methods, "The reactivation index").

**Values, experiment 1: same context (preA, n = 12) against a completely different context (preC, n = 11).** Figure 3E to 3G, read by eye.

- DG, same context: activation 12.7%, reactivation 14.7%, index about +0.05. Text: "chance = 0: preA, t11 = 1.550, p>0.14".
- DG, different context: activation 11.8%, reactivation 7.2%, index about -0.22. Text: "preC, t10 = 5.314, p<0.0003".
- CA1, same context: activation 50%, reactivation 72%, index about +0.16 ("preA, t11 = 12.12, p<0.0001"). Different context: 48% and 55%, index about +0.04 (not different from chance).

**Values, experiment 2: same context (testA, n = 10) against a similar context (testB, n = 11).** Context B "was modified from context A by altering the shape of the chamber with a curved plastic board, changing the olfactory cues, and changing distal visual cues" (Materials and methods, "Contextual fear conditioning: experiment 2"). Figure 6E to 6G, read by eye.

- DG, same context: activation 11.3%, reactivation 11.1%, index about -0.01 ("t9 = 0.4784, p>0.64").
- DG, similar context: activation 13.5%, reactivation 6.3%, index about -0.35 ("t10 = 8.321, p<0.0001").
- CA1, same context: 54% and 74%, index about +0.13. Similar context: 53% and 74%, index about +0.14. "the reactivation indexes for CA1 were not significantly different between testA and testB mice".
- Summary sentence: "Unlike CA1 pyramidal neurons, DGCs activated by learning an event were not preferentially reactivated by retrieving the same memory." (Results, "Selection of distinct populations of DGCs to represent different events in the DG").

**Reading for the model link.** By gene tagging, a repeat of the same context reactivates tagged granule cells at chance (index 0), and a similar context reactivates them at about half of chance. The DG still separates repeat from lure in this measure, as a difference between chance and below chance, with no above-chance overlap on the repeat. Calcium imaging in papers 1 and 2 gives a different result: most place-tuned granule cells keep their fields across days.

**Grade B.** Peer reviewed, 10 to 12 mice per group, same, similar and different contexts in one design with a stated chance level; indirect measure (gene expression over minutes), tag and test three days apart with a shock between, values read from bar charts, no entorhinal measure.

---

## 5. Lacy, Yassa, Stark, Muftuler and Stark 2011

**Reference.** Lacy JW, Yassa MA, Stark SM, Muftuler LT, Stark CEL (2011). Distinct pattern separation related transfer functions in human CA3/dentate and CA1 revealed using high-resolution fMRI and variable mnemonic similarity. *Learning & Memory* 18(1):15-18.
**DOI.** [10.1101/lm.1971111](https://doi.org/10.1101/lm.1971111). Crossref record matches.
**How read.** Full text on PubMed Central (PMC3023966), read in a browser. Figure 3 read by eye. Supplemental material not read.

**Preparation.** "Eighteen participants (six males, 12 females; mean age = 20.8, SD = 2.8) performed an incidental encoding task indicating, via button press, whether images were of indoor or outdoor objects (2 sec each, 0.5 sec ISI)." fMRI at 3 T, 1.5 mm voxels. CA3 and DG cannot be separated and are reported as one region.

**What was measured.** fMRI repetition suppression in voxels selected for a first-against-repeat difference. "The sum of the resultant fit coefficients over the expected hemodynamic response (∼3–12 sec after trial onset) was taken as the model's estimate of the response to each trial type." "Foil items presented only once served as an implicit, nonzero baseline condition", so a new picture is near 0 and a full repeat is the most negative value. This is an activity level averaged over voxels and trials. It is not a pattern correlation and gives no share of a code.

**Values.** Figure 3A, mean beta coefficient read by eye (error bars about ±0.1):

| Condition | CA1 | CA3/DG |
|---|---|---|
| Repeat | -0.50 | -0.47 |
| High-similarity lure | -0.40 | -0.12 |
| Low-similarity lure | -0.21 | -0.10 |
| First presentation | +0.03 | +0.10 |

- "For high similarity lures, activity in the CA3/DG was significantly higher than activity in CA1 (t(17) = 2.22, P < 0.05; Fig. 3A). There was no regional difference in activity for low similarity lures (t(17) = 0.80) or for first presentations (t(17) = 0.89)."
- Shape: "CA1 responded in a seemingly graded fashion to changes in input from none (repetition) to small (high similarity) to moderate (low similarity) to large (first). In contrast, even with a small change in the input, the activity level of CA3/DG increased markedly."
- Finer split: "a significant difference remained between CA1 and CA3/DG in the highest-similarity lure bin (t(17) = 2.21, P < 0.05)."
- Entorhinal cortex: "repetition-sensitive voxels were found throughout the MTL (CA1, CA3/DG, subiculum, entorhinal, perirhinal, and parahippocampal cortices)"; no entorhinal value is given.

**Reading for the model link.** In human CA3/DG a repeat and a highly similar lure differ by about 0.35 beta units out of a full repeat-to-new range of about 0.57, so the lure sits about 60% of the way to a new picture by eye, and the repeat is fully suppressed. The step is between repeat and the most similar lure. The paper does not say what entorhinal input looked like on those trials.

**Grade B.** Peer reviewed, human, n = 18, repeat, two lure levels and new pictures in one design; indirect measure (fMRI adaptation), CA3 and DG pooled, values read from a small figure, liberal voxel selection, no entorhinal values.

---

## Summary table

| Quantity | Value | Unit and chance level | Preparation | Source | Grade |
|---|---|---|---|---|---|
| MEC axons in DG, same track, run to run | 0.34 to 0.40 (mean, by eye) | Mean pairwise correlation of single-run calcium activity over 80 position bins, place-tuned axons; chance 0 | Mouse, virtual track, 30 runs per session | Cholvin and Bartos 2026, Fig. 2g | B |
| LEC axons in DG, same track, run to run | 0.11 to 0.22 (mean, by eye) | Same | Same | Same | B |
| Granule cells, same track, run to run | 0.44 to 0.54 (mean, by eye) | Same | Same | Same | B |
| MEC boutons in DG, same track, run to run | 0.18 (median, by eye) | Same measure; chance 0 | Mouse, virtual track, familiar | Cholvin et al. 2021, Fig. 2C | B |
| Granule cells, same track, run to run | 0.30 (median, by eye) | Same | Same | Same | B |
| CA3 and CA1 cells, same track, run to run | 0.16 and 0.26 (median, by eye) | Same | Same | Same | B |
| MEC boutons in DG, same track, block to block | 0.67 short, 0.57 long (median, by eye) | Correlation of place maps averaged over five runs, first against second or third block; chance 0 | Same | Cholvin et al. 2021, Fig. 2D | B |
| Granule cells, same track, block to block | 0.77 short, 0.73 long (median, by eye) | Same | Same | Cholvin et al. 2021, Fig. 2E | B |
| CA3 cells, same track, block to block | 0.47 short, 0.37 long (median, by eye) | Same | Same | Same | B |
| MEC axons in DG, same track, day to day | 0.77 to 0.80 median (by eye); 70 to 73% of axons r ≥ 0.6 (printed in figure) | Correlation of session-average place maps on consecutive days; chance 0 | Mouse, familiar virtual track | Cholvin and Bartos 2026, Fig. 2m,p | B |
| Granule cells, same track, day to day | 0.88 to 0.90 median (by eye); 77 to 85% of cells r ≥ 0.6 (printed in figure) | Same | Same | Same | B |
| MEC input, different track | 0.06 ± 0.01 (printed); about -0.05 to 0 (median, by eye) | Correlation of place maps between two tracks; chance 0 | Mouse, two dissimilar tracks | Cholvin et al. 2021 text; Cholvin and Bartos 2026, Fig. 2o | B |
| Granule cells, different track | about 0.2 (2021) and 0.03 to 0.06 (2026), medians by eye; 19 to 23% of cells r ≥ 0.6 | Same | Same | Cholvin et al. 2021, Fig. 3D; Cholvin and Bartos 2026, Fig. 2o,r | B |
| MEC input and granule cells, rearranged track with same walls and objects | MEC 0.05 to 0.10; granule cells 0 to 0.12 (medians, by eye) | Same | Mouse, objects and cues reordered on one background | Cholvin and Bartos 2026, Ext. Data Fig. 10 | B |
| Tagged granule cells reactivated, same context | 14.7% and 11.1% against 12.7% and 11.3% of all cells (by eye); index about 0 | Share of tagged cells expressing EGR1 after the test; chance is the activation rate | Mouse, tag over two 10-minute exposures, test three days later, n = 12 and 10 | Deng et al. 2013, Fig. 3F, 6F | B |
| Tagged granule cells reactivated, similar context | 6.3% against 13.5% (by eye); index about -0.35 | Same | Same design, n = 11 | Deng et al. 2013, Fig. 6F,G | B |
| Tagged granule cells reactivated, different context | 7.2% against 11.8% (by eye); index about -0.22 | Same | Same design, n = 11 | Deng et al. 2013, Fig. 3F,G | B |
| Tagged CA1 cells reactivated, same, similar, different context | 72 to 74%, 74%, 55% against 48 to 54% of all cells (by eye) | Share of tagged cells expressing FOS; chance is the activation rate | Same | Deng et al. 2013, Fig. 3E, 6E | B |
| Human CA3/DG activity: repeat, high-similarity lure, low-similarity lure, new | -0.47, -0.12, -0.10, +0.10 (by eye) | fMRI beta summed 3 to 12 s, relative to single-presentation foils; no chance level | Human, n = 18, incidental viewing | Lacy et al. 2011, Fig. 3A | B |
| Human CA1 activity, same conditions | -0.50, -0.40, -0.21, +0.03 (by eye) | Same | Same | Same | B |
| Human entorhinal cortex, repeat against lure | Not reported | Repetition-sensitive voxels present, no values | Same | Lacy et al. 2011 | not available |
| Human medial temporal units, six presentations of a picture | 35.4% correct in the best session; chance 3.1% | Leave-one-out decoding of picture identity from spike counts, 300 to 1,000 ms, 19 responsive units, regions pooled | Human patients, 34 sessions, 11 patients | Quian Quiroga et al. 2007 | C |
| Human entorhinal or hippocampal reliability by region | Not reported | | | Quian Quiroga et al. 2007 | not available |
