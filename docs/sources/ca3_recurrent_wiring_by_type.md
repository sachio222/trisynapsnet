# Recurrent excitation between thorny and athorny CA3 pyramidal cells

No study has measured recurrent wiring by CA3 pyramidal cell type across the whole network; the best evidence puts both ratios near 1, closer to Watson and colleagues than to Sammons and colleagues. The model takes its recurrent rates by type from one of two mouse slice studies, and the athorny takeover at recall depends on which is right: Sammons and colleagues (2025) give athorny-to-athorny over thorny-to-thorny connection rates (A→A / T→T) of 1.875 and athorny in-degree 1.70 times thorny in-degree, while Watson and colleagues (2025) give 0.62 and 1.01. Four local slice datasets sort pairs by type, and three of them give A→A / T→T between 0.62 and 1.03 (Watson; Layous and colleagues 2025 in rat, 0.96 by soma depth and 1.03 by spike shape). Sammons is the outlier at 1.875, from about 14 connections in 92 tested pairs, and its 95% interval (0.82 to 4.3) includes 1. In-degree onto athorny over thorny cells ranges from 0.59 to 1.70 across the same datasets, with a median of 1.15. The only longer-range measurement, light-evoked output of dorsal deep cells recorded in ventral CA3, gives equal excitation onto deep and superficial cells (2.7 against 2.8 mV, ratio 0.96; Morse-Mora and colleagues 2026). So the strong local preference of athorny output for athorny targets (A→A over A→T, 3.75 in Sammons, 12.6 in Watson) does not hold beyond the slice neighbourhood. Total excitation also points below 1: athorny cells have 0.56 (mouse) to 0.65 (human) of the dendritic length of thorny cells, and 0.29 of their spontaneous excitatory input rate in mouse. The electron-microscopy connectome of Zheng and colleagues (2026) does not count pyramidal-to-pyramidal synapses by type. Grades: B for the local ratios, C for any whole-network value.

Terms. Thorny cells are CA3 pyramidal cells with thorny excrescences, the large postsynaptic sites of mossy fibre input from the dentate gyrus; they fire regularly and lie superficially in the pyramidal layer. Athorny cells have few or no excrescences, burst at the onset of firing and lie deeper. Other papers call the same population deep cells, sparsely thorny cells (Zheng), St18+ cells (after a transcription factor that marks them; Cui, Morse-Mora) or aAP cells (cells with a large afterdepolarization after each spike; Layous). Watson sorts cells by soma depth and burst firing, Layous by soma depth or spike shape, Sammons by thorny excrescences in biocytin fills. A→T means a connection from an athorny (or deep) presynaptic cell onto a thorny (or superficial) postsynaptic cell; the same pattern names the other three pairs. "Rate" is connected pairs over tested ordered pairs. "In-degree onto athorny over thorny" is the expected number of recurrent inputs a cell of each type receives, a × (rate from athorny) + (1 − a) × (rate from thorny), with a = 0.24 the athorny share of CA3 pyramidal cells (Zheng, 636 cells); declared ends 0.12 and 0.34 are also shown.

## 1. Values

| Quantity | Value | Denominator | Preparation | Where | Grade |
|---|---|---|---|---|---|
| A→A, T→A, T→T, A→T rates (thorny excrescences) | 15%, 11%, 8%, 4%; all 65 / 734 = 8.9% | per tested ordered pair; A→A about 14 / 92, T→T about 29 / 362 (counts our arithmetic from the stated rates and tested numbers) | Mouse, horizontal slices 400 µm, P25 and older (mean P40), 32 to 34 °C, mostly CA3b (274 of 348 cells), up to 8 cells at once | Sammons 2025, Results, Figure 2A | B |
| Unitary EPSP by pair type, median (IQR) | A→A 1.08 (0.56), T→A 0.88 (1.03), T→T 0.57 (0.55), A→T 0.66 (0.25) mV; Kruskal-Wallis p = 0.37 | per connection | Same | Sammons 2025, Figure 2B | B for "no difference" |
| deep→deep, sup→deep, sup→sup, deep→sup (soma depth and bursting) | 9 / 400 = 2.25%, 17 / 561 = 3.03%, 58 / 1,592 = 3.64%, 1 / 561 = 0.18%; all 85 / 3,114 | per tested ordered pair | Mouse slices, P20 to 30, 21 °C, mostly mid-ventral; mean intersomatic distance 97.7 µm (unconnected) and 92.1 µm (connected), no distance dependence | Watson 2025, Results and Figure 2D (preprint), journal text read for the inhibition note | B |
| sup→sup and sup→deep along the transverse axis | proximal 4.7% and 1.1%, mid 3.3% and 3.0%, distal 2.0% and 4.9%; Fisher p = 0.37 | per tested pair | Same | Watson 2025 preprint, Figure 2F legend | C (small n per bin) |
| Depth-sorted rates, rat (superficial S, middle M, deep D thirds) | S→S 7.1% (616), S→D 8.2% (124), D→D 6.8% (94), D→S 3.0% (128); S→M 8.7% (387), M→S 7.8% (375), M→M 6.3% (247), M→D 9.0% (124), D→M 6.4% (126) | per tested pair, tested number in brackets | Rat, horizontal slices 350 µm, Voltron voltage imaging of spontaneous spikes at 23 to 26 °C, virus at P21 to 23; 164 connections in 3,078 pairs (5.3%) | Layous 2025, Figure 5B, read off the figure | B (D cells not typed as athorny) |
| Spike-shape-sorted rates, rat | rAP→rAP 7.3% (454), rAP→aAP 3.2% (217), aAP→rAP 6.6% (211), aAP→aAP 7.5% (199) | per tested pair | Same | Layous 2025, Figure 5F | C (aAP is a proxy; 7 of 8 bursting cells were aAP) |
| Untyped pyramidal-to-pyramidal connection probability by distance, EM | 11.2 ± 2.7% within 50 µm, 5.5 ± 1.9% within 250 µm | per possible pyramidal target, 7 presynaptic cells | Mouse P31, ATUM-multiSEM volume 965 × 808 × 62 µm³ | Sammons 2024 PNAS, Figure 1D | B for distance fall-off; no types |
| Long-range deep-cell output onto deep against superficial cells, EPSP | 2.7 (1.5, 3.6) against 2.8 (1.5, 3.2) mV, ratio **0.96**; p = 0.77 | per cell, same light stimulus, 18 recorded pairs, 3 mice | Mouse St18-Cre, ChIEF in dorsal CA3, recorded in mid-ventral horizontal slices, about P34 to 44, 21 °C, GABA receptors blocked | Morse-Mora 2026, Figure 4g legend | B |
| Same, latency | 4.2 (3.8, 4.9) against 4.2 (3.9, 5.0) ms | per cell | Same | Morse-Mora 2026, Figure 4f legend | B |
| Deep-cell output onto untyped CA3 pyramidal cells | 61.38 ± 12.39 pA (n = 20), 0 of 20 fired | per cell | Mouse St18-Cre, ChR2, transverse slices, 31 to 32 °C | Cui 2026, Figure 3M | B; no target type |
| Dendritic length, mouse | St18 basal about 1,200 µm, apical about 3,250 µm; thorny about 4,050 and 3,950 µm; total ratio **0.56** | per cell, St18 n = 9, thorny n = 15 | Mouse biocytin fills, 400 µm slices | Cui 2026, Figure 2M, read off the bar plot | C |
| Dendritic length, human | deep 8.3 (7.5, 8.8) mm, superficial 12.8 (10.2, 14.4) mm, ratio **0.65**; branch nodes 28 against 52 | per cell, n = 6 and 25 | Human epilepsy resections, distal CA3, deep cells sorted by bursting | Morse-Mora 2026, Figure 6e legend | B |
| Spontaneous excitatory input rate, mouse | deep 0.94 ± 0.17 Hz, superficial 3.20 ± 0.48 Hz, ratio **0.29** | per cell, GABAzine present | Mouse slices, 21 °C | Watson 2025 (see `ca3_inhibition_by_type.md`) | B; not split by source |
| Spontaneous input rate, human, excitation and inhibition mixed | deep 4.5 (2.4, 8.9) Hz, superficial 12.0 (7.0, 22.0) Hz, ratio 0.375 | per cell, n = 5 and 14 | Human resections | Morse-Mora 2026, Figure 6d legend | C |
| Recurrent synapses by type in the connectome | not counted | | Mouse EM, 0.93 × 1.03 × 0.092 mm³, 1,815 pyramidal and 229 inhibitory cells | Zheng 2026, Discussion | none |
| Recurrent excitation by type in vivo or by rabies tracing | none found | | | | |

## 2. Ratios

A→A / T→T and in-degree onto athorny over thorny, at athorny share a:

| Dataset | A→A / T→T | In-degree, a = 0.24 | a = 0.12 | a = 0.34 | A→A / A→T |
|---|---|---|---|---|---|
| Sammons 2025 | 15 / 8 = **1.875** | **1.70** | 1.53 | 1.86 | 3.75 |
| Watson 2025 | 2.25 / 3.64 = **0.62** | **1.01** | 0.91 | 1.12 | 12.6 |
| Layous 2025, depth | 6.8 / 7.1 = **0.96** | **1.29** | 1.22 | 1.35 | 2.27 |
| Layous 2025, spike shape | 7.5 / 7.3 = **1.03** | **0.59** | 0.52 | 0.66 | 1.14 |
| Median of the four | 0.99 | 1.15 | | | |

Arithmetic:
- In-degree, Sammons: (0.24 × 15 + 0.76 × 11) / (0.24 × 4 + 0.76 × 8) = 11.96 / 7.04 = 1.70.
- Watson: (0.24 × 2.25 + 0.76 × 3.03) / (0.24 × 0.18 + 0.76 × 3.64) = 2.84 / 2.81 = 1.01.
- Layous, depth (middle third left out): (0.24 × 6.8 + 0.76 × 8.2) / (0.24 × 3.0 + 0.76 × 7.1) = 7.86 / 6.12 = 1.29.
- Layous, spike shape: (0.24 × 7.5 + 0.76 × 3.2) / (0.24 × 6.6 + 0.76 × 7.3) = 4.23 / 7.13 = 0.59. The two Layous splits disagree on the cross-type rates (deep to superficial is the rarest by depth, superficial-like to aAP the rarest by spike shape), so neither split alone is a clean athorny class.
- Sammons tested counts: 92 A→A and 362 T→T pairs are stated; 734 − 92 − 362 = 280 cross-type pairs, taken as 140 in each direction. At the stated rates, 0.15 × 92 = 14 and 0.08 × 362 = 29 connections, and 65 − 14 − 29 = 22 cross-type connections against 0.11 × 140 + 0.04 × 140 = 21, which fits.
- 95% Wilson intervals: Sammons A→A 14 / 92, 9.3% to 23.9%; T→T 29 / 362, 5.6% to 11.3%; so A→A / T→T lies between 9.3 / 11.3 = 0.82 and 23.9 / 5.6 = 4.3. Watson A→A 9 / 400, 1.2% to 4.2%; T→T 58 / 1,592, 2.8% to 4.7%; ratio between 0.25 and 1.49. The two intervals overlap from 0.82 to 1.49.
- Weighting Sammons' rates by its median EPSPs gives A→A / T→T = (0.15 × 1.08) / (0.08 × 0.57) = 3.55 and in-degree 2.74, but the EPSP differences are not significant (p = 0.37) and Watson found equal unitary strength across types, so this is not used.
- Morse-Mora: 2.7 / 2.8 = 0.96. Deep cells have higher input resistance (261 against 240 MΩ, Watson), so at equal driving force the conductance ratio is about 0.96 × 240 / 261 = 0.89.
- Dendritic length: Cui (1,200 + 3,250) / (4,050 + 3,950) = 0.56; Morse-Mora 8.3 / 12.8 = 0.65.
- Overall rates differ about threefold between labs (Sammons 8.9%, Layous 5.3%, Watson 2.7%), so the ratios are compared within each study and counts are not pooled across studies.

## 3. Sources read

### Zheng Z, Park C, Hammerschmith EW, Lu R, and colleagues (2026)
Hippocampal CA3 connectomics reveals a gradient of mossy fiber inputs and selective feedforward inhibition onto pyramidal cells. Nat Neurosci 29:2311-2323. doi 10.1038/s41593-026-02388-9, PMC13533834. DOI checked on Crossref.
- How read: full text XML from Europe PMC (Results, Discussion, Methods, all figure and Extended Data legends).
- Volume and cells (Results): 0.93 × 1.03 × 0.092 mm³ of mouse CA3, "1,815 pyramidal cells and 229 inhibitory neurons" proofread and classified, over 55,000 mossy fibre axons. Sparsely thorny cells are 24% of 636 cells with long apical dendrites.
- Recurrent connectivity by type: not analysed. Discussion: "Analysis of recurrent connectivity requires circuit analysis and dataset-wide segmentation of synaptic weights (for example, spine head volumes), while accounting for the limitation posed by neuron truncation, particularly of axons. This remains a topic of interest for follow-up study."
- Total excitatory input by type: no spine or synapse totals per cell. Results: thorny cells have "more elaborate basal dendrites than sparsely thorny cells", and the two types "differ markedly in the extent of dendritic branching" (Extended Data Fig. 4d to f; no numbers in the text).
- Grade: not a source for recurrent ratios. Qualitative support (A, direct EM) for fewer dendrites on athorny cells.

### Sammons RP, Masserini S, Moreno Velasquez L, Metodieva VD, and colleagues (2025)
Sub-type specific connectivity between CA3 pyramidal neurons may underlie their sequential activation during sharp waves. eLife 13:RP98653. doi 10.7554/eLife.98653, PMC12356639. DOI checked on Crossref.
- How read: full text XML from Europe PMC (Results, Figure 1 to 3 legends, Methods, reviews and replies).
- Cells: 348 pyramidal cells, 229 thorny and 119 athorny (34%), typed by thorny excrescences in biocytin fills. Athorny cells branch farther from the soma (51.4 against 12.5 µm to the first apical branch).
- Rates (Results): "We found a high rate of connectivity (15%) between athorny cells ... and from thorny onto athorny cells (11%) ... Thorny cells connected to each other at a rate of 8% ... connections from athorny onto thorny cells were the least common, occurring at a rate of 4%". Overall 65 / 734 = 8.9%. Reciprocal pairs: 2 among athorny cells (4 / 92 connections), 2 among thorny cells (4 / 362).
- Electron microscopy: none in this paper. The EM volume with traced axons is in Sammons 2024 PNAS (below), where postsynaptic cells are not typed.
- Their "synaptic product" (rate × mean strength × presynaptic population share, Figure 3) is highest for T→A, then A→A; the population shares used are in the figure only.
- Grade B: direct paired recordings at near body temperature, but local pairs in slices, and A→A rests on about 14 connections.

### Watson JF, Vargas-Barroso V, Jonas P (2025)
Cell-specific wiring routes information flow through hippocampal CA3. Cell Rep 44:116080. doi 10.1016/j.celrep.2025.116080. DOI checked on Crossref. Preprint doi 10.1101/2024.06.24.600436, checked on Crossref.
- How read: preprint full text on bioRxiv through the browser (Results on Figure 2, Figure 2 legend). The journal text was read for `ca3_inhibition_by_type.md`; the journal page did not load on this pass.
- Rates (Results): "while superficial CA3 cells provided input to both PN subclasses (to sup: 58/1592 and to deep: 17/561 identified connections), deep cells showed prominent connectivity only to other deep PNs (9/400 connections). Only one CA3-CA3 connection was observed from deep to superficial CA3 PNs (1/561 connections)." In all, 85 connections in 3,114 tested.
- Distance (Figure 2E legend): no dependence on intersomatic distance (unconnected 97.7 ± 1.1 µm, connected 92.1 ± 5.9 µm), and a bias towards deeper postsynaptic somata.
- Slicing (Results): connectivity in the intact brain estimated "at least 1.4-fold higher than recorded in slices" in the preprint (1.7 in the journal, per the inhibition note).
- Grade B: adequate n and the cleanest depth classification, but juvenile mice at 21 °C, local pairs within about 100 µm, and absolute rates about a third of Sammons'.

### Layous R, and colleagues (2025)
Optical recordings of unitary synaptic connections reveal high and random local connectivity between CA3 pyramidal cells. J Neurosci 45:e0102252025. doi 10.1523/JNEUROSCI.0102-25.2025, PMC12410047. DOI checked on Crossref.
- How read: full text XML from Europe PMC; Figure 5 read in the browser on PubMed Central.
- Method: Voltron voltage imaging of spontaneous spikes and subthreshold responses in rat slices; "164 monosynaptic excitatory connections in 3,078 tested CA3PC–CA3PC pairs".
- By depth (Results): "superficial and middle CA3PCs innervated deep CA3PCs with high probability, while the deep to superficial connections were the rarest ... However, the connectivity between CA3PCs within the same layer was not larger than the connectivity in general." And: "Most of our observations about the connectivity rates are in agreement with a recent study (Sammons et al., 2024a), except for the lack of higher connectivity between deep CA3PCs."
- Typing: thorny excrescences were seen on 13 cells (10 superficial, 3 middle); the authors "cannot unequivocally identify athorny CA3PCs" and note that completely athorny cells have not been seen in older rats.
- Grade B for the depth split (adequate n except D→D, 94 pairs; rat; room temperature imaging), C for the spike-shape split.

### Morse-Mora RJ, Ben-Simon Y, Arcot Jayaram S, Rössler K, Jonas P, Watson JF (2026)
Hippocampal CA3 forms a two-layer network of molecularly distinct cell types in mice and humans. bioRxiv preprint, not peer reviewed. doi 10.64898/2026.07.04.736487, Europe PMC PPR1276274. DOI checked on Crossref.
- How read: full text XML from Europe PMC (Results, Figure 4 and 6 legends, Methods, Discussion).
- Long-range output (Results): dorsal St18+ cells expressing ChIEF, recorded in mid-ventral slices; excitatory PSPs "occurred with equivalent amplitudes on both CA3 PN types ... Therefore deep St18+ PNs provide long-range excitatory recurrent input to both deep and superficial CA3 PNs within the ipsilateral hemisphere." Light intensity was set per experiment to give 2 to 5 mV, so absolute size is not informative; the paired ratio is.
- Axons (Results): deep-cell axons are "almost total[ly]" confined to the ipsilateral hemisphere, innervate CA1 about five-fold less than superficial axons, and in longitudinal projections target "the very base of stratum radiatum, bordering stratum lacunosum moleculare", whereas superficial axons "target the full extent of both stratum oriens and radiatum".
- Discussion summary: deep cells "preferentially receive synaptic input from the superficial layer at the local level ... forming their own recurrent network that projects to both layers at longer distances".
- Superficial-cell output onto each type at long range: not tested.
- Human (Figure 6): deep cells sorted by burst firing have lower total dendritic length and fewer branch points, with branching "reduced in both basal and apical compartments close to the soma ... consistent with a preferential reduction in CA3 recurrent, rather than entorhinal cortical input". Thorn-bearing dendritic length was lower in proportion; no fully athorny human cells were seen. No connection testing between human cells is reported.
- Grade B: paired cells with the same stimulus, but 18 pairs, 3 mice, 21 °C, a preprint, and one direction only (deep-cell output).

### Cui W, Li H, Guo W, Wang DY, Bai EJ, Jiang Y, Sun Q (2026)
A molecularly defined recurrent CA3 circuit regulates network dynamics and spatial working memory. bioRxiv preprint, not peer reviewed. doi 10.64898/2026.10.25.761711. DOI checked on Crossref.
- How read: bioRxiv full text through the browser (all Results, Figure 2 to 5 legends, Methods); Figure 2M read off the full-size image.
- Output: St18 axons stay in CA3 of both hemispheres, densely in stratum oriens of distal CA3 on the contralateral side and in stratum radiatum in ipsilateral ventral CA3, with little CA1. Light-evoked EPSCs onto CA3 pyramidal cells 61.38 ± 12.39 pA (n = 20) against 5.03 ± 1.58 pA onto CA1 cells (n = 15). The recorded CA3 targets are not typed, so no rate or EPSP by target type.
- Shares: St18 cells are 8.24 ± 0.76% of glutamatergic cells in dorsal and 13.95 ± 1.91% in ventral CA3; 2.76% in CA3c against 10 to 11% in CA3a and CA3b.
- Morphology (Figure 2M, N): shorter basal and apical dendrites and fewer basal branch intersections in St18 cells (n = 9) than thorny cells (n = 15).
- In vivo (Results, under light isoflurane anaesthesia): 11 of 12 optotagged St18 units fired more around spontaneous ripples, with firing rising before the sharp-wave peak. No theta or behaviour firing is reported.
- Grade: C for dendritic length (read off a plot, slice-truncated fills), B for projection pattern, not a source for rates by type.

### Sammons RP, and colleagues (2024)
Structure and function of the hippocampal CA3 module. Proc Natl Acad Sci USA 121:e2312281120. doi 10.1073/pnas.2312281120, PMC10861929. DOI checked on Crossref.
- How read: full text XML from Europe PMC (Results, Figure 1 and 2 legends, Methods).
- EM (Figure 1D): seven presynaptic pyramidal axons traced in a P31 mouse volume; connection probability "11.2 % ± 2.7 % within 50 μm of the presynaptic soma that dropped within 250 μm to 5.5 % ± 1.9 %". Paired recordings: 103 of 1,172 tested (8.8%). Postsynaptic cells are not typed in either.
- Grade: B for the distance fall-off of untyped connectivity; not a source by type.

### Checked, nothing by type
- Li M, and colleagues (2024), J Neurosci 44:e0370242024, doi 10.1523/JNEUROSCI.0370-24.2024, PMC11326861, DOI checked on Crossref. Full text on PubMed Central through the browser: only regular-spiking thorny cells were included.
- Kong E, and colleagues (2026), Neuron, doi 10.1016/j.neuron.2026.06.010, PMC13777066, DOI checked on Crossref. Full text on PubMed Central through the browser: calcium imaging of spatial coding by deep and superficial sublayer in distal CA3; connectivity appears only as a model parameter.
- Vargas-Barroso V, and colleagues (2026), Nat Commun, doi 10.1038/s41467-026-71914-x, PMC13287488, DOI checked on Crossref. Full text from Europe PMC: deep cells were avoided to exclude athorny cells.
- Daaboul D, and colleagues (2026), bioRxiv, doi 10.64898/2026.11.03.763963, DOI checked on Crossref. Read for `ca3_inhibition_by_type.md`: spontaneous excitation rises in deep cells after St18 loss; no connection rates by type.

### Abstract only
- Kveim VA, and colleagues (2024). Divergent recruitment of developmentally defined neuronal ensembles supports memory dynamics. Science, doi 10.1126/science.adk0997, DOI checked on Crossref. No open full text found. Layous cites it for depth-dependent connectivity in mouse; the abstract reports memory traces in early- and late-born cells and no connection rates. Grade C at best, not used.
- Hunt DL, and colleagues (2018), Nat Neurosci 21:985-995, doi 10.1038/s41593-018-0172-7, DOI checked on Crossref. Abstract only (see `ca3_inhibition_by_type.md`); no connection rates.

## 4. Still unknown

- Pyramidal-to-pyramidal synapses by pre- and postsynaptic type in the Zheng connectome. The volume holds 1,815 typed pyramidal cells; counting their recurrent synapses by type would give in-degree by type over distances up to about 1 mm, which no slice study reaches.
- Thorny-cell output onto each type beyond about 100 µm. Morse-Mora measured only deep-cell output at long range. Without it, A→A / T→T over the whole network cannot be assembled.
- Long-range rates as connection probabilities. The Morse-Mora result is a population EPSP ratio per postsynaptic cell, not a rate per pair.
- Recurrent spine or synapse counts per cell by type. Dendritic length (0.56 to 0.65) is a proxy; spine density by type is not reported in any source read.
- Whether athorny cells' lower spontaneous excitation (0.29) comes from fewer recurrent inputs, fewer mossy inputs or inputs below detection. No source splits it.
- Warm, adult and in vivo values. Watson and Morse-Mora recorded at 21 °C, Layous imaged at 23 to 26 °C; only Sammons was near body temperature.
