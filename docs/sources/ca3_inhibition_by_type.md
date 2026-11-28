# How much feedback inhibition athorny CA3 pyramidal cells receive compared with thorny cells

The model has two CA3 pyramidal cell types and one pooled feedback inhibition, and each athorny cell receives s times the inhibition a thorny cell receives. The F5 chain (`docs/f5_binding_chain.md`, addition of 2026-11-28) shows that thorny memory cells win recall from silence only if s is at least about 3.75, the ratio of recorded athorny-to-athorny over athorny-to-thorny connection rates (15% over 4%). No recording read here gives s at or above 3.75. The two functional measurements by type both put athorny inhibition at or below thorny inhibition. Spontaneous inhibitory currents arrive at almost the same rate in both types (deep over superficial 2.0 / 2.2 = 0.91; Watson and colleagues 2025). Inhibition recruited by activating deep cells is about half as large onto deep cells as onto superficial cells (−1.3 against −2.5 mV, ratio 0.52; Morse-Mora and colleagues 2026). Electron microscopy gives athorny cells more inhibitory synapses per cell than thorny cells, 1.83 times for perisomatic axons and 2.08 for all large axons (Zheng and colleagues 2026), and only the four dendrite-targeting axons give a ratio above 3.75 (13.2), from 7% of the synapses counted. Against the need of 3.75, the functional recordings fall short by a factor of 4.1 to 7.2, and the anatomy by a factor of 1.8 to 2.0. Recordings also show that each type is inhibited by its own set of interneurons, so a single pool scaled by s is a simplification of the recorded wiring.

Terms. Thorny cells are CA3 pyramidal cells with thorny excrescences, the large postsynaptic sites of mossy fibre input from the dentate gyrus; they fire regularly and lie superficially in the pyramidal layer. Athorny cells lack thorny excrescences, burst at the onset of firing and lie deeper (Hunt and colleagues 2018). Other papers call the same population deep cells, bursting cells, sparsely thorny cells (Zheng and colleagues 2026, who allow a few excrescences) or St18+ cells (after a transcription factor that marks them). Deep and superficial PNs (pyramidal neurons) in Watson and colleagues are sorted by soma depth and burst firing; their deep class includes athorny cells. A spontaneous postsynaptic current (sPSC) is a synaptic current recorded without stimulation; the GABAzine-sensitive part is the inhibitory share (sIPSC), since GABAzine blocks GABA-A receptors. A disynaptic or feedforward IPSP is inhibition that a stimulated excitatory population evokes through interneurons it excites. Perisomatic interneurons (basket and axo-axonic cells) contact the soma and axon initial segment; dendrite-targeting interneurons contact dendrites. I/E ratio is inhibitory over excitatory current in one cell. "Per unit of CA3 output" means inhibition onto each type for the same amount of pyramidal firing; only Morse-Mora and colleagues hold the stimulus fixed (the same light pulses, two cells recorded at once).

CA1 deep and superficial data are not counted below; none was read for this note.

## 1. Values

Ratio is athorny (deep, St18+, sparsely thorny) over thorny (superficial, St18−).

| Quantity | Athorny | Thorny | Ratio | Denominator | Preparation | Where | Grade |
|---|---|---|---|---|---|---|---|
| GABAzine-sensitive sPSC rate | 2.0 Hz | 2.2 Hz | **0.91** | per cell, spontaneous, no stimulus | Mouse slices, P20 to 30 (median P23), 21 °C, held at −70 mV | Watson 2025, Results and Figure 5A (journal); Figure 4A (preprint) | B |
| Inhibition recruited by deep-cell output, mean | −1.3 mV | −2.5 mV | **0.52** | per cell, same light stimulus, pairs recorded together | Mouse slices, St18-Cre, about P34 to 44, 21 °C, current clamp at rest | Morse-Mora 2026, Results and Figure 4g legend | B |
| Same, median (IQR) | −0.9 (−2.9, 0.1) mV | −1.1 (−5.9, −0.3) mV | 0.82 | n = 19 pairs, p = 0.0017 | Same | Figure 4g legend | B |
| GABA-B part of the same response, median | −0.4 mV | −0.1 mV | not computed (medians near 0) | n = 18 pairs, p = 0.42 | Same | Figure 4g legend | B |
| Perisomatic inhibitory synapses per cell | 7,862 / 0.24 | 13,616 / 0.76 | **1.83** (4.23 at a 12% share, 1.12 at 34%) | per postsynaptic cell, 37 axons with 200 or more synapses | Mouse, electron microscopy, one animal | Zheng 2026, Figure 6a, read off the figure for `docs/e10_sources.md` | C |
| Dendrite-targeting inhibitory synapses per cell | 1,302 / 0.24 | 312 / 0.76 | **13.2** (30.6 at 12%, 8.1 at 34%) | per cell, 4 axons | Same | Same | C |
| All large inhibitory axons, synapses per cell | 9,164 / 0.24 | 13,928 / 0.76 | **2.08** (4.83 at 12%, 1.28 at 34%) | per cell, 41 axons | Same | Same | C |
| Shared (coincident) sPSCs within and across types | deep-deep 5.92 ± 0.69% | sup-sup 3.38 ± 0.69% | across types 0.62 ± 0.15% | share of events within ±0.5 ms in a recorded pair | Mouse slices, 21 °C | Watson 2025, Figure 5B (journal); Figure 4B (preprint) | B for separate interneuron sets |
| Interneurons excited by deep-cell output | 19 of 20 excited, 16 of 20 fired | not tested | none | per interneuron sampled | Mouse slices, St18-Cre with ChR2, 31 to 32 °C | Cui 2026, Results, Figure 4F | B for recruitment |
| I/E ratio in CA3 pyramidal cells, deep-cell output | not split by type | not split by type | none | per cell, n = 6 | Same | Cui 2026, Results, Figure 4J | B for size; no ratio by type |
| Inhibition each type receives in vivo | none found | none found | none | | | | |

Arithmetic for the ratios:
- Watson: 2.0 / 2.2 = 0.91. The blocked rates are differences of group means: superficial 5.37 − 3.20 = 2.17 Hz, deep 2.96 − 0.94 = 2.02 Hz (preprint legend), the 2.2 and 2.0 Hz the authors state.
- Morse-Mora: 1.3 / 2.5 = 0.52 (means), 0.9 / 1.1 = 0.82 (medians). Deep cells have higher input resistance, 261 against 240 MΩ (Watson 2025, Figure 4H), so the same conductance gives deep cells a larger potential. Taking equal driving force, which is not measured, the conductance ratio would be about 0.52 × 240 / 261 = 0.48.
- Zheng: synapses onto each type divided by that type's share of pyramidal cells, (S / a) / (T / (1 − a)), with a = 0.24 (Zheng's share in 636 cells) and the declared ends 0.12 and 0.34 used in the model. Dendrite-targeting synapses are (312 + 1,302) / (13,928 + 9,164) = 7% of the synapses counted.
- Against the need: 3.75 / 0.91 = 4.1 and 3.75 / 0.52 = 7.2; 3.75 / 2.08 = 1.8 and 3.75 / 1.83 = 2.0.

## 2. Sources read

### Watson JF, Vargas-Barroso V, Jonas P (2025)
Cell-specific wiring routes information flow through hippocampal CA3. Cell Rep 44:116080. doi 10.1016/j.celrep.2025.116080. DOI checked on Crossref. Preprint doi 10.1101/2024.06.24.600436, checked on Crossref.
- How read: journal full text on cell.com through the browser (open access); preprint full text on bioRxiv. The numbers below appear in both.
- Preparation (STAR Methods): mice "at postnatal (P) day 20–30 (median age: P23)"; "All experiments were performed at 21°C (range: 20°C–22°C)"; "All voltage-clamp recordings were performed with a holding potential of −70 mV". Pipette solution 135 mM K gluconate and 20 mM KCl, so GABA-A currents are inward at −70 mV (chloride reversal about −43 mV, our arithmetic from the stated solutions). Mostly mid-ventral hippocampus.
- Spontaneous inhibition (Results): "GABAzine application (10 μM) blocked a similar frequency of events between subclasses (superficial: 2.2 Hz, deep: 2.0 Hz)". Total sPSCs 5.37 ± 0.52 Hz (n = 26) against 2.96 ± 0.39 Hz (n = 16); sEPSCs after GABAzine 3.20 ± 0.48 (n = 21) against 0.94 ± 0.17 Hz (n = 16). The journal adds: "Recording noise was no different between subclasses".
- Authors' reading (Results): inhibitory input levels are similar between subclasses, while deep cells receive much less spontaneous excitation.
- Separate interneurons (Results, Figure 5B): coincident sPSCs within ±0.5 ms were 3.4 ± 0.7% of events in superficial pairs and 5.9 ± 0.7% in deep pairs, against 0.6 ± 0.2% across types; GABAzine "substantially reduced" them. The journal adds that the μ-opioid agonist DAMGO, but not the cannabinoid agonist WIN 55212-2, reduced correlated events, and that PV and CB1 receptor staining showed "a tendency for lower CB1R than PV innervation of deep CA3 somata", values in Figure S5 only.
- Amplitudes of sIPSCs by type: not reported in the text.
- Value: sIPSC rate ratio 0.91 per cell.
- Grade B. A direct recording of inhibitory input to each CA3 type with adequate n, but rate only (no amplitude or charge), spontaneous slice activity rather than inhibition per unit of CA3 output, room temperature and juvenile mice, and the blocked rate is a difference between partly different cell groups.

### Morse-Mora RJ, Ben-Simon Y, Arcot Jayaram S, Rössler K, Jonas P, Watson JF (2026)
Hippocampal CA3 forms a two-layer network of molecularly distinct cell types in mice and humans. bioRxiv preprint, not peer reviewed. doi 10.64898/2026.07.04.736487, Europe PMC PPR1276274. DOI checked on Crossref.
- How read: full text XML from Europe PMC (Results, Figure 4 legend, Methods, Discussion).
- Preparation (Methods): St18-Cre:Ai9 mice "aged P24–25" injected with a Cre-dependent ChIEF virus in left dorsal CA3, slices "10–19 days after injection" (so about P34 to 44); horizontal slices of mid-ventral hippocampus; "All recordings were performed at RT (21°C, range: 20–22°C)". Light: "1 ms blue-light stimulation in 5 pulse 20 Hz trains", intensity set "to elicit 2–5 mV initial responses". Current clamp "without current injection". GABAzine-sensitive response measured as the change in the third PSP peak.
- Excitation equal (Figure 4g legend): EPSP 2.8 mV (1.5, 3.2) superficial against 2.7 mV (1.5, 3.6) deep, n = 18 pairs, 3 mice, p = 0.77.
- Inhibition (Results): "GABAzine-sensitive feedforward inhibition was approximately twice the magnitude onto superficial St18− PNs compared to deep St18+ PNs (mean: sup, −2.5 mV; deep, −1.3 mV)". Legend: medians −1.1 mV (−5.9, −0.3) against −0.9 mV (−2.9, 0.1), n = 19 pairs, p = 0.0017.
- Discussion: deep and superficial subnetworks "receive independent perisomatic inhibition".
- Human cells (Figure 6d legend): sPSC rate 12.0 Hz (7.0, 22.0) in superficial (n = 14) against 4.5 Hz (2.4, 8.9) in deep cells (n = 5). These are mixed excitatory and inhibitory events and are not split, so they give no inhibition ratio.
- Value: inhibition recruited by athorny output, onto athorny over onto thorny cells, 0.52 (means) or 0.82 (medians).
- Grade B. The only measurement found with the same stimulus onto both types and paired cells, so it is the closest to inhibition per unit of CA3 output. It covers only output from deep cells, in voltage not conductance, at room temperature, from a preprint. Superficial-cell output was not tested, so the ratio for inhibition recruited by thorny output is unmeasured.

### Zheng Z, Park C, Hammerschmith EW, Lu R, and colleagues (2026)
Hippocampal CA3 connectomics reveals a gradient of mossy fiber inputs and selective feedforward inhibition onto pyramidal cells. Nat Neurosci 29:2311-2323. doi 10.1038/s41593-026-02388-9, PMC13533834. DOI checked on Crossref.
- How read: full text XML from Europe PMC (Results, Figure 6 legend, Methods, Discussion). The synapse counts come from Figure 6a as read off for `docs/e10_sources.md`; the figure was not reread here.
- Selection (Results): "we further selected axons with 200 or more output synapses onto pyramidal cells with known subtypes. We found that many inhibitory cells preferentially target either sparsely thorny cells or thorny cells". The volume holds 229 inhibitory cells; 41 axons pass this selection.
- Dendritic inhibition (Figure 6 legend): "Inhibitory axons are classified as perisomatic-targeting or dendritic-targeting". Results: "A majority of subtype-specific inhibitory axons are found to be perisomatic". So dendritic inhibition is counted, but only for 4 large axons.
- Postsynaptic set (Methods): for Figure 6a, "754 pyramidal cells" with somata in the volume, classified by mossy input, nucleus size and shape. The share of sparsely thorny cells within these 754 is not in the text, so the per-cell ratios use the 24% share from 636 cells.
- Drive of the interneurons (Discussion): "inhibitory cells presynaptic to sparsely thorny cells are not driven by MF axons", and the authors suggest that sparsely thorny cells are "controlled by internally driven inhibition from recurrent input". This is an inference from absent mossy input, not a measurement of recurrent drive.
- Values: perisomatic 1.83, dendritic 13.2, all 41 axons 2.08 per cell.
- Grade C. Synapse counts from one animal, read off a plot, from a selected minority of axons, and a count is not a strength. A for the qualitative finding that separate interneurons target each type.

### Cui W, Li H, Guo W, Wang DY, Bai EJ, Jiang Y, Sun Q (2026)
A molecularly defined recurrent CA3 circuit regulates network dynamics and spatial working memory. bioRxiv preprint, not peer reviewed. doi 10.64898/2026.10.25.761711. DOI checked on Crossref.
- How read: bioRxiv full text through the browser (Results on Figures 3 to 5, Figure 4 legend, Methods on slice recordings).
- Preparation (Methods): transverse slices, "Electrophysiological recordings were performed at 31–32°C"; K-gluconate pipettes, cesium-based pipettes for I/E; 2 ms light pulses at 470 nm. Animal age for slice work was not found in the sections read.
- Recruitment (Results): light stimulation of St18 axons "elicited excitatory responses in 95% of randomly sampled CA3 interneurons (19/20 cells), and 80% of interneurons (16/20 cells) reached action potential threshold". Light-evoked EPSCs were larger in interneurons (n = 16) than in pyramidal cells (n = 14); values in Figure 4C only. In pyramidal cells the light-evoked EPSC was 61.38 ± 12.39 pA (n = 20).
- Inhibition onto pyramidal cells (Results): "an inhibition-to-excitation ratio of 5.53 ± 0.80 (n = 6 cells)", abolished by DNQX and APV, so disynaptic. The recorded CA3 pyramidal cells are not typed as thorny or St18+ in the text read.
- In vivo (Results): under light isoflurane anaesthesia, "Eleven of 12 optotagged St18 neurons showed a marked increase in firing around spontaneous ripple events". No measure of the inhibition they receive.
- Value: no ratio by target type. Athorny output recruits interneurons strongly and gives target pyramidal cells about 5.5 times as much inhibitory as excitatory current.
- Grade B for recruitment (warm slices, direct), C as evidence on s, since the targets are not typed.

### Sammons RP, Masserini S, Moreno Velasquez L, Metodieva VD, and colleagues (2025)
Sub-type specific connectivity between CA3 pyramidal neurons may underlie their sequential activation during sharp waves. eLife 13:RP98653. doi 10.7554/eLife.98653, PMC12356639 (preprint 10.1101/2024.04.16.589773, the "Sammons 2024" of the F5 chain). DOI checked on Crossref.
- How read: full text XML from Europe PMC (Results, model Methods, Discussion, reviews).
- Rates (Results): athorny to athorny 15%, thorny to athorny 11%, thorny to thorny 8%, athorny to thorny 4%; mice P25 and older, recorded at 32 to 34 °C.
- Inhibition (Results): "Although the actual values of the inhibitory connectivities are unknown", and in their model basket cells suppress thorny cells best "when they primarily target T". No inhibitory recording by type.
- Grade: not a source for s. Its model's inhibitory weights were chosen, not measured.

### Daaboul D, Vandensteen J, and colleagues, de Wit J (2026)
A subtype-specific gene regulatory program controls differential circuit integration of deep CA3 pyramidal neurons. bioRxiv preprint. doi 10.64898/2026.11.03.763963. DOI checked on Crossref.
- How read: bioRxiv full text through the browser, searched for inhibition and spontaneous currents.
- Content: sEPSC frequency rises in deep cells after St18 loss; no sIPSC or evoked inhibition by type. Deep cells express more Gabrg3, Kirrel3 and Cdh13, genes the authors link to inhibitory wiring, an untested suggestion.
- Grade: not a source for s.

### Checked, no inhibition by type
- Linaro D, Levy MJ, Hunt DL (2022), PLoS Comput Biol 18:e1010071, doi 10.1371/journal.pcbi.1010071, PMC9089861, DOI checked on Crossref. Full text from Europe PMC: single-cell models; no synaptic inhibition measured.
- Raus Balind S, and colleagues (2019), Nat Commun 10:1859, doi 10.1038/s41467-019-09767-w, PMC6478939, DOI checked on Crossref. Full text from Europe PMC: GABA blockers did not change burst rate; no inhibition by cell type.
- Kis N, and colleagues (2024), Proc Natl Acad Sci USA 121:e2321501121, doi 10.1073/pnas.2321501121, PMC11572977, DOI checked on Crossref. Full text from Europe PMC: no inhibition by cell type.
- Rauš Balind S, and colleagues (2026), Sci Adv 12:eaec6015, doi 10.1126/sciadv.aec6015, PMC13475495, DOI checked on Crossref. Full text from Europe PMC: no inhibition by cell type.
- Marissal T, and colleagues (2012), Nat Commun 3:1316, doi 10.1038/ncomms2318, PMC3535425, DOI checked on Crossref. Full text from Europe PMC: early-born CA3 cells trigger network bursts with GABA-A receptors blocked, in slices up to P45; no inhibition by type.
- Layous R, and colleagues (2025), J Neurosci 45:e0102252025, doi 10.1523/JNEUROSCI.0102-25.2025, PMC12410047, DOI checked on Crossref. Full text from Europe PMC: pyramidal to interneuron EPSPs recorded, but presynaptic cells not sorted by type.
- Schlingloff D, Freund TF, Hangya B, Gulyás A (2025), J Neurosci 45:e0500252025, doi 10.1523/JNEUROSCI.0500-25.2025, PMC12614044, DOI checked on Crossref. Full text from Europe PMC: deep cells burst before epileptic fast ripples in slices; inhibitory currents not compared by type.
- Huszár R, and colleagues (2026), Neuron, doi 10.1016/j.neuron.2026.07.023, PMC13573635, DOI checked on Crossref. Full text from PubMed Central: in vivo pyramidal to interneuron connections for cells born on embryonic day 14.5; 47.5% of CA3 interneurons received input from that cohort. Cells are grouped by birthdate, not by deep or superficial type, so no value here.
- Jézéquel J, and colleagues (2025), Nat Commun 16:4481, doi 10.1038/s41467-025-59635-z, PMC12078473, DOI checked on Crossref. Full text from Europe PMC: perisomatic inhibition onto pyramidal subtypes in neocortex only; no CA3.

### Abstract only
- Hunt DL, Linaro D, Si B, Romani S, Spruston N (2018). A novel pyramidal cell type promotes sharp-wave synchronization in the hippocampus. Nat Neurosci 21:985-995. doi 10.1038/s41593-018-0172-7, DOI checked on Crossref. No open full text found (no PMC copy). The abstract reports cell-type-specific firing during sharp waves in vivo and a key role for athorny bursting in starting them; it gives no inhibition by type. Grade C.

### Read for other files, not reread here
- Hájos N, and colleagues (2013), J Neurosci 33:11677-11691, doi 10.1523/JNEUROSCI.5729-12.2013, PMC3724544, DOI checked on Crossref. Its sharp-wave inhibitory conductances (`ca3_inhibition_circuit.md`, `ca3_event_sparsity.md`) compare firing against silent pyramidal cells, not cell types. Europe PMC did not serve the text on this pass.

## 3. Still unknown

- Unitary IPSC size (amplitude, charge or conductance) from any identified interneuron onto athorny against thorny cells. No paired recording was found.
- sIPSC amplitude or charge by type. Watson and colleagues give only rates.
- Inhibition recruited by thorny-cell output onto each type. Morse-Mora and colleagues stimulated only deep cells. Without it, inhibition per unit of total CA3 output cannot be assembled.
- Pyramidal to interneuron connection rate or EPSP size by presynaptic type. Cui and colleagues show deep-cell output recruits nearly every sampled interneuron, but no study compares it with thorny output under the same conditions.
- Which interneuron types prefer which pyramidal type in CA3. Watson and colleagues point to μ-opioid-sensitive interneurons (a group that includes PV basket cells) and see a tendency for less CB1 receptor innervation of deep somata, values in a supplementary figure only. Axo-axonic, O-LM and bistratified targeting by type is unmeasured.
- Total inhibitory synapses per cell by type, all axons included, and the athorny share within Zheng and colleagues' 754 analysed cells. Both would come from the public connectome tables.
- Any in vivo measure of inhibition received by each type during theta or sharp waves. In vivo firing by type exists (Hunt 2018 abstract, Cui 2026 under anaesthesia), but not inhibition.
- Warm-slice values. Both functional ratios were recorded at 21 °C.

## Addition, 2026-11-28: where deep cells' missing excitation comes from (Watson 2025, journal full text reread)

- The sEPSCs are not split by source: no mossy fibre block, no comparison of large and small events. So the 0.29 ratio (0.9 against 3.2 Hz) cannot be assigned to mossy input or to recurrent input from this paper.
- The authors' reading (Results): deep cells "receive substantially lower levels of spontaneous excitatory input or receive weaker input that falls below the level of recording noise", which they tie to deep cells' more limited dendritic branching. Their deep class includes sparsely thorny cells with some mossy input.
- Their own connection counts (local pairs, slices): superficial to superficial 58 of 1,592 (3.6%), superficial to deep 17 of 561 (3.0%), deep to deep 9 of 400 (2.25%), deep to superficial 1 of 561 (0.18%). At their estimated deep share of 10% to 20% (15% gives 2.89% onto a deep cell against 3.09% onto a superficial cell; our arithmetic), a deep cell receives about as many recurrent connections as a superficial cell, not more. Sammons 2024 gives athorny cells 1.7 times more at a 24% share. Unitary strength is equal across types (EPSC potency, success rate, latency), and EPSP over EPSC is larger onto deep cells (input resistance 261 against 240 MΩ). Deep cells' axons branch less than superficial cells' axons.
- Grade B: direct and adequate n, but local pairs in slices (connectivity about 1.7 times higher in the intact brain, by the authors' estimate), 21 °C, juvenile mice.
