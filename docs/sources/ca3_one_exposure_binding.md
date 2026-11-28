# How much of a CA3 pattern is bound in one exposure: recorded values

The CA3 model stores a pattern by strengthening recurrent synapses among the cells of that pattern. In its current rule a cell that fires a dendritic plateau potential (a depolarisation of about 40 mV lasting hundreds of milliseconds) strengthens every input from the pattern, and other cells strengthen a share of 0.0785 of their eligible inputs. With plateaus in 0.30 of stored cells, recall from a full cue returns 0.41 of the pattern. Arithmetic on the model says that returning about 0.8 needs either about 0.2 of inputs strengthened on cells without a plateau, or a plateau in about 0.8 of cells. This file collects what recordings say about both quantities.

Terms used below. Long-term potentiation (LTP) is a lasting increase in synaptic strength, given here as percent change from baseline. Mossy fibres (MF) are the axons of dentate granule cells; they make large synapses near the soma of CA3 pyramidal cells. Associational/commissural (A/C) fibres are the recurrent CA3 to CA3 axons. An NMDA spike is a local dendritic event carried by NMDA receptors; a back-propagating action potential (bAP) is a somatic spike that travels into the dendrites. Arc is an immediate-early gene whose transcription in a nucleus marks a neuron that was active in the last few minutes and is needed for lasting LTP; fluorescence in situ hybridisation (FISH) makes that transcription visible cell by cell.

## Answer

**Q1, one exposure.** No study read gives the share of CA3 cells active in a brief exposure that are active again at the next one. The closest new value points towards fuller binding: after a rat's first single lap around a new track (mean 83 s on the track), 9% of CA3 pyramidal cells transcribed Arc, against 2% to 4% in controls, and three or sixteen laps did not raise it (10% to 12%). CA1 needed sixteen laps over four days to reach its maximum (21% after one lap, 36% after sixteen). Counted against the largest CA3 value and the home-cage control, one lap gives (9 − 2)/(12 − 2) = 0.70 of the full ensemble (our arithmetic; the paper reports the groups as not different). Arc marks plasticity-coupled activity, not strengthened synapses, so this says most of a CA3 ensemble switches on its plasticity machinery in one 1 to 2 minute pass; it does not give the share of each cell's recurrent inputs that change. Against fuller binding, the values already in hand stand: 9% of CA3 place fields form on the first lap of a new track, and 14 of 185 CA3 cells had a natural plateau over a session.

**Q2, brief natural activity.** CA3 recurrent synapses potentiate with far fewer events than the 300 pairings of the spike-pairing study. About 10 bursts of mossy input, giving about 20 postsynaptic spikes in 10 s, raised recurrent responses to 160% of baseline (one mossy fibre, rat slice, 24 to 26 °C). About 10 dendritic NMDA spikes over a 6 to 10 minute protocol gave +42% to +58%, and with fewer than about 6 such events nothing changed. A single somatic spike paired 50 times gave nothing. Per postsynaptic spike, potentiation was 1.02% (mossy input, no recurrent spikes after the burst) to 2.13% (recurrent spikes continuing after the mossy burst). If the model's reading of percent per spike as a share of a 78% full gain is kept, 6 spikes give 0.078 with the first value and 0.164 with the second, and 0.2 needs about 7.3 spikes with the second (our arithmetic). So the measured route to the needed 0.2 is the mossy-driven value with recurrent activity after the burst, at one or two spikes above the model's 6 spikes per picture. This rests on the per-spike reading, which the paper does not test, and on values measured at 10 or more spikes.

## Papers

### Miyashita T, Kubik S, Haghighi N, Steward O, Guzowski JF (2009)
Rapid activation of plasticity-associated gene transcription in hippocampal neurons provides a mechanism for encoding of one-trial experience. J Neurosci 29:898-906. doi 10.1523/JNEUROSCI.4588-08.2009, PMC2749324 (author manuscript). DOI checked on Crossref.
- How read: full text in PubMed Central through the browser (Introduction, Methods, Results, Discussion).
- Exposure (Results): "1L-1D, mean of 83 s, range of 35–217 s"; rats were killed 5 min after the start of training.
- CA3 (Results): "1L-1D increased the proportion of Arc+ CA3 neurons (9%) compared with the CC or TC groups (2 and 4%, respectively" and "Extended experience on the track, whether 4L-1D (10%), 1L-4D (10%), or 4L-4D (12%) did not alter the proportions of Arc+ CA3 neurons compared with a single lap on a single day (all comparisons p > 0.05)."
- CA1 (Results): "(1L-1D, 21%" and "4L-4D induced Arc in yet a higher proportion of CA1 neurons (36%)".
- Denominator (Methods): "The values are reported as the percentage of Arc+ cells per total counted cells for each rat. An average of 657 CA1 cells and 557 CA3 cells were counted per animal." Groups had 5 to 9 rats.
- Link to plasticity (Results): septal inactivation left CA3 Arc+ cells at 3% after track training against 13% with vehicle; the authors read this as Arc needing plasticity-inducing activity, not place firing alone.
- Authors' reading (Discussion): "IEG transcription necessary for long-lasting plasticity is activated in the entire CA3 ensemble within a single stimulus presentation".
- Grade B. Printed, peer reviewed, adequate counts, and CA3 directly; but the readout is a gene marker of recent activity, not reactivation or synaptic change, the exposure lasts about 83 s, and the animal is a rat. For the idea of fuller binding in one exposure.

### Wagatsuma A, Okuyama T, Sun C, Smith LM, Abe K, Tonegawa S (2018)
Locus coeruleus input to hippocampal CA3 drives single-trial learning of a novel context. Proc Natl Acad Sci USA 115:E310-E316. doi 10.1073/pnas.1714082115, PMC5777050. Crossref gives 2017 as the online year.
- How read: full main text in PubMed Central through the browser; supplementary methods not read.
- Exposures: behaviour sessions of 4 min, a 10 min preexposure for fear conditioning, and 30 min imaging sessions; none is brief.
- Reactivation (Results): "Silencing the LC input during the novel context exposure impaired reactivation of the neuronal ensemble in CA3 (Fig. 3 F and I)". Reactivation is reported only as distributions of c-Fos intensity in figures, with no share of cells in the text.
- Grade C for Q1. No printed reactivation share, exposure of minutes, 3 mice per group for the labelling. It shows that one novel exposure forms a CA3 ensemble that is reactivated the next day and that this needs locus coeruleus input, but gives no number to set p or f.

### Kobayashi K, Poo MM (2004)
Spike train timing-dependent associative modification of hippocampal CA3 recurrent synapses by mossy fibers. Neuron 41:445-454. doi 10.1016/S0896-6273(03)00873-0. Open archive on the publisher's site. DOI checked on Crossref.
- How read: full text on the publisher's page through the browser (Results, Discussion, Experimental Procedures, supplementary legends). The figure legends, which give the number of burst repetitions, were not read.
- Preparation (Experimental Procedures): slices from rats "17–26 days old"; "Experiments were carried out at 24°C –26°C unless otherwise specified"; LTP "evaluated by averaging values measured 25–30 min after the conditioning stimulation".
- Field LTP (Results): "After pairing burst stimulation at 1 Hz, a persistent increase in the slope of A/C fEPSPs was induced (144.9% ± 11.9% of the baseline, n = 6)". Late unpaired recurrent pulses: "172.8% ± 3.9%, n = 7".
- Single mossy fibre (Results): "19.6 ± 2.4 spikes in response to 50 stimuli, n = 28" and "this pairing protocol induced substantial LTP of A/C synapses (Figures 7A and 7B) (159.8% ± 12.4% of baseline, n = 5)." With five mossy pulses per burst (four paired and one leading, Results), 50 stimuli is 10 bursts, or 10 s at 1 Hz (our arithmetic).
- Per spike (Results): "dividing the magnitude of LTP by the number of spikes evoked in each cell. The resulting value for the MF-A/C pairing (2.13 ± 0.25, n = 5) was significantly larger than that for the current injection (0.94 ± 0.25, n = 14" and, without late pulses, "1.02 ± 0.38 (n = 6) for the MF-A/C pairing and 0.82 ± 0.20 (n = 19) for current injection".
- Shorter trains (Results): "Pairing these shorter trains at 1 Hz induced only small LTP, but pairing at 5 Hz induced robust LTP (Figure 2C)." The sizes are in the figure and were not read.
- Near body temperature (Supplemental Figure S1 legend): late pulses "177.3% ± 7.4% of the baseline, n = 5" against early "133.9% ± 12.9%, n = 5".
- Grade B. Printed, peer reviewed, CA3 recurrent synapses with mossy drive, which matches how the model stores a pattern; but slices from young rats, mostly at room temperature, small n, and the per-spike value is an average over cells, so the paper does not say whether a 20% rise is every synapse up 20% or a quarter of synapses at full strength. For the idea that brief activity binds more than the model's 0.0785.

### Brandalise F, Gerber U (2014)
Mossy fiber-evoked subthreshold responses induce timing-dependent plasticity at hippocampal CA3 recurrent synapses. Proc Natl Acad Sci USA 111:4303-4308. doi 10.1073/pnas.1317667111, PMC3964078. DOI checked on Crossref.
- How read: full main text in PubMed Central through the browser.
- Protocol (Results): "pairing an evoked CA3 recurrent EPSP with a mossy fiber EPSP that followed with a delay of 10 ms, repeated 60 times at 0.1 Hz". No action potentials: "Action potentials were never observed at the stimulation intensities used".
- Size (Results): "corresponding to LTP (54.4 ± 4.8%; n = 18 of 21; P < 0.001; 3 of 21 cells did not exhibit plasticity)".
- Events needed (Results): supralinear responses in "34.3 ± 5.1%; n = 18" of pairings, and "in the absence of supralinear events (<10% of 60 pairings; n = 4), LTP was never induced".
- Unitary input (Results): pairing a single recurrent axon with mossy input "failed to induce LTP (n = 4)".
- Preparation (Methods): rat slice cultures, 21 to 28 days in vitro, recordings at 34 °C.
- Grade B. Printed and peer reviewed, CA3 recurrent synapses; slice culture, 10 min protocol, bulk stimulation. Mixed for the idea: subthreshold mossy input is enough, but only about 20 NMDA-spike events over 10 minutes give LTP, and one recurrent axon alone does not.

### Brandalise F, Carta S, Helmchen F, Lisman J, Gerber U (2016)
Dendritic NMDA spikes are necessary for timing-dependent associative LTP in CA3 pyramidal cells. Nat Commun 7:13480. doi 10.1038/ncomms13480, PMC5116082. DOI checked on Crossref.
- How read: full text from Europe PMC (Results, Discussion, Methods).
- Size (Results): "Sixty pairings at 0.1 Hz produced LTP at the stimulated rCA3 synapses (41.9±2.3% after 30 min, n= 13 of 16".
- Few NMDA spikes, no LTP (Results): NMDA spikes "in only 5.4±2.0% of pairings, n= 8" and "Repetitive pairing for 60 times with this weak ITDP protocol failed to induce LTP (0.9±0.5%, n= 8".
- Single spike against burst (Results): "we paired a single bAP with synaptic input over 50 trials at 0.3 Hz" and "this protocol did not induce LTP (2.2±2.4%, n= 5". With three spikes at 200 Hz, NMDA spikes in "61.2±9.3%, n= 5" of pairings and "strong LTP (44.9±9.9%, n= 5".
- Count needed (Discussion): "Our data indicate that on the order of 10 NMDA spikes (∼20% of the responses during the 60-trial protocol lasting 6 min) are sufficient to induce LTP, which is in the same range as the number of bursts that a hippocampal pyramidal cell fires as an animal traverses the cell's place field". Then: "Significant LTP may thus be induced by a single experience."
- Preparation (Methods): slice cultures from 6-day-old rats and acute slices from 3-week-old rats, 34 °C.
- Grade B. Printed, peer reviewed, CA3 recurrent synapses; slices, and the step to one experience is the authors' inference. For the idea that about 10 dendritic events suffice; against the idea that single spikes do anything.

### Mishra RK, Kim S, Guzman SJ, Jonas P (2016)
Symmetric spike timing-dependent plasticity at CA3-CA3 synapses optimizes storage and recall in autoassociative networks. Nat Commun 7:11552. doi 10.1038/ncomms11552, PMC4869174. DOI checked on Crossref.
- How read: Results and Methods sentences on the protocol were searched in the Europe PMC full text; the paper was read in full for `one_shot_completion.md`.
- Protocol (footnote to the results table): "The pairing protocol consisted of 300 repetitions of a single presynaptic stimulation paired with a postsynaptic AP at different time intervals at 1 Hz." Size (Results): "159.3±11.5% of the control value (17 cells" for post-then-pre; 178.0 ± 22.1% for pre-then-post (quoted in `one_shot_completion.md`). No smaller number of pairings was tested.
- Grade A for what it measures (CA3 recurrent synapses, acute slices from 21 to 29 day rats, adequate n). It gives no value for brief activity, so it bounds Q2 from the long side only.

### Dong C, Madar AD, Sheffield MEJ (2021)
Distinct place cell dynamics in CA1 and CA3 encode experience in new environments. Nat Commun 12:2977. doi 10.1038/s41467-021-23260-3, PMC8137926. DOI checked on Crossref.
- How read: Results, Discussion and Methods searched in the Europe PMC full text for lap-onset values; read in full for `one_shot_completion.md`.
- First lap (Results): "only 9% of CA3 PFs were instant and the distribution of PF onset lap number was more uniform, indicating CA3 PFs form more gradually than CA1 PFs". Second day (Discussion): "the reactivation of stable place cells in CA3 occurs rapidly (on the first traversal) upon re-exposure to the environment."
- Grade A for CA3 place fields in mice; against the idea that one pass forms most of a CA3 map. No new number beyond those in hand.

## Not read

- Li Y, Briguglio JJ, Romani S, Magee JC (2024), Cell 187:6804, doi 10.1016/j.cell.2024.09.041. Not reopened here; its preprint values (14 of 185 cells with natural plateaus, plasticity reaching about 10 s on each side of an induced plateau, 5.8 induction trials on average) are quoted in `one_shot_completion.md` and `results/source_data/plateau_rates.md`.
- Debanne D, Gähwiler BH, Thompson SM (1998), J Physiol 507:237, doi 10.1111/j.1469-7793.1998.237bu.x. Not reopened; its 15 to 50 burst pairings giving 319 ± 75% at single CA3 to CA3 connections are quoted in `one_shot_completion.md`.
- Nakazawa K and colleagues (2003), Neuron 38:305, doi 10.1016/S0896-6273(03)00165-X. Abstract only: mice without NMDA receptors in CA3 pyramidal cells fail to learn a new platform location in one trial.

## Values

| Quantity | Value | What was counted and denominator | Preparation | Source | Grade |
|---|---|---|---|---|---|
| CA3 cells transcribing Arc after one lap | 9% (controls 2% and 4%) | Arc+ nuclei over all counted CA3 nuclei, about 557 per rat, 5 to 9 rats per group | Rat, first lap on a new track, mean 83 s, killed 5 min after start | Miyashita 2009 | B |
| CA3 cells transcribing Arc after more experience | 10% to 12%, not different from one lap | Same | Rat, 4 laps, or 1 or 4 laps a day for 4 days | Miyashita 2009 | B |
| Share of the largest CA3 Arc ensemble reached in one lap | 0.70, (9 − 2)/(12 − 2) | Computed here from group means | As above | Miyashita 2009 | C (arithmetic on means) |
| CA1 cells transcribing Arc | 21% after one lap; 36% after 16 laps | Arc+ nuclei over about 657 counted CA1 nuclei per rat | Rat, same task | Miyashita 2009 | B |
| CA3 place fields formed on lap 1 | 9% of 532 fields | Place fields in a novel track | Mouse, virtual track, calcium imaging | Dong 2021 | A |
| CA3 ensemble reactivation after one novel exposure | No share printed; lower with locus coeruleus silenced | c-Fos intensity among cells tagged at first exposure | Mouse, exposure of minutes | Wagatsuma 2018 | C |
| Recurrent LTP from brief mossy-driven bursts, single mossy fibre | 159.8 ± 12.4% (n = 5) | Recurrent EPSP slope in one cell, 25 to 30 min after; about 10 bursts at 1 Hz (inferred from 50 stimuli) | Rat acute slice, 24 to 26 °C | Kobayashi 2004 | B |
| Recurrent LTP from burst pairing, field | 144.9 ± 11.9% (n = 6); 172.8 ± 3.9% with late recurrent pulses (n = 7) | Field EPSP slope | Rat acute slice, 24 to 26 °C | Kobayashi 2004 | B |
| Postsynaptic spikes per protocol | 19.6 ± 2.4 per 50 mossy stimuli (n = 28) | Spikes in the recorded cell | As above | Kobayashi 2004 | B |
| LTP per postsynaptic spike | 1.02 ± 0.38% (n = 6) without late pulses; 2.13 ± 0.25% (n = 5) with; 0.82 and 0.94% with current injection | Percent LTP divided by spikes in each cell over the protocol | As above | Kobayashi 2004 | B |
| Share of a 78% gain from 6 spikes, model's reading | 0.078 (1.02%); 0.164 (2.13%); 0.2 needs about 7.3 spikes at 2.13% | Computed here | Extrapolated below the 10-spike floor | Kobayashi 2004 | C (interpretation) |
| Recurrent LTP from subthreshold mossy pairing | +54.4 ± 4.8% (n = 18 of 21) | Recurrent EPSC amplitude, over 1 h | Rat slice culture, 34 °C, 60 pairings at 0.1 Hz | Brandalise 2014 | B |
| Dendritic events below which no LTP formed | Under 10% of 60 pairings (fewer than 6 events; n = 4) | Supralinear responses per protocol | As above | Brandalise 2014 | B |
| NMDA spikes enough for LTP | About 10, giving +41.9 ± 2.3% (n = 13 of 16) | NMDA spikes per protocol | Rat slice culture and acute slice, 34 °C | Brandalise 2016 | B |
| Single spike paired with recurrent input | +2.2 ± 2.4% (n = 5), no LTP | Recurrent EPSP after 50 pairings at 0.3 Hz | As above | Brandalise 2016 | B |
| Three spikes at 200 Hz paired with recurrent input | +44.9 ± 9.9% (n = 5) | Recurrent EPSP | As above | Brandalise 2016 | B |
| Spike pairing without bursts | 159.3 ± 11.5% (17 cells) to 178.0 ± 22.1% (9 cells) | Compound recurrent EPSP after 300 pairings at 1 Hz | Rat acute slice | Mishra 2016 | A |
