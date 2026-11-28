# Share of CA3 cells whose recurrent inputs are strengthened in one brief experience: recorded values

The CA3 model stores a pattern by strengthening recurrent synapses (CA3 to CA3, also called associational/commissural or A/C) among the cells active together. A synthetic test of CA3 (`results/e79.md`) found that a stored pattern keeps only those cells in which nearly every input from the rest of the pattern was strengthened. Whole patterns therefore need about 0.7 of the cells active in one brief new experience (seconds to a few minutes, one exposure) to be strengthened that way. The model's rule now gives full strengthening only to cells with a dendritic plateau potential, 0.30 of stored cells, and a share of 0.08 to 0.16 of eligible inputs to the rest. This file collects recorded values for that share by three routes and asks whether binding is complete after one exposure or builds over minutes.

Terms used below. A plateau potential is a dendritic depolarisation of about 40 mV lasting hundreds of milliseconds; it makes the cell fire a burst. Behavioural timescale synaptic plasticity (BTSP) is the change a plateau causes in inputs active seconds before or after it; in CA3 the window is about 10 s on each side (Li and colleagues, quoted in `one_shot_completion.md`). Long-term potentiation (LTP) is a lasting rise in synaptic strength, given as percent of baseline. Mossy fibres (MF) are axons of dentate granule cells (GCs) onto CA3. A burst is two or more spikes a few milliseconds apart; a superburst (SB) is a burst of bursts. A sharp-wave ripple (SWR) is a burst of synchronous firing lasting tens of milliseconds, during which cells active in a recent experience fire again in compressed order; this is replay or reactivation. Arc is a gene whose transcription marks a cell that was active, with plasticity signalling, in the last few minutes.

Already collected and not repeated here: Miyashita 2009 (Arc), Wagatsuma 2018, Kobayashi and Poo 2004, Brandalise 2014 and 2016, Mishra 2016 and Dong 2021 in `ca3_one_exposure_binding.md`; plateau sizes in `plateau_potentiation.md`; plateau counts (Li 2024, Balind 2026, Madar preprint) in `results/source_data/plateau_rates.md`; Debanne 1998, Cheng and Frank 2008, Silva 2015 and Jadhav 2012 in `one_shot_completion.md`; SWR participation per cell in `ca3_event_sparsity.md`; ageing in CA3 (Wilson 2005) in `dg_loss_ca3.md`.

## Answer

No study measures the quantity directly: the share of CA3 cells active in one brief experience whose recurrent inputs from the other active cells are nearly all strengthened. Each route gives a nearest value, and none reaches 0.7 on recorded numbers alone.

| Route | Best value | Against 0.7 | Grade |
|---|---|---|---|
| 1. Plateaus or BTSP in CA3 in vivo | 0.05 to 0.09 of cells joining a pattern per experience (ledger 7.7). Computed from a model fit of 0.17% BTSP events per spike in a novel environment: 1 − (1 − 0.0017)^6 = 0.010 per cell at 6 spikes; 0.7 needs about 710 spikes, which is 100 to 140 s of in-field firing at 5.1 to 7.1 Hz | 8 to 14 times short per experience; reachable only over many minutes of in-field firing | B for the share, C for the per-spike arithmetic (fitted value, mice; rates from rats) |
| 2. Mossy-driven bursts | Per cell, not per population. Ten paired MF and recurrent bursts at 5 Hz (2 s) plus five more recurrent bursts raised recurrent EPSPs to 173 ± 17% with 14.8 ± 1.5 spikes (Hunt 2013). Read as in the model (percent per spike as a share of a 78% full gain), that is 4.9% per spike, 0.38 at 6 spikes and 0.94 at 14.8 spikes; 0.7 needs about 11 spikes, 1.6 to 2.2 s of in-field firing. With Kobayashi and Poo's 2.13% per spike, 0.7 needs about 26 spikes, 3.6 to 5.0 s | A cell that gets about 11 to 26 spikes with mossy drive inside a few seconds reaches 0.7 of its stimulated inputs on this reading. What share of active cells gets such a train in vivo is unmeasured | C (slices from rats 17 to 30 days old at 25 °C, bulk stimulation, per-spike reading untested) |
| 3. Replay after one experience | No CA3 to CA3 value. In slices, 5 min of recorded post-run reactivation trains with SWR input potentiated CA3 to CA1 synapses 2.19 ± 0.47 and 2.42 ± 0.79 fold; 3 of 4 tested place-cell pairs potentiated (Sadowski 2016). The first 1 min of a novel experience was enough to give reactivation in later sleep (Giri 2019) | 3 of 4 is 0.75, but for CA3 to CA1 pairs chosen as representative, not for CA3 recurrent inputs | C for the share, B for each measurement |

What the routes say together. The plateau route gives full strengthening to too few cells per experience. Mossy-driven bursts give near-full potentiation per cell after about 11 to 26 spikes within seconds, on an untested reading of compound LTP as a share of synapses. Replay repeats co-activation for hours after a novel experience, and replayed patterns potentiate synapses onto CA1 in slices, but no study measured recurrent CA3 synapses after replay. So the recorded parts allow a fast first pass during the experience followed by completion in the minutes and hours after it; no study counts the share bound at the end.

Lesions, inactivation and drugs. Deleting NMDA receptors from CA3 pyramidal cells impairs learning a new platform location from one trial (savings between trial 1 and trial 2 shorter, p < 0.04) while recall of familiar locations is normal; in the same mice CA1 place fields stay broad through 15 min of a novel track and become normal by the next day (Nakazawa 2003). Deleting them from only 10 to 30% of dorsal CA3 blocked new paired-associate learning over 5 days, and the authors infer that learning needs over 70% of CA3 cells with their NMDA receptors (Rajji 2006). Cutting SWRs short during learning left behaviour unchanged but made 45% of silenced CA1 place cells shift their fields against 30% of controls (Roux 2017). Blocking CA3 output after training impaired consolidation of contextual fear over weeks and lowered CA1 ripple frequency (Nakashiba 2009). In aged rats, CA3 reuses the familiar map in a new room (`dg_loss_ca3.md`, Wilson 2005).

Complete after one exposure, or building over minutes. Both, by stage. Arc in CA3 reaches its full ensemble after one lap (Miyashita 2009), and in control mice CA1 place fields are sharp within the first 3 min on a novel track (Nakazawa 2003). Against completeness: only 9% of CA3 place fields form on the first lap (Dong 2021); fields need SWRs during learning to stay put (Roux 2017); and reactivation of a novel experience continues for 2 to 7 h (Giri 2019). Without CA3 NMDA receptors a representation still forms, but only by the next day (Nakazawa 2003).

## Papers read in full

### Nakazawa K, Sun LD, Quirk MC, Rondi-Reig L, Wilson MA, Tonegawa S (2003)
Hippocampal CA3 NMDA receptors are crucial for memory acquisition of one-time experience. Neuron 38:305-315. doi 10.1016/S0896-6273(03)00165-X. DOI checked on Crossref.
- How read: full text on the publisher's open archive through the browser (Abstract, Introduction, Results, Discussion, Experimental Procedures). Figure values were not read; the text gives few numbers.
- Behaviour (Abstract): "mice with NMDA receptor (NR) deletion restricted to CA3 pyramidal cells in adulthood are impaired in rapidly acquiring the memory of novel hidden platform locations in a delayed matching-to-place version of the Morris water maze task but are normal when tested with previously experienced platform locations."
- One trial (Results): "on each day, four trials were given with an intertrial interval of 5 min", and in the test block "the mutants' mean savings between trials 1 and 2 was significantly shorter than the controls' (t test, p < 0.04)." Familiar-location group: "n = 15 and 13 for mutant and control animals".
- Time course in controls (Discussion): "our data shown in Figures 2G and 2H confirmed a rapid formation of high spatial tuning place cells upon entry of control animals into the novel track, which prevented our capturing their earlier state." Tuning was measured in 3 min bins.
- Time course in mutants (Results): "there were no significant changes in either of these two spatial tuning parameters within the day N or day N+1 recording session", with the change falling between sessions, and "these mice are capable of forming memory representations of novel experiences, although they are impaired in doing so rapidly." Open field: "the mutants' place field sizes were significantly greater on day 1, became compact on day 2".
- Sample (Results): 22 and 29 CA1 cells on the novel track (mutant and control); five mice per genotype on the tracks.
- Value: no share. Fast one-exposure storage needs NMDA receptors in CA3 pyramidal cells; without them, a representation forms over about a day.
- Grade A for the requirement (genetic deletion confined to CA3 pyramidal cells, adult mice, behaviour and recordings agree); C as a number for the share, since none is given. Recordings are from CA1.

### Rajji T, Chapman D, Eichenbaum H, Greene R (2006)
The role of CA3 hippocampal NMDA receptors in paired associate learning. J Neurosci 26:908-915. doi 10.1523/JNEUROSCI.4194-05.2006, PMC6675363. DOI checked on Crossref.
- How read: full text in PubMed Central through the browser.
- Extent of deletion (Methods): "This has limited AAV–Cre expression to 10–30% of total CA3 in dorsal hippocampus and avoided the spread to either the CA1 field or the dentate". Results: "Quantitative densitometry showed a 85–100% loss of message (average, ∼92% loss for all AAV–Cre injections)". LTP at recurrent synapses was lost in the injected region.
- Effect (Abstract): "Deletion of CA3 NR1 genes in <30% of the dorsal hippocampus was sufficient to disrupt new learning". Groups: "AAV–Cre group, n = 7; AAV–LacZ group, n = 6"; eight trials a day for 5 days. With extended training: "AAV–Cre mice group did eventually show significant learning, but only after 10 d of training".
- Authors' inference (Discussion): "Because only 10–30% of the dorsal hippocampal CA3 NMDARs were affected, this kind of learning requires >70% of CA3 neurons and their NMDARs." Results: "learning paired associations between novel contexts and cues required at least 70–90% of CA3 NMDA receptors."
- Value: plasticity-competent share needed for new learning, at least 0.7 to 0.9 of dorsal CA3 (authors' inference).
- Grade B for the lesion result (mice, gene deletion with measured extent, small groups); C for the 0.7 inference, because learning took days, the task is not one exposure, and the authors note that the deletion also changes interneuron drive across CA3.

### Hunt DL, Puente N, Grandes P, Castillo PE (2013)
Bidirectional NMDA receptor plasticity controls CA3 output and heterosynaptic metaplasticity. Nat Neurosci 16:1049-1059. doi 10.1038/nn.3461, PMC3740388 (author manuscript). DOI checked on Crossref.
- How read: full text from Europe PMC (Results, figure legends, Methods). Supplementary figures not read.
- Protocol (Results): "A tetanus consisting of 10 paired bursts (5 pulses, 100 Hz, delivered at 5 Hz) was then applied simultaneously to the MF and AC pathways, calibrated such that each pathway alone was subthreshold for AP firing, but together became suprathreshold, followed by an additional 5 unpaired bursts of AC stimulation".
- Size (Figure 7d legend): "MF–on 127 ± 9 % of baseline vs. MF–off 173 ± 17 % of baseline; p = 0.0017". MF-off is the condition with mossy NMDA receptors spared.
- Spikes during the protocol (Results): "MF–off 14.8 ± 1.5 spikes, n = 10".
- Mossy bursts drive CA3 bursts (Results): bursts of "5 stimuli, 50 Hz, repeated every 30 s" "typically elicited 2–3 spikes/burst".
- Preparation (Methods): "Wistar and Long Evans rats (17–30 days old"; "experiments were performed at 25.0°C ± 0.1°C (unless stated differently)".
- Value and arithmetic (ours): (173 − 100)/14.8 = 4.9% per postsynaptic spike, against 1.02% and 2.13% in Kobayashi and Poo. Read as a share of a 78% full gain: 0.38 at 6 spikes, 0.94 at 14.8 spikes, 0.7 at about 11 spikes. The 10 paired bursts take 2 s; the timing of the 5 unpaired bursts was not read.
- Grade B for the LTP value (CA3 recurrent synapses, mossy drive at a theta-like 5 Hz); C for the per-spike reading, which assumes LTP grows in proportion to spikes and that a compound EPSP rise is a share of synapses switched. Juvenile rats, room temperature, n not printed beside the LTP value.

### Pernía-Andrade AJ, Jonas P (2014)
Theta-gamma-modulated synaptic currents in hippocampal granule cells in vivo define a mechanism for network oscillations. Neuron 81:140-152. doi 10.1016/j.neuron.2013.09.046, PMC3909463. DOI checked on Crossref.
- How read: full text from Europe PMC; searched Results, Table 1 and Discussion for firing values.
- Firing (Results): "In contrast, in awake rats, GCs generated spikes in three out of eight recordings (Figure 2E)." Recording window: "15–30 min".
- Bursts (Results): "in the subpopulation of firing GCs the proportion of single spikes was 35%, whereas the proportion of bursts was 65% ± 22%, with on average 3.3 ± 0.9 action potentials per burst".
- Value: in awake rats, 3 of 8 identified GCs fired in 15 to 30 min; among those that fired, 65% of events were bursts of 3.3 spikes.
- Grade B. Whole-cell in vivo with identified cells, awake head-fixed rats; very small n for the awake firing counts.

### Diamantaki M, Frey M, Berens P, Preston-Ferrer P, Burgalossi A (2016)
Sparse activity of identified dentate granule cells during spatial exploration. eLife 5:e20252. doi 10.7554/eLife.20252, PMC5077296. DOI checked on Crossref.
- How read: full text from Europe PMC; searched Results and Methods.
- Active share (Results): "Of 190 juxtacellular recordings established in the GC layer, 163 were from silent neurons" and "Active GCs were thus very sparse and accounted for only ~14% (27 out of 190) of all neurons sampled within the GC layer (Figure 2F; we note that this is likely to represent an overestimate".
- Bursts (Results): "A large fraction of spikes (Figure 3C) occurred within bursts"; the number is in the figure, not read.
- Value: about 14% of GCs active during exploration, all cells in the denominator, silent ones included.
- Grade B. Freely moving rats, juxtacellular recording samples silent cells; burst share not read.

### Vandael D, Borges-Merjane C, Zhang X, Jonas P (2020)
Short-term plasticity at hippocampal mossy fiber synapses is induced by natural activity patterns and associated with vesicle pool engram formation. Neuron 107:509-521. doi 10.1016/j.neuron.2020.05.013, PMC7427323. DOI checked on Crossref.
- How read: full text from Europe PMC; Results and Methods searched.
- GC firing in vivo (Results): "Analysis of a total population of 43 morphologically identified active GCs revealed that, on average, GCs fired at low frequency (average firing frequency, 0.029 ± 0.011 Hz". Events: "the majority of events (70.7%) were single spikes, whereas 19.1% were bursts, and 10.1% were SBs". Spikes: "only 16.4% of spikes occurred in isolation, whereas 38.3% and 45.3% occurred in bursts and SBs". SB rate: "0.0149 ± 0.0069 Hz versus 0.0101 ± 0.0071 Hz" in theta and non-theta epochs. Recordings were from "head-fixed behaving rodents".
- Convergence (Results, citing anatomy): "the mossy fiber inputs converging on a single CA3 pyramidal neuron (∼50".
- Mossy synapse change (Results): trains of 3 and 9 stimuli at 100 Hz gave little change; 18, 36 and 72 stimuli gave "300.1% ± 58.1%, 258.9% ± 62.7%, and 668.5% ± 462%". This is post-tetanic potentiation, which the Introduction describes as decaying "within tens to hundreds of seconds".
- Denominator check: an SB holds several spikes, yet the printed SB rate (0.010 to 0.015 Hz) is a third to a half of the printed spike rate (0.029 Hz). The two rates must come from different denominators; the text read does not say which.
- Arithmetic (ours, rough): 50 mossy inputs × 0.14 active (Diamantaki) × 0.010 to 0.015 SB/s = 0.07 to 0.10 SBs per CA3 cell per second, so about 0.7 to 1 SB in a 10 s window and 10 SBs in 100 to 140 s. This mixes rats and the unclear SB denominator; it is an order of magnitude only.
- Grade B for the firing statistics (identified GCs in vivo); C for the derived SB arrival rate. The synaptic change measured is at mossy synapses, not recurrent ones.

### Mizuseki K, Royer S, Diba K, Buzsáki G (2012)
Activity dynamics and behavioral correlates of CA3 and CA1 hippocampal pyramidal neurons. Hippocampus 22:1659-1680. doi 10.1002/hipo.22002, PMC3718552. DOI checked on Crossref. Read in full for `ca3_event_sparsity.md`; reopened here for burst and in-field values.
- In-field rate, open field (Results): "within-field firing rate were not significantly different between cell groups (CA1 = 4.60 Hz, CA3 = 5.12 Hz". Linear track: "CA3 (in-field = 7.1 Hz; peak = 12.4 Hz)".
- Bursts (Results): "CA3 neurons were almost twice as likely to fire at ISIs <6 ms (Fig. 2C)" and "CA3 pyramidal cells had a higher probability of long bursts." Burst values are in figures only.
- Value: CA3 in-field rate 5.1 to 7.1 Hz, used above to turn spike counts into seconds of in-field firing.
- Grade A for rates (2,203 CA3 units in rats); burst fractions not read as numbers.

### Roux L, Hu B, Eichler R, Stark E, Buzsáki G (2017)
Sharp wave ripples during learning stabilize the hippocampal spatial map. Nat Neurosci 20:845-853. doi 10.1038/nn.4543, PMC5446786 (author manuscript). DOI checked on Crossref.
- How read: full text from Europe PMC (Results, Methods, figure legends).
- Task (Methods): mice learned three new goal locations each day on a cheeseboard maze, "median: 50 trials; range: 29 – 60 trials; n = 29 sessions, 5 mice". SWRs at goals triggered silencing of CA1 pyramidal cells; "optogenetic stimulation was effective at targeting most SPW-Rs during immobility periods (82 ± 4 %".
- Fields (Results): "only a small fraction of neurons (control group: 85/283, 30%; delayed group: 23/81, 24%) showed non-overlapping place fields. In contrast, a larger fraction of neurons shifted their place preference in the silenced group (75/167, 45%". Correlations: "0.56 ± 0.02; 0.60 ± 0.03 and 0.49 ± 0.02 for control, delayed and silenced".
- Behaviour (Results): performance "was identical regardless of whether a ripple-locked or a ripple-delayed paradigm was employed during the learning task (P = 0.7".
- Value: silencing cells during awake SWRs in a learning session raised the share of CA1 place cells that moved their fields by 15 percentage points (45% against 30%); behaviour that day was not affected.
- Grade B. Mice, in vivo, cell-specific silencing; CA1 only, a 50-trial session rather than one exposure.

### Fernández-Ruiz A, Oliva A, Fermino de Oliveira E, Rocha-Almeida F, Tingley D, Buzsáki G (2019)
Long-duration hippocampal sharp wave ripples improve memory. Science 364:1082-1086. doi 10.1126/science.aax0758, PMC6693581 (author manuscript). DOI checked on Crossref.
- How read: main text and figure legends from NCBI PMC; supplementary materials not read.
- Effect (Abstract): "Prolongation of spontaneously occurring ripples by optogenetic stimulation, but not randomly induced ripples, increased memory during maze learning." Truncation (Results): "Preventing the occurrence of long-duration ripples resulted in significant deterioration of performance in the outbound, but not inbound, trials".
- Content (Discussion): "Prolongation of CA1 ripples did not induce repeated spiking of the already active neurons but instead recruited spikes from the low-firing population".
- Durations (Fig. 1 legend): "n = 16,732 and 7495 SPW-Rs" in familiar and novel environments, with more long ripples (over 100 ms) in novel ones.
- Value: none for the share. Ripple length matters for memory, and novel environments give longer ripples.
- Grade C for this question. Rats, CA1, a working-memory task over days.

### Giri B, Miyawaki H, Mizuseki K, Cheng S, Diba K (2019)
Hippocampal reactivation extends for several hours following novel experience. J Neurosci 39:866-875. doi 10.1523/JNEUROSCI.1950-18.2018, PMC6382986. DOI checked on Crossref.
- How read: full text in PubMed Central through the browser (Methods, Results, Discussion).
- First minute (Results): "we found that the activation of cell pairs in just the first 1 min of MAZE was sufficient to produce significant reactivation in POST." The pooled test: 5 sessions, 205 cells, 3,809 pairs.
- Duration (Results): after "∼45 min (range: 34–51 min)" on a novel track, "reactivation persisted for a mean of 2.3 h (range = 1.9–2.85 h)". After a familiar track, replay "was significant for <30 min (range = 15–30 min, mean = 23.33 min". Longest recordings: half-maximum at about 6 h.
- Value: co-activity from the first minute of a novel experience is replayed during later sleep for hours.
- Grade B. Rats, CA1, 10 animals pooled from three datasets; pair correlations in 250 ms bins, not CA3 and not synapses.

### Diba K, Buzsáki G (2007)
Forward and reverse hippocampal place-cell sequences during ripples. Nat Neurosci 10:1241-1242. doi 10.1038/nn1961, PMC2039924 (author manuscript). DOI checked on Crossref.
- How read: full text in PubMed Central through the browser; supplement not read.
- Event definition (main text): events were counted "when ≥30% or ≥5 of the place cells, whichever was greater, fired in 300-ms windows that were preceded by ≥60-ms silence".
- Counts (main text): "Thirty-six percent of all events were significantly forward correlated and 19 percent were significantly reverse correlated"; "the negatively correlated significant events (395 out of 464 ...) occurred at the other end following the run (replay".
- Value: awake replay follows single runs on a familiar track; no count per lap or per cell is printed in the main text.
- Grade C for this question. Rats, CA1 and familiar track; the per-lap counts needed are not in the main text.

### Sadowski JHLP, Jones MW, Mellor JR (2016)
Sharp-wave ripples orchestrate the induction of synaptic plasticity during reactivation of place cell firing patterns in the hippocampus. Cell Rep 14:1916-1929. doi 10.1016/j.celrep.2016.01.061, PMC4785795. DOI checked on Crossref.
- How read: full text from Europe PMC (Results, Discussion, Experimental Procedures).
- Source of patterns (Results): "patterns of activity recorded from CA1 and CA3 place cells, respectively, during the initial 5 min of the post-run rest period"; rats ran a track "for 10 min" in a familiar room.
- LTP (Results): "Replication of the CA3a-CA1b spike train combination induced test pathway-specific LTP (Figures 2D and 2E; test path, 2.19 ± 0.47; control path, 1.15 ± 0.22; test versus control pathway p < 0.05, n = 8)" and "The CA3a-CA1c combination also induced LTP (Figure 2G; test path, 2.42 ± 0.79". "The combination of CA3a-CA1e was the only one not to induce LTP".
- Requirement (Results): "Spike train stimulation delivered in the absence of SWR-associated synaptic stimulation failed to induce LTP in all cases". Removing "the ten CA1 spikes that constituted these events" abolished LTP.
- Preparation (Experimental Procedures): slices from "adult (10- to 12-week-old) male Wistar rats", recordings "at 34°C with the addition of 50 μM picrotoxin".
- Value: 3 of 4 replayed CA3 to CA1 pairs potentiated after 5 min of replay patterns, about two fold; about ten LTP-competent spike pairs were enough in one pair.
- Grade B for the LTP (adult rats, near body temperature, n = 8 per pair); C as a share, since the 4 pairs were chosen as representative and the synapse is CA3 to CA1, not recurrent. Inhibition was blocked.

### Nakashiba T, Buhl DL, McHugh TJ, Tonegawa S (2009)
Hippocampal CA3 output is crucial for ripple-associated reactivation and consolidation of memory. Neuron 62:781-787. doi 10.1016/j.neuron.2009.05.013, PMC2728553 (author manuscript). DOI checked on Crossref.
- How read: full text from NCBI PMC; Results and Discussion searched.
- Consolidation (Abstract): "We found that post-training blockade of CA3 output for up to four weeks impairs the consolidation of contextual fear memory."
- Ripples (Results): "the lack of CA3 output did not alter the number of high frequency oscillations meeting ripple criteria (Control 0.65 ± 0.07 ripples/sec" against "Mutant 0.48 ± 0.05 ripples/sec", with intrinsic frequency down to "119.50 Hz ± 1.77 Hz".
- One exposure (Results, citing their 2008 study): the mice "were impaired in the acquisition of contextual fear memory (recent memory) when a 3 min exposure to a novel context was paired with a mild footshock".
- Value: ripple rate in sleep and quiet waking, 0.65 per s, used in the replay arithmetic below. CA3 output is needed for normal reactivation and for consolidation over weeks.
- Grade B. Mice, inducible and CA3-specific block; the one-exposure statement is a citation of their earlier paper, not read here.

## Arithmetic for the replay route

How many co-firings could replay give a pair of cells in the minutes after one experience? Ripples occur at 0.65 per s in sleep and quiet waking (Nakashiba 2009), so 5 min holds 0.65 × 300 = 195 ripples. A cell fires in about 6% of SWRs (CA3 slices, Hájos 2013) to under 10.6% for the median CA1 cell (Mizuseki 2013), both in `ca3_event_sparsity.md`: 12 to 21 ripples per cell in 5 min. If two cells fired independently, they would fire together in 195 × 0.06² = 0.7 to 195 × 0.106² = 2.2 ripples. About 10 co-firings sufficed in Sadowski 2016 and about 10 dendritic NMDA spikes in Brandalise 2016, which at the independent rate takes 23 to 71 min. Cells from the same new experience co-fire more often than independent cells (Cheng and Frank 2008; Giri 2019), so this is a lower bound; no source gives the excess as a number for CA3.

## Leads, abstract only

Each DOI was checked on Crossref. Abstracts were read from PubMed; no number above comes from these.

- **Henze DA, Wittner L, Buzsáki G (2002).** Single granule cells reliably discharge targets in the hippocampal CA3 network in vivo. Nat Neurosci 5:790-795. doi 10.1038/nn887. Closed access. The abstract reports that single GC spikes "generally failed to discharge" CA3 cells while trains did. The discharge probability per train length is what route 2 needs.
- **Gridchyn I, Schoenenberger P, O'Neill J, Csicsvari J (2020).** Assembly-specific disruption of hippocampal replay leads to selective memory deficit. Neuron 106:291-300. doi 10.1016/j.neuron.2020.01.021. Not opened. Abstract: disrupting sleep reactivation of one environment impaired goal recall there only; the place map was destabilised but re-emerged after relearning.
- **Norimoto H and colleagues (2018).** Hippocampal ripples down-regulate synapses. Science 359:1524-1527. doi 10.1126/science.aao0702. Closed access. Abstract: in mice, SWRs during slow-wave states trigger lasting NMDA-receptor-dependent synaptic depression on one input pathway. This is the main evidence that replay can weaken rather than strengthen.
- **Girardeau G, Benchenane K, Wiener SI, Buzsáki G, Zugaro MB (2009).** Selective suppression of hippocampal ripples impairs spatial memory. Nat Neurosci 12:1222-1223. doi 10.1038/nn.2384. Abstract: removing SWRs after daily training impaired a spatial task in rats.
- **Ego-Stengel V, Wilson MA (2010).** Disruption of ripple-associated hippocampal activity during rest impairs spatial learning in the rat. Hippocampus 20:1-10. doi 10.1002/hipo.20707. Abstract: a task followed by 1 h of rest with SWR disruption was learned more slowly.
- **Lee I, Kesner RP (2002).** Differential contribution of NMDA receptors in hippocampal subregions to spatial working memory. Nat Neurosci 5:162-168. doi 10.1038/nn790. Abstract: CA3 NMDA receptors are needed when a spatial representation must be reorganised.
- **Cravens CJ, Vargas-Pinto N, Christian KM, Nakazawa K (2006).** CA3 NMDA receptors are crucial for rapid and automatic representation of context memory. Eur J Neurosci 24:1771-1780. doi 10.1111/j.1460-9568.2006.05044.x. Abstract: CA3 NMDA receptor knockout mice failed one-trial context discrimination at 3 h but not at 24 h, and lengthening the post-shock period to 3 min removed the deficit. This bears directly on whether binding builds over minutes; worth reading in full.
- **Madar AD, Jiang A, Dong C, Sheffield MEJ (2025).** Synaptic plasticity rules driving representational shifting in the hippocampus. Nat Neurosci 28:848-860. doi 10.1038/s41593-025-01894-6. The journal version was not opened; its preprint values are in `plateau_rates.md`. Abstract: BTSP events "are rare, but more frequent during new experiences" and occur in CA3 less often than in CA1.
- **Guzowski JF and colleagues (2000).** Inhibition of activity-dependent Arc protein expression in the rat hippocampus impairs the maintenance of long-term potentiation and the consolidation of long-term memory. J Neurosci 20:3993-4001. doi 10.1523/JNEUROSCI.20-11-03993.2000. Not opened. Abstract: blocking Arc protein spares LTP induction but impairs its maintenance. This is the link between an Arc-positive cell and lasting potentiation, but not evidence that an Arc-positive cell has nearly all its inputs strengthened.

## Values

| Quantity | Value | Denominator and window | Preparation | Source | Grade |
|---|---|---|---|---|---|
| One-trial place learning without CA3 NMDA receptors | Savings trial 1 to 2 shorter than controls, p < 0.04; familiar locations normal | Mice per genotype, 4-day test block | Adult mice, water maze | Nakazawa 2003 | A |
| CA1 tuning in a novel track without CA3 NMDA receptors | Broad through the first 15 min; normal next day | 22 and 29 CA1 cells, 3 min bins | Mice, in vivo | Nakazawa 2003 | B |
| CA3 deletion that blocks new paired-associate learning | 10 to 30% of dorsal CA3; authors infer over 70% of CA3 needed | Length of CA3 layer without NR1 message; 7 and 6 mice | Mice, AAV-Cre | Rajji 2006 | B (inference C) |
| Recurrent LTP after brief mossy-paired bursts | 173 ± 17% | Recurrent EPSP, 10 paired bursts at 5 Hz plus 5 recurrent bursts | Rat slices, 17 to 30 days, 25 °C | Hunt 2013 | B |
| Spikes during that protocol | 14.8 ± 1.5 (n = 10) | Recorded cell | As above | Hunt 2013 | B |
| Per-spike potentiation, and share of 78% gain | 4.9% per spike; 0.38 at 6 spikes; 0.94 at 14.8; 0.7 at about 11 | Computed here | As above | Hunt 2013 | C |
| GCs firing in awake rats | 3 of 8 in 15 to 30 min; bursts 65% of events, 3.3 spikes each | Identified GCs | Rat, whole-cell in vivo | Pernía-Andrade 2014 | B |
| Active GCs | 27 of 190 (14%), likely an overestimate | All GC-layer cells sampled | Rat, freely moving, juxtacellular | Diamantaki 2016 | B |
| GC firing and superbursts | 0.029 ± 0.011 Hz; 19.1% bursts and 10.1% SBs of events; SBs 0.010 to 0.015 Hz | 43 active GCs; SB denominator unclear | Head-fixed rodents | Vandael 2020 | B |
| Superbursts reaching one CA3 cell | 0.07 to 0.10 per s | Computed here: 50 × 0.14 × SB rate | Mixed sources | Vandael 2020, Diamantaki 2016 | C |
| CA3 in-field rate | 5.12 Hz (open field); 7.1 Hz (linear track) | Place cells | Rat, in vivo | Mizuseki 2012 | A |
| BTSP events per cell from 6 spikes, novel | 0.010; 0.7 needs about 710 spikes, 100 to 140 s in field | Computed from fitted 0.17% per spike | Mouse fit, rat rates | Madar preprint, Mizuseki 2012 | C |
| CA1 place cells shifting fields after SWR silencing during learning | 45% (75 of 167) against 30% (85 of 283) | Place cells, pre against post learning | Mice, about 50 trials | Roux 2017 | B |
| Reactivation of the first minute of a novel experience | Significant in later sleep | 3,809 pairs, 5 sessions | Rats, CA1 | Giri 2019 | B |
| Reactivation duration after a novel track | Half-maximum 2.3 h (1.9 to 2.85 h); familiar under 30 min | EV over pairs | Rats, CA1 | Giri 2019 | B |
| CA3 to CA1 LTP from replayed patterns | 2.19 ± 0.47 and 2.42 ± 0.79 fold; 3 of 4 pairs | EPSP, test against control path | Adult rat slices, 34 °C, inhibition blocked | Sadowski 2016 | B (share C) |
| Ripple rate | 0.65 ± 0.07 per s | Sleep and quiet waking | Mice, CA1 | Nakashiba 2009 | B |
| Co-firings per pair in 5 min of replay, independent cells | 0.7 to 2.2 | Computed here | Mixed sources | Nakashiba 2009, `ca3_event_sparsity.md` | C |

## Still unknown

- The share of CA3 cells active in one brief experience that get a plateau or BTSP, measured in a novel environment per experience. Two plateaus in one cell are the only novel-corridor count found (Balind 2026).
- Whether a compound recurrent LTP of 60 to 70% means every synapse up by that amount or a share of synapses at full strength. Every per-spike value above rests on the second reading.
- How many mossy bursts a CA3 cell receives during one pass through its field in vivo, and how many of its spikes in that pass follow mossy input.
- Any measurement of CA3 to CA3 synapses after replay, and any per-cell or per-pattern count of awake replay events in CA3 after a single new exposure.
- Whether disrupting replay in the minutes after one exposure removes memory of that exposure; the disruption studies read here used repeated training over days.
- Whether Arc-positive CA3 cells after one lap are the cells whose recurrent inputs were strengthened.
