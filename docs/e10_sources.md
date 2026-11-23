# E10 sources

E10 rebuilds the hippocampal model's foundations from measured physiology: it removes DG's record of recently active cells, replaces a fixed number of active cells in DG and CA3 with feedback inhibition, sets mossy input to CA3 at the strength measured in living animals with the feedforward inhibition that follows it, reads "similar" answers from the CA1 comparator, and, by three amendments, adds direct entorhinal input to CA1, unpotentiated perforant and recurrent synapses at their measured strength, and two CA3 pyramidal cell types with their measured connection rates and recorded excitability, forms study patterns under the feedforward inhibition and potentiation present at learning, and adds mossy facilitation over a burst at the field rate of granule cells. This file records what the sources say about each setting, with exact quotes and their locations, and the sources for the signal detection measures and the partial CA1 lesion. Quotes were checked against the saved texts. Titles, authors, journals, volumes and pages were checked on Crossref or Europe PMC. Where a text carries no page numbers, quotes are located by section.

**How the sources were found and read.** Every search started with the treg gateway (`mcp__treg__catalog_search`, `catalog_get`, `call`). The catalog answered (`tinyfish.web.search.publications`, free; `exa.web.contents.get`, $0.001 per call), but every `call` was refused with "not signed in, or this token is invalid or expired", and so was `balance`; treg spend for the first version of E10 was $0. Every one of these texts was later fetched again through treg and its quotes checked (see "Sources for the amendment"). The texts were then read through Europe PMC's open full-text service, PubMed Central's article pages, and open copies located with a web search, as each entry states. Two entries are read from documents other than the journal article: Guzman and colleagues 2016 from a course-hosted copy of the published article, and Case BR from the dissertation that reports the case.

Sources E10 uses that earlier files record, not reread for E10: Stark and colleagues 2013 (human rates; `docs/e8_sources.md`); Watson and colleagues 2025 (280 DG inputs per human CA3 cell; `docs/e8b_protocol.md`); Vyleta, Borges-Merjane and Jonas 2016, Jonas, Major and Sakmann 1993, Baker and colleagues 2011, Henze, Wittner and Buzsáki 2002, and Neunuebel and Knierim 2014 (`docs/e9_sources.md`). The hypotheses quote the research proposal (`reports/2026-10-21-recognition-errors-proposal/RECOGNITION-ERRORS-PROPOSAL.tex`) verbatim, with its citations; the reasons they give rest on the proposal's reading of those sources (Neunuebel and Knierim 2014; Leutgeb and colleagues 2007; Kim and colleagues 2025; Duncan and colleagues 2012; Kirwan and colleagues 2012; Hanert and colleagues 2019; Mitchnick and colleagues 2024), which E10 did not reread except where an entry below says so.

## Mossy input in living animals

### Zucca, Griguoli, Malézieux, Grosjean, Carta and Mulle 2017

*Control of spike transfer at hippocampal mossy fiber synapses in vivo by GABAA and GABAB receptor-mediated inhibition.* Journal of Neuroscience 37:587-598. doi 10.1523/JNEUROSCI.2057-16.2016. PMC6596754. Found: Europe PMC search (treg refused the call). Read: PubMed Central article page, full text without pages.

- Results: "At low stimulation frequency (0.05 Hz), mf–CA3 synaptic responses consisted predominantly of an IPSP, and in most instances EPSPs could not be detected ( Fig. 4 C ). The mf–CA3 EPSPs became apparent upon increasing the frequency of stimulation, which produced a gradual facilitation of mf–CA3 EPSP amplitudes (0.05 Hz, 0.18 ± 0.07 mV; 1 Hz, 0.48 ± 0.13 mV; 3 Hz, 0.89 ± 0.29 mV; 10 Hz, 1.69 ± 0.36 mV; n = 7–10; Fig. 4 C , D )."
- Results: "the IPSP that followed mf–CA3 EPSPs were not significantly affected by changes in frequencies (0.05 Hz, −2.98 ± 0.79 mV; 1 Hz, −3.32 ± 0.64 mV; 3 Hz, −3.87 ± 1.3 mV; 10 Hz, −2.19 ± 0.39 mV; n = 7–10; Fig. 4 D ). The inhibitory response was characterized by its long duration (at 1 Hz, 119.1 ± 14.6 ms; n = 10)."
- Results: "It clearly indicates that GCs elicit synaptic inhibition which lasts on the order of 100 ms whatever the presynaptic stimulation".
- Results (how many granule cells): mf-EPSCs were "evoked by light stimulation rather from one or a few GCs".
- Introduction: "we used an optogenetic approach to selectively target and control the activity of a few GCs while performing single-cell recordings from CA3 neurons in anesthetized mice."

**E10 uses**: the main mossy setting, 0.48 mV of excitation followed by −3.32 mV of inhibition at 1 Hz, the lowest rate at which the excitation is reliably seen, each over a recurrent synapse's 0.56 mV (0.86 and −5.93 units); the 0.05 Hz pair (0.32, −5.32 units) and the 10 Hz pair (3.02, −3.91 units) as bounds; the inhibition following the excitation and lasting about 100 ms, the basis for feedforward inhibition that starts one round after the excitation and stays on while DG is active.

### Zheng and colleagues 2026

*Hippocampal CA3 connectomics reveals a gradient of mossy fiber inputs and selective feedforward inhibition onto pyramidal cells.* Nature Neuroscience 29:2311-2323. doi 10.1038/s41593-026-02388-9. PMC13533834. Published version of the 2025 preprint the proposal cites. Found: Europe PMC search (treg refused the call). Read: Europe PMC full-text XML.

- Abstract: "we reconstructed and classified all soma-containing neurons—including 1,815 pyramidal cells and 229 inhibitory cells—and over 55,000 MF axons."
- Abstract: "We identify a feedforward inhibitory circuit motif from MFs via perisomatic interneurons that selectively target a pyramidal subtype."
- Discussion: "Our findings suggest that thorny cells are controlled by stimulus-driven feedforward inhibition, whereas the sparsely thorny cells are controlled by internally driven inhibition from recurrent input."

**E10 uses**: inhibitory cells are 229 of 2,044 reconstructed CA3 neurons (11%, mouse), the reason one pooled inhibitory population per region is a stand-in for several cell types; mossy feedforward inhibition reaches a subtype of pyramidal cells rather than every cell, which is why its spread is unmeasured for the model's single pyramidal type and is tested two ways (spread evenly, the main setting; only to contacted cells, a check).

## Feedback inhibition

### de Almeida, Idiart and Lisman 2009

*A second function of gamma frequency oscillations: an E%-max winner-take-all mechanism selects which cells fire.* Journal of Neuroscience 29:7497-7503. doi 10.1523/JNEUROSCI.6044-08.2009. PMC2758634. Found: Crossref and Europe PMC search (treg refused the call). Read: PubMed Central article page, full text without pages.

- Abstract: "This selection process occurs through the interaction of excitation with gamma frequency feedback inhibition."
- Abstract: "One possibility is that a constant fraction of cells fire. Our analysis shows, however, that the fraction is not robust because it depends on the distribution of excitation to different cells."
- Figure 1 legend: "An action potential (top trace) in a pyramidal neuron in the CA3 region of the hippocampus produces rapid disynaptic feedback inhibition in a nearby pyramidal neuron".
- Results: "Experimental results ( Miles, 1990 ) show that feedback inhibition is very rapid, as shown in Figure 1 B (we use the value of 3 ms)."
- Figure 1 legend: "there is only a 2–3 ms delay between the action potential in the principal cell and the feedback inhibition of principal cells."

**E10 uses**: feedback inhibition in CA3 arrives 2 to 3 ms after a principal cell fires, inside one cycle of firing, so the inhibition a round's activity recruits acts within that round (a departure from the proposal's one-round delay; protocol, departures); the number of active cells depends on how excitation is distributed, the reason a fixed number of active cells is replaced. The model keeps the proposal's subtractive rule, not this paper's E%-max rule.

### Braganza, Mueller-Komorowska, Kelly and Beck 2020

*Quantitative properties of a feedback circuit predict frequency-dependent pattern separation.* eLife 9:e53148. doi 10.7554/eLife.53148. PMC7032930. Found: Crossref and Europe PMC search (treg refused the call). Read: PubMed Central article page, full text without pages.

- Abstract: "We have quantitatively determined key properties of net feedback inhibition in the mouse dentate gyrus, a region critically involved in pattern separation. Feedback inhibition is recruited steeply with a low dynamic range (0% to 4% of active GCs), and with a non-uniform spatial profile."
- Results: "inhibition is recruited steeply, saturating when approximately 4% of GC are active ( Figure 2H )."

**E10 uses**: DG has feedback inhibition that grows with the share of active granule cells, the basis for fix 2 in DG; it saturates near 4% active, while the model's inhibition grows in proportion to activity without a ceiling, a stand-in reported with DG's activity at study.

### Guzman, Schlögl, Frotscher and Jonas 2016

*Synaptic mechanisms of pattern completion in the hippocampal CA3 network.* Science 353:1117-1123. doi 10.1126/science.aaf1836. Found: web search for an open copy (treg refused the call; no PubMed Central copy). Read: course-hosted copy of the published article (its.caltech.edu), pages 1117-1123 (page numbers from the PDF page order).

- p. 1117: "Unitary excitatory postsynaptic potentials (EPSPs) had a mean latency of 2.3 ± 0.1 ms, a peak amplitude of 0.56 ± 0.01 mV, and a decay time constant of 80.1 ± 6.2 ms (40 connections; Fig. 1, E and F, and table S1)."
- p. 1119: "we estimated that 7.3 ± 1.9 coactive convergent inputs were required to initiate action potentials in a postsynaptic CA3 cell for 50-Hz stimulation. In the presence of ongoing synaptic activity in vivo, we estimated that 3.3 inputs would be required (29)."

**E10 uses**: the unit of input (0.56 mV); CA3's firing threshold, 3.3 units (in vivo estimate, main) and 7.3 units (slices, a condition).

## Activity targets

### Ramirez-Amaya and colleagues 2013

*Sustained transcription of the immediate early gene Arc in the dentate gyrus after spatial exploration.* Journal of Neuroscience 33:1631-1639. doi 10.1523/JNEUROSCI.2916-12.2013. PMC6618719. Found: Crossref and Europe PMC search (treg refused the call). Read: PubMed Central article page.

- Abstract: "After spatial exploration in rats, Arc mRNA is expressed in ∼2% of dentate gyrus (DG) granule cells, and this proportion of Arc -positive neurons remains stable for ∼8 h."

**E10 uses**: DG's activity target, 2%.

### Vazdarjanova and Guzowski 2004

*Differences in hippocampal neuronal population responses to modifications of an environmental context: evidence for distinct, yet complementary, functions of CA3 and CA1 ensembles.* Journal of Neuroscience 24:6489-6496. doi 10.1523/JNEUROSCI.0350-04.2004. PMC6729865. Found: Crossref and Europe PMC search (treg refused the call). Read: PubMed Central article page.

- Abstract (located as "Results" before the re-fetch): "Additionally, as indicated by the percentage of active neurons, the context representation was more sparse in CA3 (∼18%) than in CA1 (∼35%)."

**E10 uses**: an upper bound on CA3's per-event activity (about 18% of cells active over minutes of exploring one environment, rat); with Alme and colleagues 2014 it places the 14% condition.

### Alme, Miao, Jezek, Treves, Moser and Moser 2014

*Place cells in the hippocampus: eleven maps for eleven rooms.* Proceedings of the National Academy of Sciences 111:18428-18435. doi 10.1073/pnas.1421056111. PMC4284589. Found: Europe PMC search (treg refused the call). Read: PubMed Central article page.

- Significance statement (located as "Abstract" before the re-fetch): "We recorded activity from CA3 in 11 environments with nearly identical geometric features."
- Results: "The probability for a cell to be active in a given room (λ) was 0.14".

**E10 uses**: a CA3 cell's probability of being active in one room, 0.14 (rat), the 14% condition; both measurements cover minutes of exploration, so they bound one event from above, and the main target stays 2%, the stored-pattern size E8b to E9 use.

## Partial CA1 lesion

### Mitchnick 2023 (Case BR)

*Hippocampal subfield contributions to discrimination in perception and memory: insights from rats and human case studies.* Doctoral dissertation, York University, Toronto, March 2023. Found: web search (treg refused the call). Read: YorkSpace PDF, Chapter 3. The same case is published as Mitchnick, Marlatte, Belchev, Gao and Rosenbaum 2024, Hippocampus 34:278-283, doi 10.1002/hipo.23604, not read for E10.

- Chapter 3: "In 2019 (age 39), an MRI scan of BR's brain revealed bilateral ischemic lesions almost exclusively restricted to the CA1 region, with ~57% volume loss (see Figure 1d)."
- Chapter 3, Discussion: "when all error types were taken into consideration, BL responded to lures and novel items as 'old' more often than controls (similar to his previous performance on this task, in Baker et al., 2016), whereas BR responded to lures and targets as 'new' more often than controls."

**E10 uses**: the partial CA1 lesion, 57% of CA1 cells removed (volume loss taken as cell loss, a stand-in); H5's direction (more new answers to repeats and lures); prediction 8's direction for DG damage (patient BL called lures and foils old more often).

## Signal detection measures

### Loiotile and Courtney 2015

*A signal detection theory analysis of behavioral pattern separation paradigms.* Learning & Memory 22:364-369. doi 10.1101/lm.038141.115. PMC4509922. Found: web search and Europe PMC (treg refused the call). Read: Europe PMC full-text XML, without pages.

- Text: "For novel-old discrimination, we used SDT's d ′, defined as the difference between the normalized proportion of old stimuli judged as “old” and the normalized proportion of novel stimuli judged as “old”—i.e., d ′ = z (“old”|old) − z (“old”|novel)."
- Text: "To address this concern, one might be tempted to try a SDT analysis on an old/similar/new recognition task. However, this would require the researcher to decide a priori whether to treat “similar” as indicative of recall-to-reject (and hence group the responses with “new”) or to treat “similar” as a low-confidence “old” judgment."
- Text: "If one wishes to remain neutral to this debate or agnostic to the assumption of normally distributed recognition strength for Novel, Lure, and Old items, one can simply take the area under the ROC (AUC), in lieu of d a , for both novel-old and lure-old discrimination."
- Text: "Using AUC calculated via the trapezoidal rule, our d a results were confirmed".
- Text: "For BPS studies, the question of interest is not typically “recognition strength” for lures. Rather, one wishes to assess the precision of memory representation for old stimuli by comparing that representation to that of lure stimuli."

**E10 uses**: d′ from "old" answers; the a priori grouping of "similar" with "new" (main) and with "old" (secondary); AUC by the trapezoidal rule from the continuous signals; lure-against-repeat discrimination reported beside the repeat-against-foil and lure-against-foil pairs the protocol scores.

### Parks, Yonelinas and Wahlheim 2026

*Towards a unified theory of false memory for similar episodes.* Psychonomic Bulletin & Review 33:88. doi 10.3758/s13423-025-02855-7. PMC12920419. Found: Europe PMC search (treg refused the call). Read: Europe PMC full-text XML.

- Text: "the familiarity of the lure exceeds the response criterion (i.e., F lure > c, which according to signal detection theory is the area under the lure item distribution that exceeds the response criterion (c) given the distance between the new and lure distributions is d’: Φ( d’ /2-c))." and "So, P(‘old’|new) = Φ(- d’ /2-c)."

**E10 uses**: the criterion. With z(H) = d′/2 − c and z(F) = −d′/2 − c, as these two equations give, d′ = z(H) − z(F) and c = −(z(H) + z(F))/2; c is positive for a conservative criterion.

### Kurz and colleagues 2025

*Does sleep help children to generalise features like adults?* Journal of Sleep Research 34:e14432. doi 10.1111/jsr.14432. PMC12215273. Found: Europe PMC search (treg refused the call). Read: Europe PMC full-text XML, Methods.

- Methods: "Values of 0 and 1 for hit and false alarm rates were replaced by adding 0.5 to the number of hits or false alarms divided by the number of signal and noise trials plus 1, respectively (Hautus, 1995)."

**E10 uses**: the log-linear correction, (count + 0.5) / (items + 1), which E10 applies to every rate, so that no rate is 0 or 1 and every d′ and c uses the same rule. Hautus 1995 (Behavior Research Methods, Instruments, & Computers 27:46-51, doi 10.3758/BF03203619) is the original; its text was behind a paywall and was not read.

## Sources for the amendment (2026-10-25)

The protocol's "Amendment before any scored run" rests on the sources below. Every search and fetch went through the treg gateway's command-line tool, which was signed in: searches with `tinyfish.web.search.publications` (free) or `treg.web.search`, page text with `exa.web.contents.get` ($0.001 per page), `tinyfish.web.fetch` (free) or `treg.web.extract`. Treg spend for the amendment, including the re-fetch below, was $0.068 (balance $16.90 before, $16.83 after). Each entry names the endpoint that found the source and the one that read it. One route was outside treg: the images of Braganza and colleagues' Figures 1 and 2, located through treg (`tinyfish.web.fetch` of the eLife figures page) and downloaded from eLife's image server, because treg's endpoints return text.

**Re-fetch of the earlier sources through treg.** Every source above that was read through Europe PMC, PubMed Central or open copies was fetched again through treg, and every quote above was found in the treg text, 18 verbatim and 16 differing only in whitespace or in how a symbol was rendered (Zucca 2017, Zheng 2026, Ramirez-Amaya 2013 and Kurz 2025 through `tinyfish.web.fetch`, after `exa.web.contents.get` returned a truncated or scrambled page; de Almeida 2009, Braganza 2020, Guzman 2016, Vazdarjanova 2004, Alme 2014, Mitchnick 2023, Loiotile 2015 and Parks 2026 through `exa.web.contents.get`; Guzman 2016 and Mitchnick 2023 found with `treg.web.search`). Two locations above were wrong and are corrected here: Vazdarjanova and Guzowski's "∼18% … ∼35%" sentence is in the Abstract, not the Results, and Alme and colleagues' "We recorded activity from CA3 in 11 environments" is in the Significance statement, not the Abstract.

### Change 1: DG feedback inhibition saturates

**Braganza, Mueller-Komorowska, Kelly and Beck 2020** (entry above). Read again: `exa.web.contents.get`, PubMed Central page, full text; Figures 1 and 2 read from the figure images (full resolution), the points of Figure 2H located from the axis ticks.

- Results: "Plotting the IPSC magnitude vs. the cell fraction showed that the magnitude of feedback inhibition rises steeply, reaching ~90% with less than 3% of GCs active and complete saturation at 3.7 ± 1.7% of cells (Figure 1K)."
- Results: "Combining the input-output relations of IPSCs (Figure 2D) and the estimated active cell fraction (Figure 2G) again revealed that inhibition is recruited steeply, saturating when approximately 4% of GC are active (Figure 2H)."
- Results: "local inhibition was significantly more steeply recruited than remote inhibition (1.99 ± 0.22% vs. 3.17 ± 0.57% active cells for half-maximal inhibition)."
- Author response: "activating cell fractions >4% does not lead to the recruitment of substantial further inhibition."
- Figure 2H, read off the figure (normalised IPSC against % of granule cells active, best estimate): (0.2%, 4.5%), (2.5%, 59%), (3.9%, 83%), (6.5%, 86%), (8.7%, 85.5%), (10.8%, 84%), (11.6%, 83%); reading error about 0.1% on the activity axis and 1% on the IPSC axis. Figure 1K (antidromic): (0.3%, 3%), (0.4%, 13%), (0.9%, 41%), (1.9%, 67%), (2.2%, 92%), (2.3%, 93%), (3.7%, 100%).
- Preparation: mouse slices, optogenetic (Figure 2) and antidromic electrical (Figure 1) activation of granule cells. No fitted function is given; the authors fit none.

**E10 uses**: DG's inhibition g · min(A, 4% of cells); divided by its plateau it lies within 0.08 of every Figure 2H point, and its half-maximum (2.0%) matches the local half-maximum (1.99%).

**No measured CA3 curve.** A treg search for a CA3 counterpart (28 queries, `tinyfish.web.search.publications`) found single-connection and network studies, none of which varies the share of active CA3 cells and measures the inhibition: Miles 1990 (J Physiol 428:61-77, abstract only), Bazelot and colleagues 2010 (J Physiol 588:2077-2090, abstract only) and 2016 (J Physiol, doi 10.1113/JP271644, abstract only), Hájos and colleagues 2013 (J Neurosci 33:11677, full text). Two entries are cited for what the CA3 rule rests on:

- **Watkins de Jong and colleagues 2023**, *Optogenetics reveals paradoxical network stabilizations in hippocampal CA1 and CA3*, Current Biology. Found: `tinyfish.web.search.publications`. Read: `exa.web.contents.get`, cell.com full text. Summary: "both CA1 and CA3 hippocampal regions display strongly recurrent excitation, which is stabilized through inhibition." Rats, anaesthetised and quiet waking, unit recordings. Inhibition rises with CA3 activity; no curve against active share.
- **Rolotti, Ahmed and colleagues 2022**, *Local feedback inhibition tightly controls rapid formation of hippocampal place fields*, Neuron. Found: `tinyfish.web.search.publications`. Read: `exa.web.contents.get`, cell.com full text. Results: "Stimulating CA1 subpopulations of increasing size caused a linear scaling of local IN activity". Awake mice, CA1, interneuron calcium as the readout.
- **Kim and Kim 2025**, *Selective inhibition in CA3: a mechanism for stable pattern completion through heterosynaptic plasticity*, PLOS Computational Biology 21:e1013267, doi 10.1371/journal.pcbi.1013267. Read: `exa.web.contents.get`, full text. Abstract: "We propose a mechanism for engram formation in CA3 using a spiking neural network model". It is a model, not a measurement; H2's quoted reason cites it as the proposal does.

**E10 uses**: CA3's inhibition stays g · A.

### Change 2: direct entorhinal input to CA1 (fix 5)

- **Megías, Emri, Freund and Gulyás 2001**, Neuroscience 102:527-540, doi 10.1016/S0306-4522(00)00496-6, through **Bezaire and Soltesz 2013**, *Quantitative assessment of CA1 local circuits*, Hippocampus 23:751-785, doi 10.1002/hipo.22141, PMC3775914, which reproduces Megías's counts with permission (Table 19). Megías not read directly (treg returned metadata only). Bezaire found: NCBI ID converter via `tinyfish.web.fetch`; read: `tinyfish.web.fetch`, PubMed Central page, full text. Section 3.2.1: "The CA1 pyramidal cell has a total of 28,860 excitatory synapses on its dendrites in the stratum radiatum and oriens (Megias et al., 2001)". "Other excitatory afferents": "Together, they contribute about 1,742 synapses, which is the number of distal apical synapses found on a pyramidal cell (Megias et al., 2001) after subtracting a small contribution of the Schaffer Collaterals", and "We do not know the relative proportion of inputs from the entorhinal cortex versus the nucleus reuniens". Rat.
- **Nicholson and colleagues 2006**, *Distance-dependent differences in synapse number and AMPA receptor expression in hippocampal CA1 pyramidal neurons*, Neuron 50:431. Found: `tinyfish.web.search.publications`. Read: `exa.web.contents.get`, full text. Results (compartmental model on measured receptor counts): "EPSPs originating in SLM (average = 0.068 mV) never exceeded 0.2 mV"; average proximal and distal stratum radiatum EPSPs 0.28 and 0.21 mV. Rat.
- **Takahashi and Magee 2009**, *Pathway interactions and synaptic plasticity in the dendritic tuft regions of CA1 pyramidal neurons*, Neuron 62:102, doi 10.1016/j.neuron.2009.03.007. Found: `tinyfish.web.search.publications`. Read: `exa.web.contents.get`, full text. Results: "(2.2 ± 0.24 in SC versus 4.4 ± 0.2 in SC+Depol; 0.1 ± 0.01 in PP versus 3.1 ± 0.5 in PP+Depol; n = 7)"; "If the SC input was delayed by over 150 ms, only single or pairs of bAPs were observed with no sign of plateau potential generation"; Discussion: "We propose that the dendritic plateau potential and the burst firing output produced by it could function as the unique match signal hypothesized to occur during context dependent sequence retrieval." Rat slices, inhibition blocked.
- **Ang, Carlson and Coulter 2005**, *Hippocampal CA1 circuitry dynamically gates direct cortical inputs preferentially at theta frequencies*, J Neurosci 25:9567. Found: `tinyfish.web.search.publications`. Read: `exa.web.contents.get`, full text. Abstract: "temporoammonic EPSPs are normally compartmentalized to the apical dendritic tuft by feedforward inhibition." Rat slices, inhibition intact.
- **Hasselmo and Schnell 1994**, *Laminar selectivity of the cholinergic suppression of synaptic transmission in rat hippocampal region CA1*, J Neurosci 14:3898, PMC6576918. Found: NCBI ID converter. Read: `exa.web.contents.get`, journal PDF (scanned, OCR). Introduction: "This could allow the region to perform a comparison of the output of region CA3 with the current afferent input from the entorhinal cortex". Results: "perforant path stimulation did not evoke population spikes at any of the stimulation values used" (bicuculline). Abstract (drug): "At 100 microM, EPSP initial slopes were suppressed by 89.1 +/- 3.0% in s. rad, but only by 40.1 +/- 4.1% in s. l-m." Rat slices.
- **Bittner and colleagues 2015**, *Conjunctive input processing drives feature selectivity in hippocampal CA1 neurons*, Nature Neuroscience 18:1133, doi 10.1038/nn.4062, PMC4888374. Found: NCBI ID converter. Read: `exa.web.contents.get`, full text. Results: "plateau potentials positively modulated the frequency of infield AP firing (~30% increase in peak firing rate)"; "naturally occurring plateaus require coincident input from CA3 and EC3"; inactivation of EC3 axons: "prob. 3.8 ± 0.8 vs 1.7 ± 0.5 plateau/100AP". Awake mice, whole-cell.
- **Remondes and Schuman 2003**, *Molecular mechanisms contributing to long-lasting synaptic plasticity at the temporoammonic–CA1 synapse*, Learning & Memory 10:247. Found: `tinyfish.web.search.publications`. Read: `exa.web.contents.get`, full text. Results: "TA: 133.0% ± 4.0%, n = 8" (theta-burst stimulation, 60 min). Rat slices.
- **Dudman, Tsay and Siegelbaum 2007**, *A role for synaptic inputs at distal dendrites: instructive signals for hippocampal long-term plasticity*, Neuron 56:866, PMC2179894. Read: `exa.web.contents.get`, full text. Results: "no change in the average magnitude of perforant path EPSPs (0.99 ± 0.14 fold potentiation". Mouse slices.
- **Lisman and Grace 2005**, *The hippocampal-VTA loop*, Neuron 46:703. Found: `tinyfish.web.search.publications`. Read: `exa.web.contents.get`, full text. "novelty is computed in CA1 through a process that compares the predictions that arrive from CA3 with the 'reality' that arrives directly from cortex." Review.
- **Duncan, Ketz, Inati and Davachi 2012**, *Evidence for area CA1 as a match/mismatch detector*, Hippocampus 22:389, PMC3529001. Read: `treg.web.extract`, full text. Abstract: area CA1 was "sensitive to both behaviorally relevant and irrelevant changes, a key feature of an automatic comparator." Humans, fMRI.
- Lesion and inactivation data, reported only: **Brun and colleagues 2002**, Science 296:2243 (read: `exa.web.contents.get`, full text): "Most of the 42 pyramidal neurons" recorded after CA3 removal had place fields; peak rate "7.0 Hz versus 10.3 Hz". **Brun and colleagues 2008**, Neuron 57:290 (read: `exa.web.contents.get`, full text): after EC layer III lesions, information density "lesions, 0.47 ± 0.08; controls, 0.71 ± 0.08", mean and peak rates unchanged. **Suh and colleagues 2011**, Science 334:1415 (read: `exa.web.contents.get`, full text): EC3 output blocked; mutants normal "in the basic properties of place fields", impaired in trace fear conditioning. **Remondes and Schuman 2004**, Nature 431:699 (abstract only): "the TA-lesioned animals no longer showed target quadrant preference" at four weeks.

Not found: a unitary temporoammonic EPSP at the soma; full texts of Megías 2001, Jarsky and colleagues 2005, Magee and Cook 2000 and Remondes and Schuman 2002 (abstracts or metadata only; not cited for numbers).

**E10 uses**: fix 5's rule (CA3 drive × 1.30 for cells with coincident EC3 input at the plateau rule; no firing from EC3 alone; a fixed EC3 projection), and the replacement reason for item 11.

### Change 3: two CA3 pyramidal cell types (fix 6)

- **Zheng and colleagues 2026** (entry above). Read again: `tinyfish.web.fetch`, PubMed Central page, full text without figure legends. Results: "One mode comprises a population of CA3 cells (24%) that receive no or minimal MF inputs (sparsely thorny cells). The other mode consists of CA3 cells receiving 15 or more MF inputs per cell, with most having around 50 (thorny cells)", among "636 cells" ("long apical pyramidal cells"); Methods: "A threshold of ten MF inputs—corresponding to the trough between the two peaks—was used to classify pyramidal cells as either thorny or sparsely thorny"; Results: "sparsely thorny cells are preferentially located deeper in the pyramidal cell layer"; Results: "We find that MF innervation is selective for interneurons targeting thorny pyramidal cells"; "The pyramidal cells participating in three-cell feedforward motifs number around 100 for the top interneurons"; Discussion: "inhibitory cells presynaptic to sparsely thorny cells are not driven by MF axons"; Discussion: "Analysis of recurrent connectivity requires circuit analysis and dataset-wide segmentation of synaptic weights". Mouse, electron microscopy, one animal.
- **Hunt, Linaro, Si, Romani and Spruston 2018**, *A novel pyramidal cell type promotes sharp-wave synchronization in the hippocampus*, Nature Neuroscience 21:985-995, doi 10.1038/s41593-018-0172-7. Found: Europe PMC search via `tinyfish.web.fetch`. Read: abstract only (`tinyfish.web.fetch`, nature.com; no open full text): "'athorny' pyramid cells that lack mossy-fiber input".
- **Sammons and colleagues 2024**, *Sub-type specific connectivity between CA3 pyramidal neurons may underlie their sequential activation during sharp waves*, eLife 13:RP98653, doi 10.7554/eLife.98653, PMC12356639. Read: `tinyfish.web.fetch` (eLife) and `exa.web.contents.get` (PMC), full text. Results: "Of these 348 pyramids, 229 were thorny and 119 were athorny"; "a high rate of connectivity (15%) between athorny cells", "connections from athorny onto thorny cells were the least common, occurring at a rate of 4%", thorny to thorny 8%. Mouse slices; the authors say the sample is not random.
- **Watson, Vargas-Barroso and Jonas 2025**, *Cell-specific wiring routes information flow through hippocampal CA3*, Cell Reports 44:116080, doi 10.1016/j.celrep.2025.116080. Journal version read as abstract only (`exa.web.contents.get`); numbers from the bioRxiv preprint 10.1101/2024.06.24.600436 (`tinyfish.web.fetch`, full text): "Only one CA3-CA3 connection was observed from deep to superficial CA3 PNs (1/561 connections)". Mouse slices.
- **Watson and colleagues 2026**, *Hippocampal CA3 forms a two-layer network of molecularly distinct cell types in mice and humans*, bioRxiv doi 10.64898/2026.07.04.736487, a preprint. Found: Europe PMC search via `tinyfish.web.fetch`. Read: `tinyfish.web.fetch`, full text. Results: "In total, 21% of PNs in ventral CA3, and 12% in dorsal CA3 were tdTomato+" (St18-Cre). Mouse.

Not found: any measurement of perforant-path input by cell type; Hunt and colleagues' full text; lesion or inactivation data by cell type. Adult rat studies report that completely athorny cells were not seen (Raus Balind and colleagues 2019, Nature Communications, doi 10.1038/s41467-019-09767-w; Kis and colleagues 2024, PNAS, doi 10.1073/pnas.2321501121; both read in full through `exa.web.contents.get`); the 24% are cells with "no or minimal" mossy input, which the model treats as none.

**E10 uses**: fix 6's share (24%, range 12% and 34%), mossy excitation and feedforward inhibition to thorny cells only, and the statement that type-specific recurrent connections would act only on synapses that never potentiate in this model.

## Sources for the second amendment (2026-10-25)

The protocol's "Second amendment before any scored run" rests on the sources below. Every search and fetch went through treg: searches with `tinyfish.web.search.publications` (free), `exa.web.search.publications` ($0.007 per call) or `treg.web.search`; identifier lookups (NCBI ID converter, Crossref) and page text with `tinyfish.web.fetch` (free) or `exa.web.contents.get` ($0.001 per page). Each entry names the endpoint that found the source and the one that read it. Every new reference was checked against its Crossref record, fetched through `tinyfish.web.fetch`. Treg spend for the second amendment was $0.046 (balance $16.83 before, $16.79 after).

### Change 4: unpotentiated synapses carry their measured strength (fix 6)

**Guzman, Schlögl, Frotscher and Jonas 2016** (entry above). Read again: `exa.web.contents.get`, the course-hosted copy (its.caltech.edu), located with `treg.web.search`.

- p. 1117: "a peak amplitude of 0.56 ± 0.01 mV" (40 connections; quoted in full above).
- Results: "Our results suggested that connectivity in the CA3 cell network was sparse, with a mean connection probability of 0.92%."
- Results: "Multiple probability binomial analysis revealed that the mean number of functional release sites was 3.2 ± 0.8 and that the corresponding release probability with a physiological extracellular Ca2+ concentration was 0.37 ± 0.04 (15 connections total" (line breaks in the copy removed).
- Results (network model): "The total number of neurons was 330,000, representing the CA3 network of one hemisphere (32)."

**E10 uses**: the unit is an unpotentiated recurrent synapse (connections recorded in naive slices); 330,000 cells at 0.92% and 2% activity give about 61 connected active partners per cell, near the dense model's 67; release failures are not modelled.

**Baker, Perez-Rosello, Migliore, Barrionuevo and Ascoli 2011** (`docs/e9_sources.md`). Read again: `exa.web.contents.get`, PubMed Central author manuscript (PMC4164295, located with the NCBI ID converter through `tinyfish.web.fetch`).

- Abstract: "Recent slice experiments from adult rats characterized AMPA and NMDA receptor unitary synaptic responses in CA3b pyramidal cells."
- Introduction: "Antidromic stimulations were used to evoke minimal excitatory postsynaptic potentials (EPSP) in CA3b pyramidal cells, which were taken to be the result of unitary synaptic activations."
- Table 4, AMPA receptor responses: associational/commissural 0.56 ± 0.05 mV; perforant path 0.34 ± 0.03 mV.

**E10 uses**: a connected perforant synapse is worth 0.61 units before potentiation (a model fitted to unitary responses in naive slices).

**Mishra, Kim, Guzman and Jonas 2016**, *Symmetric spike timing-dependent plasticity at CA3–CA3 synapses optimizes storage and recall in autoassociative networks*, Nature Communications 7:11552, doi 10.1038/ncomms11552. Found: `tinyfish.web.search.publications` (Mishra's thesis) and `exa.web.search.publications`. Read: `exa.web.contents.get`, nature.com full text without pages.

- Results: "On average, the compound EPSP amplitude increased to 178.0±22.1% of control 20−30 min after LTP induction (9 cells, P=0.004".
- Results: "Multiple rounds of HFS stimulation (four 100-Hz trains of 1-s duration, repeated every 10 s) induced a synaptic potentiation of 196.8±18.4% of control under identical conditions (14 cells".
- Results: "such a pairing protocol led to an increase of EPSP amplitude, to 159.3±11.5% of the control value (17 cells".
- Results: high-frequency stimulation is "a paradigm expected to maximally potentiate synapses".
- Results: "acute hippocampal slices from mature (21- to 29-day-old) rats".
- Methods: "Stimulus intensity was chosen to give evoked EPSP amplitude of 1–5 mV (2.50±0.11 mV; 163 cells), corresponding to ∼2–10 unitary synaptic inputs".
- Drug data, Figure 1 legend: D-AP5, intracellular EGTA and nimodipine; "LTP with both pairing paradigms was largely abolished by all manipulations."

**E10 uses**: a potentiated CA3-CA3 synapse is 1.78 times an unpotentiated one (main).

**Debanne, Gähwiler and Thompson 1998**, *Long-term synaptic plasticity between pairs of individual CA3 pyramidal cells in rat hippocampal slice cultures*, Journal of Physiology 507:237-247, doi 10.1111/j.1469-7793.1998.237bu.x, PMC2230782. Found: NCBI ID converter through `tinyfish.web.fetch` (a `tinyfish.web.search.publications` query did not return it). Read: `exa.web.contents.get`, PubMed Central full text without pages.

- Results: "On average, unitary CA3-CA3 EPSPs were potentiated to 319 ± 75 % of the control EPSP amplitude (n= 16 pairs)" (single presynaptic spikes paired with postsynaptic bursts).
- Results: "On average, unitary EPSPs were potentiated by this procedure to 155 ± 26 % of the control amplitude (n= 6 pairs). The potentiation was long lasting (> 10 min, Fig. 2 C), but not saturating."
- Drug data, Results: in AP5, "mean amplitude after pairing: 101 ± 6 % of the control amplitude, n= 3".

**E10 uses**: the range of the recurrent ratio, 1.55 and 3.19 (`ltp_low`, `ltp_high`).

**McMahon and Barrionuevo 2002**, *Short- and long-term plasticity of the perforant path synapse in hippocampal area CA3*, Journal of Neurophysiology 88:528-533, doi 10.1152/jn.2002.88.1.528. Found: `tinyfish.web.search.publications`. Read: `exa.web.contents.get`, journals.physiology.org full text without pages.

- Results: "This same stimulation, however, when combined simultaneously with an identical standard HFS delivered to MF, resulted in PP LTP (+56.7 ± 9.7%,P < 0.05; n = 6)."
- Results: "In APV-free ACSF, the PP fEPSP increased significantly above baseline (+54.4 ± 13.6%, P < 0.05;n = 6)."
- Results: RC and PP trains together: "+32.1 ± 7.9%,P < 0.05; n = 8; data not shown".
- Methods: "potentiation was defined as the mean amplitude of the first 10 responses evoked 5 min after the HFS"; slices "from 24- to 35-day-old male Sprague-Dawley rats".
- Discussion: "GABAA receptors were blocked in all experiments".
- Drug data, Results: in APV, "+10.9 ± 8.1%, P > 0.05; n = 6".

**E10 uses**: a potentiated perforant synapse onto CA3 is 1.567 times an unpotentiated one (main), 1.321 the lower end of the range.

**Dieguez and Barea-Rodríguez 2004**, *Aging impairs the late phase of long-term potentiation at the medial perforant path-CA3 synapse in awake rats*, Synapse 52:53-61, doi 10.1002/syn.20004, PMC1913478. Found: `tinyfish.web.search.publications`. Read: `tinyfish.web.fetch`, PubMed Central author manuscript without pages (`exa.web.contents.get` returned the abstract only).

- Results: "with a mean increase in responses of 138 ± 3% in young rats and 130 ± 4% in aged rats".
- Results: "LTP lasted for 7 days in young rats but for only 3 days in aged rats".
- Drug data, Results: CPP "was effective in blocking MPP-CA3 LTP induction in awake rats, with a mean increase in responses of 105 ± 3%".
- Lesion data, Results: "In spite of an extensive electrolytic lesion to the ipsilateral DG, MPP-CA3 EPSPs persisted for 2 h after the DG lesion." ("replicated in two rats").

**E10 uses**: reported only. The awake value (1.38) lies inside the perforant range; the ageing and lesion data bear on later work.

**Watson and colleagues 2025**, *Human hippocampal CA3 uses specific functional connectivity rules for efficient associative memory*, Cell 188:501-514, doi 10.1016/j.cell.2024.11.022. Found: `exa.web.search.publications`; the preprint located with `treg.web.search`. Journal version read as abstract only (`exa.web.contents.get`); numbers from the bioRxiv preprint, doi 10.1101/2024.05.02.592169, version 1 (`exa.web.contents.get`, full text). The journal version may report other values; the proposal's 0.78% is not in the preprint read.

- Results: "similar strength in both species (mouse: 0.87 ± 0.14 mV, n = 21; human: 0.80 ± 0.16 mV, n = 9".
- Results: "probability of success - mouse: 0.62 ± 0.04, n = 21; human: 0.90 ± 0.03, n = 9".
- Results: "a measured connection probability of 0.94%"; "the corrected connection probability was 1.47%"; "we predict an average connection probability of 5.99% for mouse, 2.65% for rat, and 0.52% for human".
- No measurement of potentiation at human CA3 synapses appears in the text read.

**E10 uses**: unpotentiated strengths in mouse and human; the rat connectivity estimate that puts the dense model at the low end of the partner count.

### Change 5: two CA3 cell types that store and fire (fix 7)

**Sammons and colleagues 2024** (entry above). Read again: `exa.web.contents.get`, PubMed Central full text.

- Results: "We found a high rate of connectivity (15%) between athorny cells (Figure 2Ai), and from thorny onto athorny cells (11%;Figure 2Aii). Thorny cells connected to each other at a rate of 8% (Figure 2Aiii). Meanwhile, connections from athorny onto thorny cells were the least common, occurring at a rate of 4% (Figure 2Aiv). The overall rate of connectivity (65/734 = 8.9%)".
- Results: "Athorny-athorny synapses had the lowest failure rate, although no statistical difference was observed between groups".
- Results: "We further found differences in maximum firing rate, rheobase and input resistance between thorny and athorny cells, but not in resting membrane potential".

**Watson, Vargas-Barroso and Jonas 2025** (entry above). Read again: `tinyfish.web.fetch`, bioRxiv preprint 10.1101/2024.06.24.600436, full text (`exa.web.contents.get` returned nothing).

- Results: "while superficial CA3 cells provided input to both PN subclasses (to sup: 58/1592 and to deep: 17/561 identified connections), deep cells showed prominent connectivity only to other deep PNs (9/400 connections). Only one CA3-CA3 connection was observed from deep to superficial CA3 PNs (1/561 connections)."
- Results: "We observed no difference in EPSP potency between connection subtypes".
- Results: "input resistance was significantly higher in deep than in superficial neurons ... (Fig. 3F, 240 ± 3 MΩ vs. 261 ± 4 MΩ, p < 0.0001). This membrane property also likely underlies the lower rheobase current observed for deep PNs (Fig. 3F)".

**Linaro, Levy and Hunt 2022**, *Cell type-specific mechanisms of information transfer in data-driven biophysical models of hippocampal CA3 principal neurons*, PLOS Computational Biology 18:e1010071, doi 10.1371/journal.pcbi.1010071. Found: `tinyfish.web.search.publications`. Read: `exa.web.contents.get`, journals.plos.org full text. S1 Table (the recorded values) could not be fetched (`exa.web.contents.get` returned nothing, `tinyfish.web.fetch` "target_unreachable").

- Results: "the models correctly capture the difference in terms of rheobase that can be observed experimentally (grand-average rheobase values for all the individuals obtained with the optimization: 200 ± 4.2 pA vs. 69 ± 1.1 pA for thorny and a-thorny cells, respectively".
- Results: "intrinsically bursting cells lack these postsynaptic structures and receive little to no input from dentate granule cells".
- Results: "a-thorny pyramidal cells can reach the supralinear regime with proportionally fewer synaptic inputs".

**Hunt, Linaro, Si, Romani and Spruston 2018** (entry above). Read again: `exa.web.contents.get`, nature.com: abstract and supplementary figure legends; the main text was not returned.

- Supplementary Figure 7: "For a total of 11 bursting neurons recorded, none exhibited synaptic responses, while 4 of 9 regular spiking cells displayed typical mossy-fiber synaptic responses" (optical activation of mossy fibres from immature granule cells, Pomc-cre mice).
- Supplementary Figure 11 (juxtacellular recordings in vivo): "Note only athorny CA3 neurons exhibit a prominent burst-firing pattern prior to the onset of the sharp-wave."
- Supplementary Figure 12: "cluster-1 (RS, black, n = 117 cells) and cluster-2 (B, red, n = 23 cells)".
- Drug data, Supplementary Figure 1: a regular-spiking cell shifts "to burst-firing in the presence of the cholinergic agonist carbachol", and a bursting cell shifts to regular spiking.

**E10 uses**: athorny cells receive no mossy input; both types receive the same unpotentiated perforant input (no measurement by type); connections from athorny onto thorny cells exist at 0.5 of the other pairs; equal strength for every type pair; athorny threshold θ × 69/200. Bursting, sharp waves and acetylcholine are reported and not modelled.

Not found: perforant input by cell type; potentiation by cell type; any lesion or inactivation data by cell type; the recorded rheobase values behind Linaro, Levy and Hunt's models; the main text of Hunt and colleagues 2018; potentiation at human CA3 synapses.

## Sources for the third amendment (2026-10-26)

The protocol's "Third amendment before any scored run" rests on the sources below. Every search and fetch went through treg: searches with `tinyfish.web.search.publications` (free) or `exa.web.search.publications` ($0.007 per call); page text with `tinyfish.web.fetch` (free; PubMed Central pages and Europe PMC full-text XML), `exa.web.contents.get` ($0.001 per page) or `firecrawl.web.scrape` ($0.005 per page). Each entry names the endpoint that found the source and the one that read it. Treg spend for the third amendment was about $0.05 (balance $16.79 before, $16.74 after).

### Change 6: every recurrent connection rate by cell type

**Sammons and colleagues 2024** and **Watson, Vargas-Barroso and Jonas 2025** (entries above, read again from the files of the second amendment). Rates used: A→A 15%, T→A 11%, T→T 8%, A→T 4% (Sammons and colleagues 2024, Results); deep→deep 9 of 400, superficial→deep 17 of 561, superficial→superficial 58 of 1,592, deep→superficial 1 of 561 (Watson, Vargas-Barroso and Jonas 2025, preprint, Results). Both report equal connection strength across types (quotes above).

**E10 uses**: weight scales 1.875, 1.375, 1 and 0.5 for A→A, T→A, T→T and A→T (main); 0.618, 0.832, 1 and 0.049 (range, `rates_watson`).

### Change 7: the athorny threshold from recordings

**Linaro, Levy and Hunt 2022**, S1 Table (entry above). Found: the Europe PMC full-text XML, read through `tinyfish.web.fetch`, names S1 Table as supplementary file s004 (the file the second amendment tried, s001, is S1 Fig). Read: `firecrawl.web.scrape` on the PLOS supplementary file (`exa.web.contents.get` and `tinyfish.web.fetch` returned nothing usable).

- S1 Table caption: "Supplementary Table 1. Electrophysiological properties of thorny and a-thorny cells measured in vitro."
- Rheobase (pA), median [25th, 75th] (range): thorny 250 [150, 400] (50 to 700); a-thorny 100 [50, 150] (20 to 500).
- First spike threshold (mV): thorny −44 [−48, −39]; a-thorny −50 [−53, −47].
- Input resistance (MΩ): thorny 78 [50, 109]; a-thorny 129 [109, 150].
- The table gives no number of cells. Methods (main text): mice from postnatal day 23 to 40, "Recording temperature was set to 32.0 ± 0.1°C", 500 ms current steps from −60 mV.

**E10 uses**: athorny threshold θ × 100/250 = θ × 0.40 (main).

**Watson, Vargas-Barroso and Jonas 2025**, published version, *Cell-specific wiring routes information flow through hippocampal CA3*, Cell Reports, doi 10.1016/j.celrep.2025.116080. Found: `exa.web.search.publications`. Read: `exa.web.contents.get`, cell.com full text without pages.

- Figure 4H legend: "R input: sup PNs (red), 239.9 ± 3.2 MΩ, n = 354; deep (blue), 260.7 ± 4.5 MΩ, n = 171"; "spike threshold is subtly higher (line at mean, sup: −42.6 ± 0.2 mV, n = 354; deep: −41.0 ± 0.3 mV, n = 164"; "The lower rheobase (current required for firing) in deep PNs is also a likely consequence of membrane properties (line at mean, sup: 127.7 ± 4.1 pA, n = 354; deep: 77.2 ± 2.6 pA, n = 171; Mann-Whitney test, p < 0.0001)".
- Methods: "In our work, analysis was performed at room temperature."

**E10 uses**: θ × 77.2/127.7 = θ × 0.60, a range condition (`athorny_theta0.60`). Cells here are sorted by depth in the layer, not by thorny excrescences.

**Raus Balind and colleagues 2019**, *Diverse synaptic and dendritic mechanisms of complex spike burst generation in hippocampal CA3 pyramidal cells*, Nature Communications, doi 10.1038/s41467-019-09767-w. Found: `tinyfish.web.search.publications`. Read: `tinyfish.web.fetch`, Europe PMC full-text XML.

- Results: "Rin showed an increase in the a-to-c and deep-to-superficial direction (Fig. 5d, e". No rheobase is reported.

**Morse-Mora and colleagues 2026** (the St18 preprint cited above as Watson and colleagues 2026), bioRxiv, doi 10.64898/2026.07.04.736487. Found: `exa.web.search.publications`. Read: `tinyfish.web.fetch`, biorxiv.org full text.

- Results: "St18+ neurons showed significantly stronger burst firing than St18− cells, as well as a lower current threshold for AP generation, and lower cell capacitance". No values in the text.

**Hunt, Linaro, Si, Romani and Spruston 2018** (entry above). Read again: `exa.web.contents.get`, abstract and supplementary legends only.

- Drug data, Supplementary Figure 1: with carbachol, "rheobase current p = 0.2" in 8 regular-spiking cells; values only in the figure.
- In vivo, reported only: Supplementary Figure 12, "cluster-1 (RS, black, n = 117 cells) and cluster-2 (B, red, n = 23 cells)" among juxtacellular units; no firing rates by type.

**E10 uses**: equal thresholds (`athorny_theta1`) and the models' 69/200 (`athorny_theta0.345`) as further range conditions. No in-vivo measurement of firing rate or active share by type was found.

### Change 8: what the brain has at learning; mossy facilitation

**Vyleta, Borges-Merjane and Jonas 2016**, *Plasticity-dependent, full detonation at hippocampal mossy fiber–CA3 pyramidal neuron synapses*, eLife 5:e17977, doi 10.7554/eLife.17977, PMC5079747. Found and read: `tinyfish.web.fetch`, Europe PMC full-text XML.

- Results: "For a 50-Hz train of stimuli, the ratio EPSC2 / EPSC1 was 2.57 ± 0.42, and the ratio EPSC3 / EPSC1 was 3.12 ± 0.62."
- Methods: slices "from 21- to 23-day-old Wistar rats"; single mossy fibre terminals stimulated in the bouton-attached configuration, "at near-physiological temperature (31–34°C)".

**E10 uses**: mossy excitation × 1, × 2.57 and × 3.12 in the first, second and third round of an event, × 3.12 after (main).

**Pernía-Andrade and Jonas 2014**, *Theta-gamma-modulated synaptic currents in hippocampal granule cells in vivo define a mechanism for network oscillations*, Neuron, doi 10.1016/j.neuron.2013.09.046. Found and read: `tinyfish.web.fetch`, Europe PMC full-text XML.

- Results: "in awake rats, GCs generated spikes in three out of eight recordings"; "in the subpopulation of firing GCs the proportion of single spikes was 35%, whereas the proportion of bursts was 65% ± 22%, with on average 3.3 ± 0.9 action potentials per burst".

**E10 uses**: an active granule cell's input arrives as a burst of about three spikes, so the facilitation covers three spikes. The 35% of events that are single spikes are not represented: every event is treated as a burst.

**Zucca, Griguoli, Malézieux, Grosjean, Carta and Mulle 2017** (entry above, the Journal of Neuroscience paper, doi 10.1523/JNEUROSCI.2057-16.2016, PMC6596754). Found: `exa.web.search.publications`. Read: `tinyfish.web.fetch`, PubMed Central full text.

- Results: field EPSPs facilitated in trains: "10th vs 1st stimulation: 20 Hz, 501 ± 80 (n = 14 ...); 10th vs 1st stimulation: 40 Hz (470 ± 90, n = 12".
- Results: "the IPSP that followed mf–CA3 EPSPs were not significantly affected by changes in frequencies (0.05 Hz, −2.98 ± 0.79 mV; 1 Hz, −3.32 ± 0.64 mV; 3 Hz, −3.87 ± 1.3 mV; 10 Hz, −2.19 ± 0.39 mV".
- Results: CA3 pyramidal cell spike probability after granule-cell stimulation, "0.05 Hz, 1.7 ± 1.7% (n = 4); 1 Hz, 3.6 ± 0.8% (n = 7); 3 Hz, 5.7 ± 2% (n = 7); 10 Hz, 18.1 ± 2.8% (n = 7); 20 Hz, 5.6 ± 3.3% (n = 5); 40 Hz, 4.5 ± 2.4%".
- Drug data, Results: gabazine "significantly increased the firing probability in response to GCs stimulation at 1 Hz (control, 2.7 ± 0.7%; gabazine, 34.8 ± 4%; n = 8".

**E10 uses**: the feedforward inhibition is not facilitated; the 20 Hz train value, 501%, is the upper bound of the facilitation (`facil_high`, from the third round on); the spike probabilities are the recording the model contradicted before correction 1.

**Torborg, Nakashiba, Tonegawa and McBain 2010**, *Control of CA3 output by feedforward inhibition despite developmental changes in the excitation-inhibition balance*, Journal of Neuroscience, doi 10.1523/JNEUROSCI.3099-10.2010. Found: `exa.web.search.publications`. Read: `exa.web.contents.get`, jneurosci.org full text.

- Results (young adult mice, postnatal days 30 to 40): "the average MF-driven polysynaptic IPSC dataset did not change during a train of stimuli (S5/S1 = 0.7 ± 0.4; n = 6)"; EPSCs onto CA3 pyramidal cells "facilitated to the same degree in control (S5/S1 = 3.6 ± 0.7, n = 6) and CA3-TeTX (S5/S1 = 5.3 ± 0.9, n = 7; p > 0.1) mice".

**E10 uses**: the feedforward inhibition is not facilitated. Mutant data, reported only: blocking CA3 output (CA3-TeTX) left mossy facilitation unchanged.

**Toth, Suares, Lawrence and McBain 2000**, Journal of Neuroscience, doi 10.1523/JNEUROSCI.20-22-08279.2000, PMC6773175. Found and read: `tinyfish.web.fetch`, PubMed Central full text.

- Results: "A comparison of the first EPSC amplitude with the fifth EPSC amplitude (EPSC5/EPSC1) in the train revealed a mean facilitation of 343.9 ± 52.6% (n = 22 cells)" (20 Hz, rat slices); at 4 Hz, frequency facilitation of "1049 ± 261% of control (n = 8)".
- Drug data: the mGluR antagonist MCPG raised 4 Hz facilitation to "1403 ± 379%".

**E10 uses**: reported; the fifth-pulse value lies between the main and the upper bound.

**Salin, Scanziani, Malenka and Nicoll 1996**, PNAS, doi 10.1073/pnas.93.23.13304, PMC24088. Found and read: `tinyfish.web.fetch`, PubMed Central page.

- Results: changing the stimulation frequency from 0.05 to 0.2 Hz "resulted in a greater than 2-fold reversible increase in the size of the mossy fiber response, but only a 20% increase in the assoc/com responses"; slices "from 5- to 15-day-old guinea pigs".
- Drug data: EGTA-AM "virtually blocked PPF"; the CaMKII inhibitor KN62 "considerably reduced the responses at higher frequencies".

**E10 uses**: reported; frequency facilitation is what Zucca's pairs measure in vivo.

### Correction 1: the mossy pair at the rate granule cells fire in their field

**GoodSmith and colleagues 2017**, Neuron, doi 10.1016/j.neuron.2016.12.026. Found and read: `tinyfish.web.fetch`, PubMed Central full text.

- Results: "All identified granule cells (4 in the upper blade and 4 in the lower blade of the GCL) had a single firing field in the environment tested"; "The average peak rate of the granule cells was 6.44 ± 1.25 Hz (Figure S6)" (juxtacellularly labelled cells in rats).

**Vandael, Borges-Merjane, Zhang and Jonas 2020**, *Short-term plasticity at hippocampal mossy fiber synapses is induced by natural activity patterns and associated with vesicle pool engram formation*, Neuron, doi 10.1016/j.neuron.2020.05.013. Found and read: `tinyfish.web.fetch`, Europe PMC full-text XML.

- Results: "on average, GCs fired at low frequency (average firing frequency, 0.029 ± 0.011 Hz)" (43 morphologically identified active granule cells, head-fixed rodents).

**E10 uses**: an active granule cell fires in its field at about 6.44 Hz; the mossy pair at that rate is interpolated between Zucca's 3 Hz and 10 Hz pairs (1.283 mV and −3.044 mV). The average over all time, 0.029 Hz, mixes field firing with long silence and is reported only.

Not found: rheobase by type in the text of Sammons and colleagues 2024 or of the St18 preprint (figures only); the main text of Hunt and colleagues 2018; in-vivo firing rates or active shares of athorny against thorny cells during exploration; mossy facilitation in trains recorded in awake animals.

## Sources for the fourth amendment (2026-10-26)

The protocol's "Fourth amendment before any scored run" rests on the sources below. Every search and fetch went through treg: searches with the Europe PMC search service and the NCBI ID converter, fetched through `tinyfish.web.fetch` (free), or `exa.web.search.publications`; page text with `tinyfish.web.fetch` (PubMed Central pages, Europe PMC full-text XML, bioRxiv), `exa.web.contents.get` ($0.001 per page) or `firecrawl.web.scrape` ($0.005 per page, for a supplementary PDF). Treg spend for the fourth amendment was about $0.04 (balance $16.74 before, $16.70 after).

### Change 10: time-stepped dynamics with leaky membranes

**Kowalski, Gan, Jonas and Pernía-Andrade 2016**, *Intrinsic membrane properties determine hippocampal differential firing pattern in vivo in anesthetized rats*, Hippocampus 26:668, doi 10.1002/hipo.22550, PMC5019144. Found: Europe PMC search through `tinyfish.web.fetch`. Read: `tinyfish.web.fetch`, Europe PMC full-text XML.

- Table 1 (whole-cell in vivo, anaesthetised rats aged 27 to 31 days; mean ± SEM, cells in parentheses): CA3 pyramidal neurons, "Membrane time constant (ms) | 50 ± 4 (9)"; CA1 12 ± 1 (6); granule cells 16 ± 1 (5); CA3 input resistance 186 ± 8 MΩ (41).
- Methods: "τm was estimated from the slow component of a biexponential fit" to responses to 1-s pulses of −200 pA.

**E10 uses**: τm = 50 ms for both CA3 types (no value by type was found).

**Hemond and colleagues 2008**, Hippocampus 18:411, doi 10.1002/hipo.20404, PMC4339291. Found: Europe PMC search through `tinyfish.web.fetch`. Read: `tinyfish.web.fetch`, PubMed Central page.

- Results (rat CA3b slices, 34 to 35 °C): "Mean values for τm and RN were 61.4 ± 4.0 ms and 126 ± 8 MΩ, respectively (n=35)".

**E10 uses**: reported beside the in-vivo value.

**Bazelot, Dinocourt, Cohen and Miles 2010**, *Unitary inhibitory field potentials in the CA3 region of rat hippocampus*, Journal of Physiology, doi 10.1113/jphysiol.2009.185918, PMC2911213. Found: Europe PMC search through `tinyfish.web.fetch`. Read: `tinyfish.web.fetch`, PubMed Central page.

- Results (rats 7 to 10 weeks, 35 to 37 °C; mean ± SD): "The mean latency of triggered events from 19 interactions was 2.0 ± 0.6 ms" (inhibitory field events triggered by a pyramidal cell's spike).
- Results: "The decay time constant of intracellular IPSPs was 18.9 ± 6.6 ms"; "As expected for an extracellular potential due to a transmembrane current ... field potentials decayed more quickly than either intracellular event with a mean time constant of 6.9 ± 1.9 ms (n= 7".

**E10 uses**: a time step of 2 ms, the delay of feedback inhibition; the inhibitory current decays with 6.9 ms (the membrane, which the IPSP's 18.9 ms includes, is modelled on its own).

**Bazelot, Teleńczuk and Miles 2016**, Journal of Physiology, doi 10.1113/JP271644, PMC4865576. Found and read as above.

- Results: "The mean delay from the pyramidal cell spike to the first wave of the SPW was 2.7 ± 0.5 ms"; "A delay of 2–3 ms is similar to that between pyramidal cell firing and discharge of a post-synaptic interneurone".

**Miles 1990**, Journal of Physiology 428:61, doi 10.1113/jphysiol.1990.sp018200. Found: Europe PMC search through `tinyfish.web.fetch`. Read: `exa.web.contents.get`, abstract only.

- Abstract: "The latencies of these IPSPs could be as short as 3 ms".

**Guzman, Schlögl, Frotscher and Jonas 2016**, supplementary materials (entry above). Read: `firecrawl.web.scrape` of the supplementary PDF.

- Table S1, "Functional properties of unitary EPSPs and EPSCs at recurrent CA3–CA3 synapses", values at ~22 °C and ~34 °C: EPSP peak amplitude 0.56 ± 0.01 mV (n = 40) and 0.27 ± 0.1 mV (n = 5); EPSP decay time constant 80.1 ± 6.2 ms and 54.4 ± 6.8 ms; EPSC decay time constant 9.5 ± 0.6 ms and 8.7 ± 1.2 ms; EPSC2 / EPSC1 0.84 ± 0.07 (n = 10) and 1.15 ± 0.22 (n = 9); EPSC10 / EPSC1 0.52 ± 0.07 (n = 10) and 1.25 ± 0.23 (n = 9).

**E10 uses**: excitatory currents decay with 8.7 ms; a cell's output is its rate times 54.4 ms (the 34 °C values); recurrent synapses are not depressed (change 13). The unit, 0.56 mV, and the threshold of 3.3 inputs both come from the ~22 °C recordings and are kept together.

**Torborg, Nakashiba, Tonegawa and McBain 2010** (entry above).

- Results: "The 20–80% rise time of MF-mediated EPSCs was 0.63 ± 0.03 ms, which is significantly less than the average EPSC-IPSC onset latency difference of 2.2 ± 0.4 ms".

**E10 uses**: the mossy feedforward inhibition starts one step (2.2 ms) after the excitation.

**Wells and colleagues 2013**, *Novelty and anxiolytic drugs dissociate two components of hippocampal theta in behaving rats*, Journal of Neuroscience, doi 10.1523/JNEUROSCI.5040-12.2013, PMC3715395. Found: Europe PMC search through `tinyfish.web.fetch`. Read: `tinyfish.web.fetch`, PubMed Central page.

- Results: "slope baseline, 2.14 ± 0.15 Hz · m−1 · s−1 ... intercept baseline, 8.56 ± 0.07 Hz" (theta frequency against running speed, 12 rats, 5 to 30 cm/s).

**E10 uses**: theta at 8.93 Hz at 17.5 cm/s, a half-cycle of 56 ms, the study and recall windows.

**Siegle and Wilson 2014**, *Enhancement of encoding and retrieval functions through theta phase-specific manipulation of hippocampus*, eLife 3:e03061, doi 10.7554/eLife.03061. Found: Europe PMC search through `tinyfish.web.fetch`. Read: `tinyfish.web.fetch`, Europe PMC full-text XML.

- Abstract: "Stimulation in the encoding segment enhanced performance when inhibition was triggered by the peak of theta. Conversely, stimulation in the retrieval segment enhanced performance when inhibition was triggered by the trough of theta."

**E10 uses**: encoding and retrieval each take one theta half-cycle.

**Zucca and colleagues 2017** (entry above): the feedforward inhibition lasted "1 Hz, 98.2 ± 11 ms; 10 Hz, 65.4 ± 5.6 ms; n = 14".

**E10 uses**: after the item's input stops, the feedforward inhibition lasts 78.4 ms (6.44 Hz, by interpolation); sustained activity is read in the theta half-cycle after it ends.

### Change 11: thresholds that vary from cell to cell

**Linaro, Levy and Hunt 2022**, S1 Table (entry above): rheobase, median [25th, 75th], thorny 250 [150, 400] pA, a-thorny 100 [50, 150] pA.

**Watson, Vargas-Barroso and Jonas 2025**, Figure 4H (entry above): rheobase, mean ± SEM, superficial 127.7 ± 4.1 pA (n = 354), deep 77.2 ± 2.6 pA (n = 171).

**E10 uses**: each cell's threshold times a log-normal factor with median 1; log-sd 0.727 (thorny) and 0.814 (athorny) from the interquartile ranges, ln(Q3 / Q1) / 1.349 (main); 0.558 and 0.421 from the standard deviations, SEM × √n, as coefficients of variation (range, `spread_watson`); none (`spread0`).

### Change 12: graded firing

**Kowalski and colleagues 2016** (above), Table 1 and Results (CA3 pyramidal neurons in vivo, cell types not separated):

- "AP current threshold (pA) | 18 ± 3 (36)"; "Gain (Hz pA−1) | 10 ± 1 (36)"; "Spike frequency (Hz) | 26.2 ± 1.8 (34)", evoked "by +200 pA current injection"; "Spikes per burst | 4.18 ± 0.34 (34)"; "ISI within burst (ms) | 7.8 ± 0.57 (34)". Granule cells: "ISI within burst (ms) ... 4.06 ± 0.13 (11)".
- Results: "the corresponding f–I relations were fit with a semi‐logarithmic input‐output function ... The current threshold was quantified as the intersection of the fitted curve with the abscissa, and the gain of the f–I relation was measured as the slope factor of the fitted function."

**E10 uses**: rate = 10 Hz × ln(I / rheobase) above rheobase (10 × ln(200 / 18) = 24.1 Hz at +200 pA against 26.2 Hz measured); a burst lasts 3.18 × 7.8 = 24.8 ms; granule cells' second and third spikes arrive 4.06 and 8.12 ms after the first.

**Linaro, Levy and Hunt 2022**, S1 Table: initial frequency, median [25th, 75th] {range}, thorny 5.7 [4.2, 7.8] {2.2, 59.2} spikes/s, a-thorny 143 [123, 172] {91, 200}; AHP −6.2 against −1.2 mV; ADP −1 against 2.4 mV.

**E10 uses**: an athorny cell that starts to fire bursts at 143 Hz; maximal rates 59.2 Hz (thorny) and 200 Hz (athorny).

### Change 13: recovery after firing

- **Refractory period**: no measured absolute refractory period of CA3 or hippocampal pyramidal cells was found. The shortest intervals recorded in vivo were 4.9 ± 0.2 ms within spontaneous CA3 bursts (Kowalski and colleagues 2016, Results).
- **Adaptation and afterhyperpolarization**: sizes are measured (AHP −6.2 against −1.2 mV, Linaro, Levy and Hunt 2022, S1 Table; fast AHP 10.2 ± 0.5 mV and an adaptation index of 0.34 ± 0.04, Hemond and colleagues 2008), but no recovery time constant of the afterhyperpolarization of CA3 pyramidal cells was found.
- **Recurrent synapses**: at ~34 °C, EPSC10 / EPSC1 over a 20 Hz train was 1.25 ± 0.23 (Guzman and colleagues 2016, Table S1), no depression; release probability 0.37 ± 0.04 (Table S2).
- **Perforant synapses onto CA3**: **Berzhanskaya, Urban and Barrionuevo 1998**, Journal of Neurophysiology 79:2111, doi 10.1152/jn.1998.79.4.2111 (found: Europe PMC search through `tinyfish.web.fetch`; read: `exa.web.contents.get`): paired-pulse facilitation at lateral and paired-pulse depression at medial perforant synapses, with no ratios in the text read.
- **Mossy boutons over long trains**: **Vandael and colleagues 2020** (entry above), Methods: trains of 100 stimuli at 100 Hz with less than 50% depression were excluded (18% of traces), so most such trains depressed by half or more.

**E10 uses**: none of these is added. A refractory period shorter than the 2 ms step has no effect on rates up to 200 Hz; adaptation has no measured recovery time; recurrent synapses do not depress at physiological temperature; perforant short-term plasticity has no numbers; mossy depletion needs trains far longer than the three-spike bursts of a theta half-cycle.

Not found: τm by CA3 cell type; an awake in-vivo CA3 τm; an absolute refractory period; an afterhyperpolarization recovery time constant; perforant paired-pulse ratios onto CA3; f-I slopes by type in text (figures only); in-vivo activity of athorny against thorny cells during exploration.

### Check: the athorny share

**Zheng and colleagues 2026** (entry above), Nature Neuroscience, doi 10.1038/s41593-026-02388-9. Read: `tinyfish.web.fetch`, Europe PMC full-text XML.

- Results: "We found that many inhibitory cells preferentially target either sparsely thorny cells or thorny cells, as indicated by the differing number of synapses onto each group".
- Discussion: "Our findings suggest that thorny cells are controlled by stimulus-driven feedforward inhibition, whereas the sparsely thorny cells are controlled by internally driven inhibition from recurrent input." Synapse counts by type appear only in Figure 6.

**Morse-Mora and colleagues 2026** (entry above). Read again from the saved text.

- Results: "GABAzine-sensitive feedforward inhibition was approximately twice the magnitude onto superficial St18− PNs compared to deep St18+ PNs (mean: sup, −2.5 mV; deep, −1.3 mV)" after optogenetic activation of deep cells.
- Discussion: "Both CA3 PN subtypes are strongly modulated by cholinergic input, which increases superficial and decreases deep PN activity"; "Deep and superficial subnetworks receive independent perisomatic inhibition".

**Hunt and colleagues 2018**, Supplementary Figure 1 (entry above): with carbachol a regular-spiking cell shifts "to burst-firing" and a bursting cell "to regular spiking"; rheobase unchanged (p = 0.2, 8 cells; p = 0.49, 9 cells).

**Marrosu and colleagues 1995**, *Microdialysis measurement of cortical and hippocampal acetylcholine release during sleep-wake cycle in freely moving cats*, Brain Research, doi 10.1016/0006-8993(94)01399-3. Found: `exa.web.search.publications`. Read: abstract, Europe PMC search through `tinyfish.web.fetch`.

- Abstract: "ACh release increased by approximately 100% during quiet waking (QW) and by 175% during active waking (AW) as referred to slow wave sleep (SWS) baseline."

**Mishra, Kim, Guzman and Jonas 2016** (entry above), Results: "the STDP induction curve was nearly symmetric and surprisingly broad, with a maximum near Δ t=0 and a half-duration of 142 ms"; "At near-physiological temperature (∼33 °C) ... (half-duration 133 ms".

**E10 uses**: none of these sets a value. They are the measured mechanisms checked against the athorny share (protocol, fourth amendment) and the reason a pattern is every cell that fires within a half-cycle.

## Sources for the fifth amendment (2026-10-26)

Every fetch went through treg. Treg spend for the fifth amendment was about $0.02 (balance $16.70 before, $16.68 after).

### Change 17: inhibition of athorny cells

**Zheng and colleagues 2026**, Figure 6a (entry above). The figure page's text was read with `olostep.web.scrape` (markdown), which gave the image's address; the image itself was obtained with `olostep.web.scrape` (screenshot of the image address, $0.002), and the hosted screenshot was saved as a file. Earlier attempts (Europe PMC image through `firecrawl.web.scrape`; the PubMed Central figure page through `olostep.web.scrape`) returned no image. The values were read off panel a by locating each point's centre and converting with the axis ticks (x: 0 to 1,400 synapses onto thorny cells; y: 0 to 1,400 onto sparsely thorny cells).

- Figure 6 legend: "a, Number of inhibitory synapses to thorny and sparsely thorny cells. Each circle represents the number of synapses from an inhibitory axon. Inhibitory axons are classified as perisomatic-targeting or dendritic-targeting".
- Results: "From this set, we further selected axons with 200 or more output synapses onto pyramidal cells with known subtypes. We found that many inhibitory cells preferentially target either sparsely thorny cells or thorny cells".
- Results: "By contrast, inhibitory cells presynaptic to sparsely thorny cells are not driven by MF axons." "Our findings suggest that thorny cells are controlled by stimulus-driven feedforward inhibition, whereas the sparsely thorny cells are controlled by internally driven inhibition from recurrent input."
- Read off panel a: 37 perisomatic axons, 13,616 synapses onto thorny and 7,862 onto sparsely thorny cells; 4 other axons, 312 and 1,302.

**E10 uses**: athorny cells receive 1.83 times the feedback inhibition of a thorny cell (perisomatic axons; 24% of cells sparsely thorny); half and twice that, run.

**Morse-Mora and colleagues 2026** (entry above): −2.5 mV onto superficial and −1.3 mV onto deep cells after optogenetic activation of deep cells. Reported as a direction conflict.

### Changes 14 to 16

**Mishra, Kim, Guzman and Jonas 2016** (entry above): STDP half-duration 142 ms (133 ms at about 33 °C). **Pernía-Andrade and Jonas 2014** (entry above): 65% ± 22% of firing events bursts, 35% single spikes. **Guzman, Schlögl, Frotscher and Jonas 2016** (entry above): mean connection probability 0.92% in rat CA3.

**E10 uses**: a pattern is the cells that spike at least once in the half-cycle; sparse wiring with the binomial spread of active partners; 65% of granule events are bursts.

## Sources for the eighth amendment (2026-11-21)

Read status as recorded in the research note for this amendment: "full text" means the methods and results were read, "abstract only" that only the abstract was. Values from abstract-only or secondhand sources are reported and not used.

**Prince LY and colleagues (2021)**, PLoS Computational Biology 17:e1009435, doi:10.1371/journal.pcbi.1009435. Full text. Mouse C57BL/6, 4 to 6 weeks, slices at 33 to 35 °C, carbachol 5 µM.
- Recurrent: "5 μM CCh caused a ~50% depression in excitatory synaptic transmission (Fig 6A and 6C; 42.4 ± 8.2% of baseline measured at 1st pulse, n = 4, p < 0.05) accompanied by an increase in PPR."
- Mossy: "Application of 5 μM CCh depressed EPSC amplitudes by ~25%": 75.6 ± 17.0% (first pulse) and 66.2 ± 11.9% (fourth) of baseline, n = 7, paired-pulse ratio unchanged (Fig 1C).
- Mossy feedforward inhibition: "no consistent effect on the 1st IPSC in a train but depressed subsequent IPSC amplitudes"; fourth IPSC 29.3 ± 13.5% of baseline, n = 6 (Fig 1D).
- Pyramidal cells: depolarisation 4.8 ± 1.5 mV, n = 5; input resistance +9.0 ± 9.2 MΩ, p = 0.24 (Fig 6D).
- Discussion: "The concentration of CCh used (5 μM) produces effects in the hippocampus that closely match those caused by optogenetically induced release."

**E10 uses**: recurrent × 0.424, mossy excitation × 0.756, feedforward inhibition unchanged (× 0.293 as a range); the depolarisation is reported, not entered.

**Kremin T and Hasselmo ME (2007)**, Neuroscience, doi:10.1016/j.neuroscience.2007.07.007. Full text. Rat, 5 to 8 weeks, slices at 33 to 34 °C. At 5 µM carbachol, stratum radiatum field EPSP suppressed by 47.6 ± 7.9% and stratum lacunosum-moleculare by 35.5 ± 5.5% (p = .22); at 1 µM 31.7 ± 4.8% against 16.6 ± 3.6% (p = .03); at 20 µM 84.2 ± 3.3% against 52.1 ± 6.1%; suppression in both strata "completely eliminated by atropine challenge".

**E10 uses**: perforant × 0.645 (main), recurrent × 0.524 (range).

**Vogt KE and Regehr WG (2001)**, Journal of Neuroscience 21:75, doi:10.1523/JNEUROSCI.21-01-00075.2001. Full text. Rat, 15 to 21 days, slices at room temperature, muscarine 10 µM. Recurrent NMDA-receptor EPSC to 52% of control; mossy transmission 99 ± 7% of control with the dentate gyrus cut and GABA-B receptors blocked; "Direct presynaptic inhibition is only present at A/C terminals, whereas MF transmission was affected by two indirect mechanisms"; spontaneous IPSC frequency from 0.3 ± 0.2 to 2.0 ± 0.4 Hz.

**E10 uses**: recurrent × 0.52 (range); mossy unchanged (range).

**Kis N and colleagues (2024)**, PNAS 121:e2321501121, doi:10.1073/pnas.2321501121. Full text. "As another difference, cholinergic stimulation suppressed bursting in athorny cells (33) whereas we uniformly observed facilitation of CSBs" (reference 33 is Hunt and colleagues 2018). Carbachol 2 µM in adult rat CA3 "facilitated CSB firing"; "In our rat dataset apparently all cells possess TEs albeit in varying densities."

**Hunt DL and colleagues (2018)**, Nature Neuroscience 21:985, doi:10.1038/s41593-018-0172-7. Abstract only: thorny and athorny cells "are differentially modulated by acetylcholine."

**E10 uses**: the direction of the athorny effect only (no burst at study, as a range).

Reported and not used: Szabó GG and colleagues (2010, European Journal of Neuroscience, full text), perisomatic unitary IPSCs to 28.3%, 30.2% and 6.0% of control at 2 to 5 µM carbachol, mouse, room temperature; Palacios-Filardo J and colleagues (2021, Nature Communications, full text), CA1, light-released acetylcholine depressed the Schaffer collateral and temporoammonic EPSCs to 69 ± 5% and 79 ± 4%; Dannenberg H (2015, thesis, full text), septal cholinergic stimulation raised firing in most CA3 interneurons and lowered it in most principal cells; Rogers and Kesner (2003, 2004) and Hunsaker, Rogers and Kesner (2007), abstracts only, scopolamine in CA3 impaired encoding; Thiel, Huston and Schwarting (1998), abstract only, hippocampal acetylcholine rose with exploration of a novel environment.

### Revision of change 18

**Hasselmo ME, Schnell E and Barkai E (1995)**, Journal of Neuroscience 15:5249, doi:10.1523/JNEUROSCI.15-07-05249.1995. Full text. Rat, submerged slices at 36 ± 1 °C. "The average suppression of the rising slope of synaptic potentials was 16.8 ± 9.8% at 1 µM (percent change ± standard error) (n = 5), 40.5 ± 7.7% at 5 µM (n = 5), 65.8 ± 3.7% at 20 µM (n = 5), and 76.7 ± 4.3% at 100 µM (n = 12)." No numbers for stratum lacunosum-moleculare or lucidum: suppression "appears to be weaker" there.

**E10 uses**: agreement with the main recurrent factor at 5 µM.

**Humphries RE (2023)**, PhD thesis, University of Bristol, "Neuromodulation of CA3 synaptic transmission and integration". Full text. Mouse ChAT-Cre x Ai32, 4 to 7 weeks, slices at 32 to 38 °C, light on cholinergic axons (5 ms pulses at 2 Hz for 5 minutes). "The change in recurrent EPSC amplitude with acetylcholine release was slightly reduced on average by 6.27 ± 5.68 % (n = 14 cells from 8 mice), whereas the perforant path EPSC amplitude was slightly increased by 12.19 ± 9.15 % (n = 12 cells from 8 mice), however neither change was significant." Perisomatic IPSC cut by "13.98 ± 4.99 % (p < 0.05, n = 13 cells from 8 mice)". With 5 µM carbachol in her own cells, recurrent EPSCs fell by 57.56 ± 8.20% (the cells published in Prince and colleagues 2021).

**E10 uses**: ranges, recurrent × 0.937, perforant × 1.122, feedback inhibition × 0.86.

**Hunt DL and colleagues (2018)**, Nature Neuroscience 21:985. Figure legends and images; running text not read; values read off plots are estimates. Light-released acetylcholine in mouse slices: athorny initial firing frequency about 170 to about 105 Hz (n = 11), afterdepolarisation about 2.8 to 1.3 mV (n = 7, P = 0.02), spontaneous intervals under 10 ms about 55% to 22% (P = 4.5 × 10⁻⁸); thorny initial frequency about 10 to about 175 Hz (n = 12), afterdepolarisation about 1.0 to 2.4 mV (n = 8, P = 0.000062), intervals under 10 ms about 2% to 27% (P = 3.1 × 10⁻⁷). Legend: "Note that modulations of the ADP are in opposite directions for regular-spiking cells relative to bursting cells." Rat, 5 µM carbachol: regular-spiking rheobase about 85 to 105 pA (p = 0.2), output about 5 to 55 Hz (p = 0.03); bursting rheobase about 95 to 100 pA (p = 0.49), output about 150 to 60 Hz (p = 0.04). In vivo, juxtacellular units: "Cluster-1 (84.6%) Thorny (n = 9 of 9)" and "Cluster-2 (15.4%) Athorny (n = 4 of 4)"; population panels "cluster-1 (black, n = 117 cells) and cluster-2 (red, n = 23 cells)".

**E10 uses**: athorny burst × 0.5 at study; thorny onset burst at study, 17.5-fold the thorny initial frequency; thresholds unchanged; 15.4% (23 of 140 units) as the in-vivo reference for the athorny share.

## Sources for the nineteenth amendment (2026-11-23)

**Baker, Perez-Rosello, Migliore, Barrionuevo and Ascoli 2011** (entry above). Read again: PubMed Central full text, PMC4164295, through the PubMed full-text tool.

- Table 3, "Mean response properties in passive voltage clamp", AMPA receptor responses, Perforant Path, columns cells, sweeps, peak (pA), time to peak (ms), half-height width (ms), mean ± SE: "Experiment 8 112 9.01±1.76 10.48±0.83 19.11±1.31"; "Model 17 3984 9.12±0.87 10.97±0.73 18.58±1.17".
- Table 4, "Predicted mean response properties in passive current clamp", AMPA, "Perforant Path 17 3984 0.34±0.03 23.85±1.20 54.98±1.59" (peak mV, time to peak ms, half-height width ms; model only).
- Fig. 2 caption: time to peak "Time is relative to onset of synaptic activation".
- Section 2.3: the fitted data are "synaptic responses in CA3b pyramidal cells where voltage-gated channels were blocked"; Section 2.4.2: "A random effects one-way classification model (Miller 1998) was used to estimate the mean and standard error of experimental results described in the companion paper".
- Section 3.1: "An AMPA receptor reversal potential of 0 mV was used throughout."

**E10 uses**: the perforant input's time to peak, declared as 10.48 ms (recorded current, a lower bound for the potential) to 23.85 ms (the model's predicted potential); the 0 mV reversal for the driving-force arithmetic only (nineteenth amendment, changes 30 and 32).

**Vyleta, Borges-Merjane and Jonas 2016** (entry above). Read again: PubMed Central full text, PMC5079747, through the PubMed full-text tool.

- Results: "spike probability for the third EPSP increased to 0.82 ± 0.09"; "To assess the contribution of postsynaptic temporal summation, we simulated the extent of superposition of three temporally shifted identical EPSPs. For an EPSP decay time constant of 134 ms, the ratio EPSP2 / EPSP1 was 1.86, and the ratio EPSP3 / EPSP1 was 2.60. Thus, the increase of EPSP amplitude during a train was primarily generated by presynaptic facilitation, and to a smaller extent by postsynaptic summation."
- Methods: "inhibition was not preserved in our recording conditions"; with gabazine and without, no difference in "total charge during the 3 x 50-Hz stimulus train (25.1 ± 10.1 versus 39.4 ± 7.6 pC ...)"; "For calculating facilitation ratios, EPSC peak amplitudes were normalized to the value for the first EPSC of a train"; "Values are given as mean ± standard error of the mean (SEM)".

**E10 uses**: linear summation of the burst's PSPs (as the authors' own superposition); the spread of unitary EPSPs across pairs (9.6 ± 2.4 mV, SEM over 6 to 8 pairs, an sd of 5.9 to 6.8 mV) as the reason check 1 gives each cell one connection from the network's weight rule.

**Zucca and colleagues 2017** (entry above). Not read again: the PubMed Central page and Europe PMC returned no full text through the tools tried, so whether its spike probabilities are mean ± SEM, and how they spread across cells, was not read. The split of the in-vivo distance into a part per cell and a part per moment is declared as a range for this reason.

*Addition, 2026-11-23, after the plan was committed.* Read again from the text of the PDF saved when the paper was first read (Journal of Neuroscience 37(3):587–598). Methods, Statistical analysis: "Values are given as the mean ± SEM of n experiments." Results: "stimulation at 10 Hz increased the probability of action potential discharge in 7 of 14 CA3 PCs (Fig. 6 E, F). The spike probability response in CA3 PCs was significantly different between 0.05 and 10 Hz [0.05 Hz, 1.7 ± 1.7% (n = 4); 1 Hz, 3.6 ± 0.8% (n = 7); 3 Hz, 5.7 ± 2% (n = 7); 10 Hz, 18.1 ± 2.8% (n = 7)"; Fig. 6 legend: spike probability "measured within 30 ms interval from the beginning of the light pulse"; Results: "CA3 PCs were characterized by low spontaneous firing frequency (2 ± 0.38 Hz; n = 11)". So the 18.1% is a mean over 7 cells with an sd across cells of about 7.4% (2.8 × √7), far below the 38% that fixed differences between cells alone would give at that mean (each cell firing on every pulse or on none); and 2 Hz of spontaneous firing gives about 6% in a 30 ms window.

## Limits the sources set

- **Mossy values are from anaesthetised mice, "one or a few" granule cells, and somatic potentials.** No human value, no awake value and no value for exactly one granule cell were found. The model has no spike timing, so the excitation that precedes the inhibition by a few milliseconds becomes one round of excitation before the inhibition starts (Zucca and colleagues 2017).
- **The mossy pair is read at the field rate of granule cells** (6.44 Hz; GoodSmith and colleagues 2017, 8 identified cells), interpolated between pairs recorded with regular trains at 3 and 10 Hz; the 1, 3 and 10 Hz pairs are run, so the inhibition the conditions cover runs from −3.91 to −6.91 units.
- **Mossy facilitation within a burst comes from slices** (single boutons at 50 Hz, rats 21 to 23 days old; Vyleta, Borges-Merjane and Jonas 2016); the in-vivo train value (Zucca and colleagues 2017) is a field potential after ten pulses and is run as an upper bound.
- **Feedforward inhibition reaches thorny cells** (Zheng and colleagues 2026); how it spreads among them is unmeasured, so the contacted-cells check remains.
- **DG's feedback inhibition saturates at 4% active, as measured (Braganza and colleagues 2020); CA3's grows in proportion to activity**, since no CA3 measurement of inhibition against activity was found.
- **No unitary temporoammonic EPSP was found**; fix 5 uses the measured conjunction (plateaus, about 30% more firing) rather than a passive synaptic weight.
- **Athorny cells' perforant input is unmeasured by type**; their recurrent rates by type disagree between the two multipatch studies except for athorny to thorny, the rarest in both, and both are run; their threshold comes from recorded rheobase (medians, no cell counts; Linaro, Levy and Hunt 2022), with a second recording sorted by depth rather than by type (Watson, Vargas-Barroso and Jonas 2025); the share of the type ranges from 12% to 34% across methods; no in-vivo active share by type was found.
- **Potentiation is measured as a fold change in slices**, at compound CA3-CA3 potentials (Mishra and colleagues 2016), at unitary potentials in slice cultures (Debanne, Gähwiler and Thompson 1998), and at perforant field potentials with GABA-A receptors blocked (McMahon and Barrionuevo 2002); no human value was found, and a field value bounds the change at one potentiated synapse from below.
- **The dense recurrent network** gives a thorny cell the expected input of about 60 active partners and an athorny cell about 102 at 2% activity, against about 61 at the measured rat connectivity (0.92%) and about 175 at a prediction from anatomy (2.65%).
- **CA3's per-event activity is unmeasured**; the 14% and 18% measurements span minutes of exploration.
- **BR's 57% is MRI volume loss**, not a count of cells.
- **The perforant strength stays a model prediction** (Baker and colleagues 2011, as in E9), and every synaptic strength is from rodents; the human recurrent potency, 0.80 mV (Watson and colleagues 2025, in the proposal's table), would change every ratio and is not run.
