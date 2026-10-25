# E10 sources

E10 rebuilds the hippocampal model's foundations from measured physiology: it removes DG's record of recently active cells, replaces a fixed number of active cells in DG and CA3 with feedback inhibition, sets mossy input to CA3 at the strength measured in living animals with the feedforward inhibition that follows it, and reads "similar" answers from the CA1 comparator. This file records what the sources say about each setting, with exact quotes and their locations, and the sources for the signal detection measures and the partial CA1 lesion. Quotes were checked against the saved texts. Titles, authors, journals, volumes and pages were checked on Crossref or Europe PMC. Where a text carries no page numbers, quotes are located by section.

**How the sources were found and read.** Every search started with the treg gateway (`mcp__treg__catalog_search`, `catalog_get`, `call`). The catalog answered (`tinyfish.web.search.publications`, free; `exa.web.contents.get`, $0.001 per call), but every `call` was refused with "not signed in, or this token is invalid or expired", and so was `balance`; treg spend for E10 is $0. The texts were then read through Europe PMC's open full-text service, PubMed Central's article pages, and open copies located with a web search, as each entry states. Two entries are read from documents other than the journal article: Guzman and colleagues 2016 from a course-hosted copy of the published article, and Case BR from the dissertation that reports the case.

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

- Results: "Additionally, as indicated by the percentage of active neurons, the context representation was more sparse in CA3 (∼18%) than in CA1 (∼35%)."

**E10 uses**: an upper bound on CA3's per-event activity (about 18% of cells active over minutes of exploring one environment, rat); with Alme and colleagues 2014 it places the 14% condition.

### Alme, Miao, Jezek, Treves, Moser and Moser 2014

*Place cells in the hippocampus: eleven maps for eleven rooms.* Proceedings of the National Academy of Sciences 111:18428-18435. doi 10.1073/pnas.1421056111. PMC4284589. Found: Europe PMC search (treg refused the call). Read: PubMed Central article page.

- Abstract: "We recorded activity from CA3 in 11 environments with nearly identical geometric features."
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

## Limits the sources set

- **Mossy values are from anaesthetised mice, "one or a few" granule cells, and somatic potentials.** No human value, no awake value and no value for exactly one granule cell were found. The model has no spike timing, so the excitation that precedes the inhibition by a few milliseconds becomes one round of excitation before the inhibition starts (Zucca and colleagues 2017).
- **The 3 Hz pair is not run.** Its excitation (1.59 units) lies inside the run range, and its inhibition (−6.91 units) is the largest measured; the range of inhibition the conditions cover is −3.91 to −5.93 units.
- **The spread of feedforward inhibition is unmeasured** for a model with one pyramidal cell type (Zheng and colleagues 2026 find it selective for thorny cells).
- **Feedback inhibition in the model grows in proportion to activity without saturating**; measured DG feedback inhibition saturates near 4% active (Braganza and colleagues 2020).
- **CA3's per-event activity is unmeasured**; the 14% and 18% measurements span minutes of exploration.
- **BR's 57% is MRI volume loss**, not a count of cells.
- **The perforant strength stays a model prediction** (Baker and colleagues 2011, as in E9), and every synaptic strength is from rodents; the human recurrent potency, 0.80 mV (Watson and colleagues 2025, in the proposal's table), would change every ratio and is not run.
