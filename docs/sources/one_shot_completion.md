# Memory after one viewing: how much of a hippocampal ensemble returns on a second viewing, and what could store it in CA3

A person who sees a picture once can often tell, seconds or minutes later, that a second showing of it is old. Memory formed from one exposure like this is called one-shot or single-trial memory. In the hippocampus, the classic account places the storage step in CA3, a network of pyramidal cells with recurrent connections between them. When an experience is stored, recurrent synapses among the CA3 cells active together are strengthened, so that later a partial or noisy cue can reactivate the whole stored set of cells. This is pattern completion. The dentate gyrus (DG), which projects to CA3 through the mossy fibres, is thought to keep similar experiences apart, which is pattern separation.

Other terms used below. Reactivation is the share of cells active at first exposure that are active again at the second. A place cell fires in one part of an environment, its place field (PF); a lap is one run along a track. A plateau potential is a long dendritic depolarization that makes a pyramidal cell fire a burst. Behavioural timescale synaptic plasticity (BTSP) is a change in synaptic strength set off by one plateau, which acts on inputs active seconds before or after it. Spike timing dependent plasticity (STDP) changes a synapse according to the order and interval of pre- and postsynaptic spikes, repeated many times. A sharp-wave ripple (SWR) is a 150 to 250 Hz burst of population activity in which recently active cells fire again in compressed order (replay). The Mnemonic Similarity Task (MST) and related fMRI designs show each picture once, then show either an exact repeat or a similar lure. Blood oxygen level dependent (BOLD) fMRI measures regional activity; at 1.5 mm resolution CA3 and DG cannot be told apart and are reported as CA3/DG.

No study read here measures how much of a CA3 ensemble returns after one viewing of 1 to 3 s. The closest value is from monkey hippocampus: with each picture viewed for about 2.3 s, 48 of the 69 single units that responded on first viewing also responded on the repeat (70%), counted over 200 pictures rather than item by item. In CA3 itself, a rat's first 6 minute visit to a new box followed by a second visit 20 minutes later gives a chance-corrected overlap score of 0.81, so the model's target value comes from one exposure, but one lasting 6 minutes. On a new virtual track, only 9% of CA3 place fields appear on the first lap. Of the mechanisms asked about, only BTSP acts on one event: a CA3 plateau changes a cell's inputs over about 10 s around it, which spans a whole viewing, so the share of a pattern's connections strengthened in one viewing is set by the share of its cells that have a plateau. The recorded share is 14 of 185 cells over a session, far below 80%. Classic CA3 to CA3 potentiation needs 15 to 300 repeated pairings. Replay after a new experience is more frequent and more tightly coordinated, but it is recorded in CA1, and its sequences need NMDA receptor dependent plasticity during the experience itself.

Quotes are verbatim. Each entry below was read from full text in PubMed Central, Europe PMC or bioRxiv, and each quote names its section, figure or table. Every DOI was checked on Crossref (title, journal, year and first author match). Entries read in part say which sections were read.

## Read in full

### Jutras MJ, Buffalo EA (2010)
Recognition memory signals in the macaque hippocampus. Proc Natl Acad Sci USA 107:401-406. doi 10.1073/pnas.0908378107, PMC2806723. Crossref lists the online date as 2009.
- Preparation: two monkeys, single units in hippocampus during a visual preferential looking task, which needs no training: each picture is shown once as Novel and once as Repeat. Read: Results, Discussion, Table 1 and Methods on timing.
- One exposure (Results): "Each stimulus was presented exactly twice, once as Novel and once as a Repeat." Interval (Methods): "The median delay between successive presentations was 8.1 s."
- Viewing time (Results): "average looking times for Novel and Repeat trials were 2.3 s and 0.8 s, respectively".
- Units that respond on each viewing (Table 1, visually responsive single units): "Novel only 21 (25%) Repeat only 15 (18%) Both 48 (57%) Total 84". Table note: "Total hippocampal single units recorded: 131."
- Units whose rate differs between viewings (Results): "The firing rates of 30 visually-responsive units (36%) were significantly modulated by stimulus novelty."
- Responses are averaged over pictures (Results): "For each neuron, the average firing rate across all 200 stimuli was calculated for each of two conditions: Novel and Repeat."
- Authors' reading (Discussion): "the firing rate changes we see using the VPLT occur after only one presentation."
- What it gives the model: the closest one-viewing reactivation value found. Of 69 units that responded on first viewing (21 plus 48), 48 also responded on the repeat, which is 70%; the overlap over all 84 responsive units is 48 of 84 (57%). The denominator is visually responsive single units across all hippocampal subfields, with responsiveness averaged over 200 pictures, so it is not the share of one picture's ensemble that returns.

### Vazdarjanova A, Guzowski JF (2004)
Differences in hippocampal neuronal population responses to modifications of an environmental context: evidence for distinct, yet complementary, functions of CA3 and CA1 ensembles. J Neurosci 24:6489-6496. doi 10.1523/JNEUROSCI.0350-04.2004, PMC6729865.
- Preparation: rats; Arc and Homer 1a mRNA imaging (catFISH), which labels cells active in each of two epochs about 30 min apart. Read: Methods, Results, Figures 1, 3 and 4 legends, Discussion.
- First exposure (Methods): "Animals were allowed to freely explore the novel environment A (b, top row) for 6 min (epoch 1)." And: "After a 20 min rest period in the home cage, the rats were exposed to either environment A again or to one of the other four environments schematically represented in b (epoch 2)."
- Value (Results): "exploring the same environment during both epoch 1 and epoch 2 activated primarily the same neuronal ensemble, as evidenced by a similarity score close to 1 for the A/A group (mean ± SEM: CA3, 0.81 ± 0.03; CA1, 0.76 ± 0.10)." Group size (Results): "separate groups of rats (n = 4 per group) were exposed sequentially to the same environment twice".
- Measure (Methods): "diff(E1E2) = (Arc/H1a+) - p(E1E2)" and "Similarity score = diff(E1E2)/(least epoch - p(E1E2)". "A perfect A/A is 1, and a perfect A/B is 0."
- Ensemble size (Abstract): "the context representation was more sparse in CA3 (∼18%) than in CA1 (∼35%)."
- What it gives the model: the source of the 0.81 target. Epoch 1 was the rat's first visit to box A, so the value follows one exposure; that exposure lasted 6 minutes, with many passes through each part of the box. The score is a chance-corrected overlap, normalized to the smaller ensemble, and not a raw fraction of cells.

### Dong C, Madar AD, Sheffield MEJ (2021)
Distinct place cell dynamics in CA1 and CA3 encode experience in new environments. Nat Commun 12:2977. doi 10.1038/s41467-021-23260-3, PMC8137926.
- Preparation: head-fixed mice in virtual reality, two-photon calcium imaging of dorsal CA1 (4 mice) and CA3 (7 mice). New track for at least 35 laps and 20 min on day 1, same track again on day 2.
- Lap of field onset (Results): "Some PFs formed instantly, i.e., on the first lap", "many CA1 PFs formed rapidly", "with a high proportion of instant PFs (30%", and "only 9% of CA3 PFs were instant and the distribution of PF onset lap number was more uniform, indicating CA3 PFs form more gradually than CA1 PFs". Counts (Figure 2d legend): "N (middle, CA1 n = 1712 PFs, CA3 n = 532 PFs)".
- Onset rule (Methods): "If three of the six laps had significant calcium transients within the PF boundaries, that would be considered the PF onset lap".
- First-lap decoding (Results): "CA1 place cell activity decoded position on the first lap better than CA3 place cell activity".
- Next-day return (Results): spatial correlation of day 1 with day 2 fields "was on average significantly higher in CA3 (0.70 ± 0.04) than CA1 (0.49 ± 0.02)". Figure 4c legend: "CA1 n = 409, CA3 n = 113 neurons with PFs in both sessions." Figure 4h legend: "CA1 stable n = 251 PFs, newly formed, n = 333 PFs, CA3 stable n = 72 PFs, newly formed, n = 94 PFs."
- Speed of return (Discussion): "the reactivation of stable place cells in CA3 occurs rapidly (on the first traversal) upon re-exposure to the environment."
- What it gives the model: evidence against fast storage in CA3 from one pass. Only 9% of CA3 fields appear on the first lap of a new track. After a full first session of 35 or more laps, CA3 fields that return do so on the first lap of the next day, and 72 of 166 CA3 fields on day 2 (43%) were stable fields from day 1.

### Bakker A, Kirwan CB, Miller M, Stark CEL (2008)
Pattern separation in the human hippocampal CA3 and dentate gyrus. Science 319:1640-1642. doi 10.1126/science.1152882, PMC2829853 (author manuscript).
- Preparation: 18 people, 1.5 mm fMRI, incidental indoor or outdoor judgment on pictures of objects; each picture seen once, then repeated or replaced by a lure "within approximately 30 trials". No memory test.
- CA3/DG (Results): "activity in the bilateral CA3/DG was significantly different from activity in response to a repeat presentation (right CA3/DG, t17 = −5.147, p < 0.001 and left CA3/DG t17 = −6.463, p < 0.001)" and "was not significantly different from activity in response to a first presentation".
- Bias score (Results): "[(1st – Lure) / (1st – Repetition)]". "Bias scores for CA1, the region that spanned across the CA1/3/DG, the subiculum and the entorhinal and parahippocampal cortices ranged from 0.59 to 0.83." And: "the bias score of 0.15 in the CA3/DG showed that lure stimuli were treated almost exactly the same as the presentation of a novel stimulus".
- Repeats (Results): "In all but one of the ROIs the repeat trials showed a lower mean activity compared to the 1st presentation and the lure trials."
- Limit (Results): "we cannot confidently isolate CA3 from the dentate gyrus (DG)".
- What it gives the model: after one viewing, CA3/DG responds differently to an exact repeat than to a first showing, so one viewing leaves a trace there. A similar lure gets a near-first response (bias 0.15), the opposite of completion. Activity here is a regional average, so it cannot say how many cells of the first ensemble returned.

### Lacy JW, Yassa MA, Stark SM, Muftuler LT, Stark CEL (2011)
Distinct pattern separation related transfer functions in human CA3/dentate and CA1 revealed using high-resolution fMRI and variable mnemonic similarity. Learn Mem 18:15-18. doi 10.1101/lm.1971111, PMC3023966. Crossref lists the online date as 2010.
- Preparation: 18 people, 1.5 mm fMRI, incidental task, "(2 sec each, 0.5 sec ISI)"; first presentations, exact repeats and lures split by similarity. Voxels were chosen for a first against repeat difference.
- CA3/DG (main text): "Within bilateral CA3/DG, two regions were consistent with separation-like activity as defined above (first vs. lures, left t(17) = 0.60, n.s. and right t(17) = 0.83, n.s.; repetitions vs. lures, left t(17) = 2.21, P < 0.05 and right t(17) = 3.31, P < 0.01)."
- Small changes (main text): "even with a small change in the input, the activity level of CA3/DG increased markedly. For high similarity lures, activity in the CA3/DG was significantly higher than activity in CA1 (t(17) = 2.22, P < 0.05".
- Against a simple reading (main text): "the BOLD activity in CA3/DG during lures does not match participant responses on lure trials in the behavioral task", and "in the rodent, there are some reports of greater separation in CA1 than in CA3 with small changes in input".
- What it gives the model: a 2 s viewing changes CA3/DG activity to an exact repeat, and even the most similar lures get a first-like response. No cell-level overlap number.

### Ison MJ, Quian Quiroga R, Fried I (2015)
Rapid encoding of new memories by individual neurons in the human brain. Neuron 87:220-230. doi 10.1016/j.neuron.2015.06.016, PMC4509714.
- Preparation: epilepsy patients with depth electrodes; units already responsive to one known person or place (preferred, P); composite pictures pair it with a second picture (non-preferred, NP). Units: "613 units (438 multi-units and 175 single units) from the hippocampus (138 units), entorhinal cortex (117 units), amygdala (194 units), and parahippocampal cortex (164 units)". Read: Results, Discussion, Experimental Procedures.
- Response to the repeated preferred picture (Results): "the mean response to the preferred stimuli decreased to 87% of its pre-learning value (p = 0.3, n = 51, Wilcoxon rank-sum test)".
- New association (Results): "Of the 51 visually responsive units, 21 (41%) were “pair-coding neurons” and selectively increased their response to the NP stimuli after learning." By region (Discussion): "(6 out of 10 [60%] visually responsive units in the hippocampus)".
- Speed (Discussion): "learning occurred in a median of 1 trial for Type 2 neurons (and a median of 2 trials for Type 1 neurons)."
- Recruitment (Discussion): "less than 1% of the initially non-responsive units started firing to a pair of associated images".
- What it gives the model: in human medial temporal lobe, one or two pairings add a new picture to a unit's response, and units keep 87% of their response to a picture they already code. The pictures were familiar concepts, so this is not reactivation of an ensemble for a never-seen item.

### Li Y, Briguglio JJ, Romani S, Magee JC (2023 preprint)
Mechanisms of memory storage and retrieval in hippocampal area CA3. bioRxiv. doi 10.1101/2023.05.30.542781 (version 1). Published as: Mechanisms of memory-supporting neuronal dynamics in hippocampal area CA3. Cell 187:6804-6819.e21 (2024), doi 10.1016/j.cell.2024.09.041. The Cell version was not reachable in full text; all quotes are from the preprint.
- Preparation: whole-cell recordings from CA3 pyramidal cells (n = 185) in head-fixed mice running on an 180 cm treadmill. Read: Results, figure legends, Discussion.
- Natural plateaus (Results): "we observed in a small fraction of principal cells (14/185) the initiation of long-duration Ca-plateau potentials or even trains of such plateaus in neurons lacking a PF or outside of an existing PF". Effect (Results): "The initiation of long duration plateau immediately altered the Vm depolarization profile in these cells". Figure 1G legend: "abrupt PF formation following naturally occurring plateau."
- Induced plateaus (Results): "(1 nA for 500 ms; n = 78; average 5.8±0.1 induction trials". "These “induced” plateaus again produced a bidirectional Vm plasticity in the majority of neurons (66 of 78) whose time-course symmetrically extended ∼10 s around the induced plateaus".
- Source of the potentiated input (Results): "Inhibition of CA3 input significantly reduced the amount of BTSP induced potentiation at the location of the manipulation". DG: "Inhibiting DG in this way had no impact on the profile of the resulting Vm change".
- Authors' reading (Discussion): "new CA3 PFs will be formed using the tuned activity of other CA3 PFs or plateaus via BTSP modification of synaptic weights between them."
- What it gives the model: the only one-event CA3 plasticity found. A plateau changes recurrent inputs active within about 10 s on either side, longer than a 1 to 3 s viewing, so extra plateaus or theta cycles within one viewing would add little in reach; what limits the share of a pattern's connections changed is the share of its cells with a plateau. Natural plateaus appeared in 14 of 185 cells over a session (8%). Induction used several trials (5.8 on average), and the preprint gives no share of a cell's inputs changed by one plateau.

### Mishra RK, Kim S, Guzman SJ, Jonas P (2016)
Symmetric spike timing-dependent plasticity at CA3–CA3 synapses optimizes storage and recall in autoassociative networks. Nat Commun 7:11552. doi 10.1038/ncomms11552, PMC4869174.
- Preparation: acute slices "from mature (21- to 29-day-old) rats"; compound EPSPs evoked from stratum oriens, whole-cell recording.
- Protocol (Methods): "The pairing protocol consisted of 300 repetitions of a single presynaptic stimulation paired with a postsynaptic AP at different time intervals at 1 Hz."
- Size (Results): "the compound EPSP amplitude increased to 178.0±22.1% of control 20−30 min after LTP induction (9 cells". Reverse order: "to 159.3±11.5% of the control value (17 cells". At about 33 °C: "202.2±25.3% for Δt=+10 ms; 6 cells".
- Timing (Results): "the STDP induction curve was nearly symmetric and surprisingly broad, with a maximum near Δt=0 and a half-duration of 142 ms".
- What it gives the model: CA3 to CA3 potentiation without a plateau roughly doubles a compound EPSP, with either spike order inside about 142 ms, but only after 300 pairings over 5 minutes. No fewer pairings were tested.

### Debanne D, Gähwiler BH, Thompson SM (1998)
Long-term synaptic plasticity between pairs of individual CA3 pyramidal cells in rat hippocampal slice cultures. J Physiol 507:237-247. doi 10.1111/j.1469-7793.1998.237bu.x, PMC2230782.
- Preparation: rat hippocampal slice cultures, paired recordings of monosynaptically connected CA3 pyramidal cells. Read: Results.
- Burst pairing (Results): "this pairing was repeated 15-50 times at 0.3 Hz" and "unitary CA3-CA3 EPSPs were potentiated to 319 ± 75 % of the control EPSP amplitude (n = 16 pairs)."
- Single spike pairing (Results): "lasting potentiation was induced following fifty to eighty repetitions of this pairing protocol" with a 15 ms delay, "potentiated by this procedure to 155 ± 26 % of the control amplitude (n = 6 pairs)."
- Synchrony depresses (Results): "repeatedly (× 100) eliciting pre- and postsynaptic action potentials in perfect synchrony at 0.3 Hz resulted in a depression in the amplitude of the unitary EPSP to 71 ± 3 % of the control amplitude (n = 3 pairs)."
- What it gives the model: the fewest pairings that potentiated a single CA3 to CA3 connection is 15 to 50, using a postsynaptic burst of five to twelve spikes, which is close to what a plateau gives. At 0.3 Hz that takes 50 s or more, so one 1 to 3 s viewing holds at most one such pairing.

### Cheng S, Frank LM (2008)
New experiences enhance coordinated neural activity in the hippocampus. Neuron 57:303-313. doi 10.1016/j.neuron.2007.11.035, PMC2244590.
- Preparation: four rats, tetrodes in CA1, alternation maze with one new and one familiar arm, three days. Read: Results and Discussion.
- Effect (Results): "Novel arm cell pairs had higher excess correlation on day 1 (rank-sum test, n = 78, p = 1.8×10-4) and day 2 (n = 22, p = 0.035), but not on day 3". Source of the effect: "removing spiking during HFEs abolished the difference in excess correlation", where high frequency events (HFEs) are ripple-band events including low amplitude ones, which "took up less than 2% of the time spent on the track".
- Why (Results): "the increased spiking rate of novel arm cells during HFEs was due to an increased probability of being active during HFEs".
- Authors' reading (Discussion): "CA3 is the most likely source of the patterned input that drives CA1 HFEs", and "plasticity between CA3 and CA1 requires multiple CA3 before CA1 spike pairings".
- What it gives the model: after new experience, cells that coded it are more likely to fire in ripple events in the same session, which gives repeated co-activation after the experience. Values are from CA1 and over whole sessions; no CA3 rate or effect on CA3 to CA3 synapses is given.

### Silva D, Feng T, Foster DJ (2015)
Trajectory events across hippocampal place cells require previous experience. Nat Neurosci 18:1772-1779. doi 10.1038/nn.4151, PMC6095134 (author manuscript).
- Preparation: four rats, 40 tetrodes in dorsal CA1, three new linear tracks per day, "30-45 min each"; "rats did not experience the same track twice." NMDA receptor blocker D-CPPene in some sessions. Read: Results, Methods and figure legends.
- Before experience (figure legend): "No significant trajectory events (lower left quadrant) of Track 1 experience were detected during Sleep 1, but were present during Run 1."
- Blocker during the run (Results): "in the presence of D-CPPene in Runs 2 and 3, trajectory events were not observed, indicating that despite exhibiting relatively normal place fields, place cells were unable to organize in a sequential pattern". Figure 4 title: "NMDAR Antagonism Spares Place Fields But Abolishes Replay".
- Earlier memory under the blocker (Results): "trajectory events were observed under the blockade of NMDAR-dependent synaptic plasticity, for behavioral episodes experienced prior to the blockade."
- What it gives the model: replay of a new track appears within its first session and needs NMDA receptor dependent plasticity during that session. Replay is therefore a readout of plasticity made during the experience. The exposure is 20 to 30 laps, not one viewing.

### Jadhav SP, Kemere C, German PW, Frank LM (2012)
Awake hippocampal sharp-wave ripples support spatial memory. Science 336:1454-1458. doi 10.1126/science.1217230, PMC4441285 (author manuscript).
- Preparation: rats on a W-track, "two 15-min sessions" per day "for a total of 8 days"; SWRs detected in CA1 and cut short by stimulation "within 25 ms of SWR onset".
- Effect (main text): "SWR disruption animals were impaired on the outbound component of the task as compared to controls", while "SWR disruption animals performed normally in the inbound component of the task".
- Place fields kept (main text): "SWR disruption: n = 108 place cells, mean correlation = 0.80 ± 0.02; control stimulation: n = 96 cells, mean correlation = 0.81 ± 0.02".
- What it gives the model: removing awake SWRs slows learning of a rule that links recent past to the next choice, over days. It does not test one-exposure memory or CA3 to CA3 synapses.

## Abstract only, not usable as a source

No number in this file comes from these papers. Each DOI matches its Crossref record.

- **Rutishauser U, Mamelak AN, Schuman EM (2006).** Single-trial learning of novel stimuli by individual neurons of the human hippocampus-amygdala complex. Neuron 49:805-813. doi 10.1016/j.neuron.2006.02.015. Not in PubMed Central. The abstract reports novelty and familiarity neurons after one exposure that keep the memory for 24 hours. Jutras and Buffalo (2010, Discussion) cite that "20% of neurons differentiated between novel and familiar stimuli".
- **Nakazawa K, Sun LD, Quirk MC, Rondi-Reig L, Wilson MA, Tonegawa S (2003).** Hippocampal CA3 NMDA receptors are crucial for memory acquisition of one-time experience. Neuron 38:305-315. doi 10.1016/S0896-6273(03)00165-X. Not in PubMed Central. The abstract reports that mice lacking NMDA receptors in CA3 pyramidal cells are impaired at learning a new platform location in one trial and normal with familiar locations. This is the most direct test of one-exposure storage in CA3 found, and it supports the requirement for CA3 plasticity.
- **Foster DJ, Wilson MA (2006).** Reverse replay of behavioural sequences in hippocampal place cells during the awake state. Nature 440:680-683. doi 10.1038/nature04587. Closed access. The abstract reports replay "immediately after spatial experience" in reverse order.
- **Bains JS, Longacher JM, Staley KJ (1999).** Reciprocal interactions between CA3 network activity and strength of recurrent collateral synapses. Nat Neurosci 2:720-726. doi 10.1038/11184. Closed access. The abstract reports that synchronous CA3 network activity in slices strengthened active recurrent synapses.
- **Li Y, Briguglio JJ, Romani S, Magee JC (2024), Cell version** of the preprint above. doi 10.1016/j.cell.2024.09.041. The publisher page could not be opened; its numbers may differ from the preprint.

## Summary for the model

| Quantity | Recorded value | Preparation | Source |
|---|---|---|---|
| Units responding on first viewing that also respond on repeat | 48 of 69 (70%); overlap 48 of 84 responsive units (57%) | Monkey, all hippocampal subfields, one viewing of about 2.3 s, repeat a median 8.1 s later, averaged over 200 pictures, in vivo | Jutras 2010 |
| Units whose rate differs between first and repeat viewing | 30 of 84 visually responsive (36%) | Monkey, same task | Jutras 2010 |
| CA3 ensemble overlap, same box twice | Similarity score 0.81 ± 0.03 (CA1 0.76 ± 0.10); chance-corrected, normalized to smaller ensemble | Rat, first visit of 6 min, second visit 20 min later, Arc catFISH, 4 rats | Vazdarjanova 2004 |
| Share of CA3 cells active in a context | About 18% (CA1 about 35%) | Rat, 6 min exposure | Vazdarjanova 2004 |
| Place fields present on the first lap of a new track | CA3 9% of 532 fields; CA1 30% of 1712 | Mouse, virtual track, first session of at least 35 laps, calcium imaging | Dong 2021 |
| CA3 fields returning next day | Correlation 0.70 ± 0.04 (CA1 0.49 ± 0.02); 72 stable against 94 new CA3 fields on day 2 | Mouse, one prior session of at least 35 laps, 1 day apart | Dong 2021 |
| CA3/DG response to a similar lure | Bias score 0.15 (0 is like a first showing, 1 is like a repeat); CA1 and cortex 0.59 to 0.83 | Human, 1.5 mm fMRI, one prior viewing, lure within about 30 trials | Bakker 2008 |
| CA3/DG response to an exact repeat | Lower than to a first showing; lures differ from repeats (t17 = −5.1 right, −6.5 left) | Human, one prior viewing of 2 s | Bakker 2008; Lacy 2011 |
| Response to a known picture on repeated showing | 87% of first value (n = 51 units) | Human medial temporal lobe, familiar concepts | Ison 2015 |
| Trials to add a new picture to a unit's response | Median 1 (Type 2) and 2 (Type 1); 21 of 51 units | Human medial temporal lobe | Ison 2015 |
| CA3 cells with natural plateaus | 14 of 185 over a recording session | Mouse, head-fixed, treadmill, whole cell, in vivo | Li 2023 preprint |
| Reach of one CA3 plateau in time | About 10 s on each side, symmetric; plasticity in 66 of 78 induced cells | Mouse, in vivo, 5.8 induction trials on average | Li 2023 preprint |
| CA3 to CA3 potentiation, spike pairing, no plateau | 178.0 ± 22.1% (pre then post); 159.3 ± 11.5% (post then pre); half-width 142 ms | Rat acute slice, 300 pairings at 1 Hz | Mishra 2016 |
| CA3 to CA3 unitary potentiation, burst pairing | 319 ± 75% after 15 to 50 pairings at 0.3 Hz | Rat slice culture | Debanne 1998 |
| CA3 to CA3 unitary potentiation, single spike pairing | 155 ± 26% after 50 to 80 pairings at 15 ms | Rat slice culture | Debanne 1998 |
| CA3 to CA3 change, exactly synchronous spikes | Depressed to 71 ± 3% after 100 pairings | Rat slice culture | Debanne 1998 |
| Ripple-band co-activation of cells coding new places | Higher than familiar on days 1 and 2, not day 3; events under 2% of track time | Rat CA1, whole sessions, in vivo | Cheng 2008 |
| Replay of a new track | Present during first session; absent under NMDA receptor block during the run | Rat CA1, 20 to 30 laps, in vivo | Silva 2015 |
| Awake SWR disruption | Slower learning of the alternation rule; place fields unchanged (0.80 against 0.81) | Rat CA1, 8 days, in vivo | Jadhav 2012 |

What could strengthen about 80% of a pattern's connections in one viewing. Several plateaus within one viewing would not widen reach, because one plateau already changes inputs over about 10 s; the limit is how many of a pattern's cells have a plateau at all, recorded as 14 of 185 cells per session. Replay between study and test does repeat co-activation of newly active cells, and could supply the 15 to 50 pairings that Debanne and colleagues needed, but every replay value found is from CA1 and over sessions of minutes, and none measures CA3 to CA3 change. Potentiation without a plateau needs 15 to 300 pairings, far more than one viewing holds. One-shot CA3 plasticity in vivo is the BTSP of Li and colleagues, which acts on one event but was seen in only 8% of cells. None of the four, as recorded, reaches 80% after one viewing.

Evidence for and against one-shot completion in CA3. For: after one viewing, monkey hippocampal units and human CA3/DG respond differently to a repeat than to a first showing, and 70% of units responsive on first viewing respond again; CA3 ensembles overlap at 0.81 after one 6 minute visit; deleting CA3 NMDA receptors impairs one-trial place learning (abstract only). Against: only 9% of CA3 place fields form on the first lap of a new track; human CA3/DG treats a similar lure like a new item (bias 0.15), which is separation and not completion; and replay of a new track needs plasticity during several minutes of running.

Unmeasured. No source read here gives the share of a CA3 ensemble active at first viewing that returns at a second viewing of 1 to 3 s. No source gives the probability that a CA3 cell has a plateau during one viewing, the share of a cell's recurrent inputs changed by one plateau, or the CA3 plateau rate per second. No study measured CA3 to CA3 potentiation from replay, or blocked replay between one viewing and a test of it.
