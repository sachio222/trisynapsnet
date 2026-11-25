# Decision stage: how recollection and familiarity become an old/new answer

This file collects recordings and lesion results from the brain regions that turn memory evidence into an old/new answer. Recollection here means retrieval of details of the study event, which depends on the hippocampus. Familiarity means a graded sense that an item was seen before, which depends on perirhinal cortex. The question is which rule combines them: a sum of the two strengths, a maximum, a recollection threshold with familiarity as a fallback (the dual-process signal-detection model of Yonelinas, DPSD), or recall-to-reject (a lure is rejected when the recalled study item does not match it).

Main finding: no recording measures the combination rule or a weight for either input. The recordings show that recollection and familiarity reach the decision regions as separate signals in separate places (a step-like recollection signal in angular gyrus, a graded familiarity signal in intraparietal sulcus that is lower for recollected items than for confidently familiar ones), and that cells closer to the response carry one graded variable that follows the choice rather than the truth. Lesions of lateral prefrontal cortex reduce familiarity estimates by 17 to 30% and leave recollection unchanged. That pattern fits two separate routes into the answer, as in DPSD, better than one summed strength built in one place. It does not separate DPSD from a weighted sum, and no human lesion or recording of these regions used similar lures.

Quotes are verbatim. "Read in full" means the whole text was read from PubMed Central, Europe PMC or an author-hosted copy. Every DOI was checked on Crossref (title, journal, volume, pages, year and first author match).

## Read in full

### Rutishauser U, Aflalo T, Rosario ER, Pouratian N, Andersen RA (2018)
Single-neuron representation of memory strength and recognition confidence in left human posterior parietal cortex. Neuron 97:209-220.e3. doi 10.1016/j.neuron.2017.11.029, PMC5754243 (author manuscript).
- Region and method: left posterior parietal cortex (putative AIP, Talairach (-36,-48,53) and (-38,-53,46)); single units from 96-channel Utah arrays in two tetraplegic people; old/new recognition with a 1 to 6 confidence scale.
- Behaviour (section 2.1): "average AUC: 0.85±0.05, ±s.d."; "average slope of z-transformed ROC was 0.79±0.24, significantly less than 1, p=0.008".
- Cells (section 2.3): "the response of 166 (12%...) neurons indicated whether a stimulus was novel or familiar"; Type 1 (novel-preferring) n=83, Type 2 (familiar-preferring) n=83.
- Graded with confidence (section 2.4): "AUC high 0.61±0.06 vs. AUC low 0.58±0.08, ±s.d., significantly different p=0.002". Confidence modulation appears "only for a cell's preferred stimulus".
- Choice, not truth (section 2.5): "CP was significantly larger than MP (Fig. 4D-E, p=2e-6, paired sign-test...)"; "MS cell responses signaled choices rather than ground truth."
- Latency (section 2.8): preferred and non-preferred responses "first diverged ... 553ms after stimulus onset on average".
- Combination (Discussion): the authors read the signal as a thresholded continuous variable: "These theories predict an underlying continuous decision variable that is related to the oldness of an item. In turn, the decision variable is thresholded". On recollection: "neurons that signal high-confidence items also signaled low-confidence items (but less reliably so). It thus seems likely that MS cells were modulated by information derived from both recollection-and familiarity processes." They did not test recollection directly ("we did not directly test whether subjects recollected information or not").
- What it gives the model: the readout carries one graded, choice-locked variable. It does not say how the two inputs were added.

### Johnson JD, Suzuki M, Rugg MD (2013)
Recollection, familiarity, and content-sensitivity in lateral parietal cortex: a high-resolution fMRI study. Front Hum Neurosci 7:219. doi 10.3389/fnhum.2013.00219, PMC3661949.
- Method: fMRI, 16 young adults (18 to 24 years), words; test responses were remember (R) or confidence 4 (confident old) to 1 (confident new).
- Behaviour (Table 1, mean proportions, SEM in brackets): sentence-encoded items R 0.66 (0.05), 4: 0.15 (0.04); scene-encoded items R 0.50 (0.05), 4: 0.14 (0.04); new items R 0.08 (0.03), 4: 0.08 (0.03), 3: 0.13 (0.03), 2: 0.29 (0.04), 1: 0.43 (0.06). Accuracy p(hit)/(p(hit)+p(FA)) "higher for items eliciting R judgments compared to 4 judgments ... scene [0.88 vs. 0.70 ...] as well as sentence items [0.91 vs. 0.71 ...]".
- Separate regions (Table 2, MNI peaks): recollection (R greater than 4/3/2/1, masked against the confidence contrast) in left angular gyrus (BA39, 1064 voxels, -51,-53,16, Z 5.41), left posterior cingulate/retrosplenial, medial prefrontal (-7,61,4, Z 4.46), both hippocampi, and right caudate head (19,-12,26, Z 4.96). Familiarity (linear over 4/3/2/1, masked against recollection) in left intraparietal sulcus (BA7/40, 198 voxels, -37,-61,46, Z 4.04), left middle frontal gyrus BA8/9 and BA9/46, left superior parietal lobule, right middle frontal gyrus, right anterior cingulate.
- Non-monotonic familiarity signal (Results, "Non-monotonic effects"): "the difference in activity for 4 vs. R judgments at the peak voxel in intraparietal sulcus that demonstrated the familiarity effect ... gave rise to a significant effect, t(15) = 1.79, P < 0.05 (one-tailed)." Overlap with familiarity voxels in left IPS (-37,-53,44), left SPL and left middle frontal gyrus BA9/46 (Table 4).
- Combination (Discussion): "given the assumptions underlying a widely accepted dual-process model of recognition memory (Yonelinas, 2001), the mean familiarity of recollected test items should be lower than the mean familiarity of items judged old on the basis of familiarity alone." And: "the existence of regions where activity is maximal for highly familiar items and significantly lower for recollected items is inconsistent with models of recognition memory in which recollection and familiarity are held to differ solely in terms of the strength of a common memory signal".
- What it gives the model: two signals at the decision stage, not one. The IPS drop for recollected items is the selection effect a recollection-first rule predicts: recollected items reach "old" without needing high familiarity. The effect is one-tailed P < 0.05 in 16 people, so it is weak.

### Hower KH, Wixted JT, Berryhill ME, Olson IR (2014)
Impaired perception of mnemonic oldness, but not mnemonic newness, after parietal lobe damage. Neuropsychologia 56:409-417. doi 10.1016/j.neuropsychologia.2014.02.014, PMC4075961 (author manuscript).
- Region and method: two patients with bilateral inferior parietal lesions, 13 controls; words, 1 to 6 confidence ROC fitted with the unequal-variance signal-detection model (target mean da, target sd sigma, criteria c2 to c6 on the strength axis).
- Accuracy spared (Table 2a, group fits): da deep 1.63 patients vs 1.52 controls; shallow 0.85 vs 1.02. Sigma 1.53 and 1.56 (patients), 1.31 and 1.22 (controls).
- Criteria shifted on the old side only (Table 2b): c2 0.22 vs 0.15, c3 0.66 vs 0.55, c4 1.26 vs 0.87, c5 2.07 vs 1.08, c6 2.97 vs 1.36 (patients vs controls). Individual fits: c5 and c6 differ, "t(11) = 2.81, p = .02 and t(11) =3.08, p = .01" (Results).
- Quote (Results): "neither patient made a single high-confidence false alarm, whereas the controls made many."
- What it gives the model: parietal damage moves where high-confidence "old" criteria sit and leaves discrimination intact. It is evidence on criterion placement, not on how evidence is combined.

### Simons JS, Peers PV, Mazuz YS, Berryhill ME, Olson IR (2010)
Dissociation between memory accuracy and memory confidence following bilateral parietal lesions. Cereb Cortex 20:479-485 (online 2009). doi 10.1093/cercor/bhp116, PMC2803741.
- Method: unilateral and bilateral parietal lesion patients, source memory for sentences and drawings, with confidence.
- Numbers (Experiment 2): corrected old/new recognition, controls mean 0.73 (SD 0.25) vs bilateral patients 0.97 (SD 0.04); old/new recognition confidence 0.92 (SD 0.11) vs 0.99 (SD 0.11). Experiment 3: old/new 0.82 (SD 0.02) patients vs 0.71 (SD 0.19) controls.
- Quote (Discussion): "the present study demonstrated a dissociation between intact source recollection and impaired recollection confidence in patients with bilateral parietal lesions."
- What it gives the model: recollection accuracy does not need parietal cortex; confidence in recollection does.

### Aly M, Yonelinas AP, Kishiyama MM, Knight RT (2011)
Damage to the lateral prefrontal cortex impairs familiarity but not recollection. Behav Brain Res 225:297-304. doi 10.1016/j.bbr.2011.07.043, PMC3170503 (author manuscript).
- Method: 13 patients with unilateral lateral prefrontal lesions (7 left, 6 right), 26 age-matched controls; words, 6-point confidence ROC fitted with DPSD (recollection as a probability, familiarity as d').
- Estimates (Table 3, mean (SEM)): shallow encoding, left controls R 0.26 (0.04), F 1.02 (0.08); left LPFC R 0.36 (0.08), F 0.71 (0.21); right controls R 0.14 (0.04), F 0.82 (0.06); right LPFC R 0.22 (0.05), F 0.59 (0.21). Deep encoding, left controls R 0.50 (0.05), F 1.28 (0.11); left LPFC R 0.50 (0.07), F 0.95 (0.18); right controls R 0.47 (0.04), F 0.94 (0.08); right LPFC R 0.37 (0.10), F 0.78 (0.23).
- Quote (Results, Familiarity): "Estimates of familiarity in the shallow encoding condition were reduced by 30% and 28% in the left and right LPFC groups ... In the deep encoding condition, estimates of familiarity were reduced by 25% for the left LPFC group and 17% for the right LPFC group." Group by process interaction "F(1,36)=4.30, p=.045".
- Interpretation (Abstract): "the lateral prefrontal cortex plays a critical role in the monitoring or decision processes required for accurate familiarity-based recognition responses."
- What it gives the model: familiarity reaches the answer through lateral prefrontal cortex; recollection does not need it. Range of familiarity loss: 17% to 30%.

### Budson AE, Dodson CS, Vatner JM, Daffner KR, Black PM, Schacter DL (2005)
Metacognition and false recognition in patients with frontal lobe lesions: the distinctiveness heuristic. Neuropsychologia 43:860-871. doi 10.1016/j.neuropsychologia.2004.09.011. Read in full from the copy hosted by Boston University's Alzheimer's research center.
- Method: 12 patients with dorsolateral prefrontal lesions (BA9/46), 20 controls. Words studied with or without a picture; at test, new words repeated after a lag of 2 or 48 items, so a repeated new word feels familiar without having been studied. Rejecting it needs the rule "I would recall a picture if I had studied it" (the distinctiveness heuristic, a form of rejection from absent recollection).
- Numbers (Table 3, p. 865, proportion "old", mean (SD)): lag 48 items, controls word .37 (.13), picture .17 (.17); patients word .37 (.31), picture .32 (.31). Studied items, controls .59 (.18) and .62 (.11); patients .51 (.23) and .58 (.24). New items, controls .09 and .09; patients .21 (.17) and .15 (.15).
- Quote (Abstract, p. 860): "Patients with frontal lobe lesions showed similar levels of false recognition regardless of whether they studied pictures and words or words only, suggesting that they were unable to use the distinctiveness heuristic."
- What it gives the model: a rule that rejects familiar items when expected recollection is absent depends on dorsolateral prefrontal cortex. The lures here are repeated new words, not perceptually similar objects.

### Minxha J, Adolphs R, Fusi S, Mamelak AN, Rutishauser U (2020)
Flexible recruitment of memory-based choice representations by the human medial frontal cortex. Science 368:eaba3313. doi 10.1126/science.aba3313, PMC7531893 (author manuscript).
- Method: 1430 single neurons in 13 people (dACC and pre-SMA, called MFC, n=767; hippocampus and amygdala n=663); yes/no memory task interleaved with a categorization task.
- Behaviour (Task and behavior): accuracy "97 ± 6% vs. 71 ± 6% in the categorization and memory task, respectively".
- Choice (Representation of choice): "average population decoding performance of 89%, compared to 68% in the HA"; "The activity of MFC cells predicted choice, but not the ground truth at levels significantly different from chance".
- What it gives the model: frontal cells hold the final yes/no choice, separate from the hippocampal old/new signal. No combination rule is tested.

### Wynn SC, Hendriks MPH, Daselaar SM, Kessels RPC, Schutter DJLG (2018)
The posterior parietal cortex and subjectively perceived confidence during memory retrieval. Learn Mem 25:382-389. doi 10.1101/lm.048033.118, PMC6049393.
- Method: inhibitory 1 Hz rTMS over left angular gyrus vs vertex, 20 healthy adults, ROC estimates of recollection and familiarity.
- Quote (Results): "No main effect of rTMS condition was observed on recollection (F(1,18) = 0.10, P = 0.92, ηp2 = 0.001) and familiarity (F(1,18) = 0.47, P = 0.50, ηp2 = 0.025".
- What it gives the model: briefly suppressing angular gyrus does not change either estimate on average.

### Klippenstein JL, Stark SM, Stark CEL, Bennett IJ (2020)
Neural substrates of mnemonic discrimination: A whole-brain fMRI investigation. Brain Behav 10:e01560. doi 10.1002/brb3.1560, PMC7066353.
- Method: fMRI, 34 young adults, study/test mnemonic similarity task with old/new answers; lure discrimination index (LDI) = p("new" | lure) minus p("new" | target).
- Behaviour (Mnemonic discrimination performance): "LDI (0.30 ± 0.07)"; high-similarity lures "d′ = 0.68 ± 0.57", low-similarity "d′ = 1.57 ± 0.68". The paper prints d′(T,F) and d′(T,L) both as "1.13 ± 0.55"; one of the two is likely a typo, so neither is used here.
- Whole brain (Voxel-wise correlations): "when this analysis was expanded to the whole brain, there was no significant relationship between either behavioral measure of MD (LDI, d′[T, L]) and whole-brain step function activity in any region." The whole-brain step function found occipital clusters only.
- What it gives the model: no prefrontal or parietal region tracked lure discrimination in this study; only hippocampus did.

### Johnson SA, Zequeira S, Turner SM, Maurer AP, Bizon JL, Burke SN (2021)
Rodent mnemonic similarity task performance requires the prefrontal cortex. Hippocampus 31:701-716. doi 10.1002/hipo.23316, PMC9343235 (author manuscript). Rat, not primate.
- Method: muscimol in prelimbic and infralimbic cortex; two-choice discrimination of a learned LEGO target from lures sharing 0, 50, 70 or 90% of features.
- Quote (PFC muscimol impairs mnemonic discrimination performance): "muscimol impaired rats' abilities to distinguish the target from similar lure objects (i.e., sharing 50% or more visible feature overlap; 50% overlap, p <.0001, 70% overlap, p <.0001, 90% overlap, p = .001)"; for the 0% lure "the difference ... was not statistically significant (p = .017)" against a corrected alpha of .013. Muscimol also raised side bias (F(1,6) = 24.449, p = .003).
- What it gives the model: medial prefrontal inactivation hurts similar-lure discrimination in a forced-choice task, partly through a fallback to a side strategy. Percent-correct values are in figures only and are not used.

## Abstract only (not used for values)

- **Yonelinas AP, Otten LJ, Shaw KN, Rugg MD (2005).** J Neurosci 25:3002-3008. doi 10.1523/JNEUROSCI.5295-04.2005. Abstract: "the neural signature of recollection was found to be distinct from familiarity, demonstrating that recollection cannot be attributed to familiarity strength"; lateral and dorsolateral prefrontal and superior parietal regions track familiarity; "The hippocampus was related to recollection, but also exhibited an inverse relationship to familiarity-driven recognition confidence." Full text not reachable through PMC or the publisher without a browser check.
- **Duarte A, Ranganath C, Knight RT (2005).** J Neurosci 25:8333-8337. doi 10.1523/JNEUROSCI.1392-05.2005. Abstract: unilateral prefrontal patients "showed impaired familiarity-based recognition, and this deficit was specific for objects encoded by the lesioned hemisphere"; source recollection impaired after left lesions.
- **Gonzalez A and colleagues (2015).** PNAS 112:11066-11071. doi 10.1073/pnas.1510749112. Electrocorticography: high gamma power in left IPS "increased for Hits 300–700 ms poststimulus onset"; left SPL increased for correct rejections.
- **Layher E and colleagues (2026).** bioRxiv preprint, doi 10.64898/2026.08.19.745781 (Crossref record, no journal). Human medial frontal "criterion-selective (CS) neurons ... tracked the criterion regardless of memory strength", and "a race model incorporating both neuron types outperformed one using MS neurons alone." Not peer reviewed.

Checked and not used: Doss and colleagues 2018 (PMC6309693), a reanalysis of GABA-A drug effects that reports drugs at encoding lower both recollection and familiarity; it says nothing about the combination stage. No monkey recording of a recollection and familiarity combination was found; monkey prefrontal recognition work (Xiang and Brown 2004, Neuron) reports familiarity responses only, and its full text was not read.

## Summary for the model

Which rule the recordings support. Three results point the same way. First, the decision regions receive recollection and familiarity as two signals in two places: a step for recollected items in left angular gyrus (Z 5.41) and a graded familiarity signal in left intraparietal sulcus that falls for recollected items relative to confident familiar ones (t(15) = 1.79, one-tailed P < 0.05). Second, lateral prefrontal lesions cut familiarity estimates by 17 to 30% while recollection estimates stay at control levels (deep encoding, left patients 0.50 against controls 0.50). Third, dorsolateral prefrontal lesions remove a rejection rule based on absent recollection: lag-48 false recognition drops from .37 to .17 in controls when pictures make recollection expected, and only from .37 to .32 in patients. Together these fit a recollection-first rule with a familiarity route that runs through prefrontal cortex, as in DPSD (E31's rule A), and a recollection-based rejection that also needs prefrontal cortex. Cells nearer the response (parietal single units, medial frontal single units) carry one graded variable that follows the choice, with z-ROC slope 0.79 ± 0.24 and AUC 0.61 at high against 0.58 at low confidence. So the final readout is continuous, which DPSD reaches through graded familiarity.

What the recordings do not settle. None measures a weight for recollection or familiarity, so the familiarity weight E31's rule a1 would need has no recorded range: the verdict is "range unknown". None compares a sum against a maximum. The IPS drop is also what a weighted sum produces once responses are sorted into remember and know, so it favours separate signals, not a threshold over a sum. Parietal lesions move high-confidence "old" criteria (c6 2.97 against 1.36) and leave discrimination intact, so parietal cortex sets criteria but is not where the inputs are added.

Unmeasured. No human or monkey lesion, inactivation or recording of prefrontal, parietal or basal ganglia regions during a similar-lure task, so the direction of lure "old" rates by similarity has no decision-stage source; the only similar-lure inactivation is in rats, in a forced-choice task. No monkey recording of the combination. Basal ganglia evidence is limited to a recollection cluster in right caudate head (Z 4.96). No ageing or drug study bears on the combination stage. The next useful source would be a study that records or lesions prefrontal or parietal cortex while people sort targets, similar lures and foils.
