# How much CA3 recurrent synapses strengthen per postsynaptic spike: adult and warm sources

The CA3 model binds a memory only if r · s · √n ≥ 5.1 (`docs/f5_binding_chain.md`). Here r is the strengthening of CA3 to CA3 recurrent synapses per postsynaptic spike, as a fraction of baseline; s is spikes per viewing (about 6 to 14); n is the recurrent synapses a cell receives from its own memory (116 to 430 at human counts). Binding holds across that whole range only if r is about 4.9% per spike, a value read from juvenile rat slices at 25 °C (Hunt and colleagues 2013). This file collects what adult animals, warm slices and few-spike protocols say about r.

Terms. The recurrent synapses are also called associational/commissural (A/C) synapses. Long-term potentiation (LTP) is a lasting rise in synaptic strength, given here as percent of baseline. A field recording averages the response of many synapses; a unitary recording measures one connection between two identified cells. Theta-burst stimulation (TBS) delivers short high-frequency bursts at about 5 Hz. High-frequency stimulation (HFS) delivers trains at 100 Hz. Spike pairing repeats one presynaptic input with one or more postsynaptic spikes. Per-spike values below are our arithmetic: percent LTP divided by the postsynaptic spikes in the protocol.

## 1. Short answer

No paper read gives r for an adult animal, in vivo or in a warm slice, with a known spike count. The values that exist are these.

**Warm slices with a known spike count (juvenile or cultured tissue):**
- Mishra and colleagues 2016, rat slices from postnatal day 21 to 29 at about 33 °C: 202.2% after 300 single-spike pairings, so (202.2 − 100) / 300 = **0.34% per spike**.
- Debanne and colleagues 1998, unitary CA3 to CA3 pairs in slice cultures at 32 °C: 155% after 50 to 80 single-spike pairings, so 55 / 80 to 55 / 50 = **0.69% to 1.1% per spike**.

Both protocols run past the point where LTP stops growing, so both are lower bounds on the strengthening from the first few spikes.

**Adult tissue, total only, spikes not counted:**
- Yang and colleagues 2013, 6-month-old rats, slices at 30 °C, field recording: 122.67% after four TBS epochs, a total of **0.23** of baseline. In aged rats one TBS epoch already gave the maximum (129.3%, then 129.5% after a second epoch), a ceiling near **0.29**.
- Ballesteros and colleagues 2012, adult rats under isoflurane, in vivo, field: +74 ± 54% (n = 4) one hour after two 1 s trains at 100 Hz, a total of **0.74**. The same paper lists 78% under pentobarbital from earlier work.

**Where these sit in the table of needed spikes** (s ≥ 5.1 / (r √n), from `docs/f5_binding_chain.md`):

| r per spike | Source | n 430 (2% share) | n 215 (1%) | n 116 (0.54%) |
|---|---|---|---|---|
| 0.34% | Mishra 2016, 33 °C | 72 | 102 | 139 |
| 0.69% | Debanne 1998, 32 °C, 80 pairings | 36 | 50 | 69 |
| 1.1% | Debanne 1998, 32 °C, 50 pairings | 22 | 32 | 43 |
| 1.86% | Hunt 2013, same protocol with mossy NMDA receptors half blocked | 13 | 19 | 26 |
| 4.9% | Hunt 2013, control | 5.0 | 7.1 | 9.8 |

Against recorded s of 6 to 14, every warm value with a counted spike number fails at every n. These warm values come from long protocols, though, so they understate the first spikes.

**The total after a brief episode is the better test.** The condition needs a total r · s of at least 5.1 / √n: 0.246 at n 430, 0.348 at n 215 and 0.474 at n 116. The adult slice ceiling of 0.23 to 0.29 reaches only the first, and only at saturation. The adult in vivo total of 0.74 reaches all three, but it follows 200 stimuli at 100 Hz, and the four animals vary widely. No adult source gives the total after a natural episode of 5 to 15 spikes.

The adult and warm sources do not support 4.9% per spike. They support a different picture: strengthening needs a threshold amount of activity, then reaches its ceiling within one brief burst protocol. Whether a 5 to 15 spike natural episode crosses that threshold is unmeasured. If it does, the adult ceiling (0.23 to 0.29 in slices, 0.74 in vivo) is what the model should use in place of r · s.

## 2. Dose-response shape

No paper read measures recurrent LTP against a graded number of spikes or bursts. The pieces fit a threshold followed by early saturation, not a linear rise:

- **Below threshold, nothing or depression.** Fifty single postsynaptic spikes paired with input gave no LTP (+2.2%, Brandalise 2016, already in `ca3_one_exposure_binding.md`). Perfectly synchronous single spikes, repeated 100 times, depressed unitary CA3 to CA3 responses to 71 ± 3% (Debanne 1998). Fewer than about 6 dendritic NMDA spikes in a protocol gave no LTP; about 10 gave +42% (Brandalise 2014 and 2016, already in that file). In awake adult rats, 2 trains of 100 pulses at 100 Hz gave only a decaying potentiation unless the rat explored a new holeboard during the trains (Hagena 2011).
- **Saturation within one brief protocol.** In adult slices one TBS epoch (10 bursts of 4 stimuli) nearly saturated A/C LTP; a second epoch added nothing (Yang 2013).
- **Not saturated by 50 to 80 single spikes.** After 50 to 80 single-spike pairings gave 155%, 50 to 80 further burst pairings added 71 ± 27% (n = 3; Debanne 1998).
- **Spike count does not set the size.** In Hunt 2013, two groups fired the same number of spikes (14.5 ± 2.2 and 14.8 ± 1.5) yet potentiated to 127% and 173%, depending only on whether mossy fibre NMDA receptors were partly blocked. So percent per spike is not a constant of the synapse.
- **All or none at single connections.** Of 21 unitary CA3 to CA3 connections, 6 (29%) could not be potentiated by 30 to 100 burst pairings; others rose up to 13-fold. Field responses never exceeded 250% (Debanne 1999).

These results argue against "percent per spike times spikes". A rule closer to the recordings is a step: no change below a threshold count of bursts or dendritic events, and a ceiling above it, with about a quarter of connections not plastic.

Raising the temperature changes the size little. Mishra 2016 found STDP of similar size and shape at about 22 and 33 °C (202.2% at 33 °C against 178% at 22 °C). Kobayashi and Poo 2004 found 177.3% near body temperature against 172.8% at 24 to 26 °C (Supplemental Figure S1, already in `ca3_one_exposure_binding.md`).

Older animals show a lower field ceiling, but the comparison crosses laboratories and protocols: juvenile slices give 145% to 173% (Kobayashi 2004), adult 6-month slices 122.67%, and 24-month slices 120% (Yang 2013). Within one study, 6 and 24 months did not differ.

## 3. Papers

### Yang S, Megill A, Ardiles AO, Ransom S, Tran T, Koh MT, Lee HK, Gallagher M, Kirkwood A (2013)
Integrity of mGluR-LTD in the associative/commissural inputs to CA3 correlates with successful aging in rats. J Neurosci 33:12670-12678. doi 10.1523/JNEUROSCI.1086-13.2013, PMC3728684. DOI checked on Crossref.
- How read: full text in PubMed Central through the browser (Methods, Results, Discussion).
- Animals (Methods): "6 months (young) or 24 months (aged) of age".
- Temperature and protocol (Methods): "ACSF (30 ± 0.5°C, 2 ml/min)"; "NMDAR-dependent LTP (NMDAR-LTP) was induced by four theta burst stimulation (TBS; 10 trains of four pulses burst at 100 Hz; 200 ms interburst interval) delivered at 0.1 Hz". Calcium 2.5 mM. LTP measured "50–60 min after conditioning stimulation".
- Size (Results): "Y: 122.67 ± 2.23%, n = 46 slices, 15 rats; AU: 120.31 ± 2.56%, n = 56 slices, 18 rats; AI: 120.17 ± 2.11%, n = 36 slices, 9 rats".
- Saturation (Results): "following an initial TBS epoch that produced substantial LTP (129.3 ± 4.9% at 30 min, n = 6), a second TBS epoch did not result in further LTP (129.5 ± 4.3".
- Value: total 0.23 of baseline (field, adult), ceiling about 0.29; postsynaptic spikes not recorded.
- Grade B for the adult warm total (adult rats, 30 °C, large n, A/C isolation checked pharmacologically). C as r, since spikes are unknown and the measure is a field average.

### Ballesteros JJ, Sikorski, Orfila, Martinez, and colleagues (2012)
Effects of inhaled anesthetic isoflurane on long-term potentiation of CA3 pyramidal cell afferents in vivo. Int J Gen Med, first page 935. doi 10.2147/IJGM.S30570, PMC3508563. DOI checked on Crossref (first four author surnames and first page from Crossref; volume not given there).
- How read: full text from Europe PMC (Methods, Results, Table 2).
- Animals and protocol (Methods): "Adult male Sprague Dawley™ rats (275–299 g"; "LTP was induced by two 100-Hz, 1-second trains delivered at an intensity sufficient to evoke 50% of the maximal response".
- Size (Results): "LTP was induced in animals treated with isoflurane, under Ringer's solution (+74% ± 54%), while LTP was blocked when CPP was applied before HFS". Table 2 lists cCA3 "Ringer's +74% ± 54% 78%", the second number from sodium pentobarbital studies the paper cites. Group size n = 4.
- Value: total 0.74 of baseline after 200 stimuli, 1 h after; postsynaptic spikes unknown.
- Grade C. Adult in vivo, the preparation wanted most, but n = 4 with an sd of 54%, the commissural stimulus may recruit other inputs, field only, and spikes are not counted.

### Mishra RK, Kim S, Guzman SJ, Jonas P (2016)
Symmetric spike timing-dependent plasticity at CA3-CA3 synapses optimizes storage and recall in autoassociative networks. Nat Commun 7:11552. doi 10.1038/ncomms11552, PMC4869174. DOI checked on Crossref. Read earlier for `one_shot_completion.md`; reopened here for the warm result.
- How read: full text from Europe PMC, Results and Methods searched for temperature, saline and age.
- Warm result (Results): "At near-physiological temperature (∼33 °C), the maximal amount of LTP (202.2±25.3% for Δ t =+10 ms; 6 cells) and the shape of the curve were comparable (half-duration 133 ms".
- Protocol (table footnote): "The pairing protocol consisted of 300 repetitions of a single presynaptic stimulation paired with a postsynaptic AP at different time intervals at 1 Hz." Saline 2 mM calcium, 1 mM magnesium. Age (Discussion): "postnatal day 21–29".
- Value: 0.34% per spike at 33 °C (300 spikes); 0.26% at 22 °C from 178%.
- Grade B. Recurrent synapses, warm, spike count exact; juvenile rats, n = 6, and 300 pairings far exceed a natural episode, so per spike is a floor.

### Debanne D, Gähwiler BH, Thompson SM (1998)
Long-term synaptic plasticity between pairs of individual CA3 pyramidal cells in rat hippocampal slice cultures. J Physiol 507:237-247. doi 10.1111/j.1469-7793.1998.237bu.x, PMC2230782. DOI checked on Crossref.
- How read: full text in PubMed Central through the browser.
- Preparation (Methods): cultures from "5- to 7-day-old rat pups", kept 2 to 4 weeks; recordings in "warmed (32°C) saline", calcium 2.8 mM.
- Burst pairing (Results): "single presynaptic action potentials were paired with long bursts of five to ten postsynaptic action potentials ... repeated 15-50 times at 0.3 Hz"; "unitary CA3-CA3 EPSPs were potentiated to 319 ± 75 % of the control EPSP amplitude (n= 16 pairs)". The Figure 2 legend gives 30 to 80 repetitions and 7 to 12 spikes.
- Single spikes (Results): with the postsynaptic spike 15 ms after the presynaptic one, "lasting potentiation was induced following fifty to eighty repetitions"; "potentiated by this procedure to 155 ± 26 % of the control amplitude (n= 6 pairs). The potentiation was long lasting (> 10 min, Fig. 2C), but not saturating. An additional fifty to eighty synchronous pairings ... resulted in a potentiation of a further 71 ± 27 % (n= 3 pairs)."
- Synchronous single spikes (Results): "repeatedly (× 100) eliciting pre- and postsynaptic action potentials in perfect synchrony at 0.3 Hz resulted in a depression ... to 71 ± 3 %".
- Value: 0.69% to 1.1% per spike for single spikes; 0.44% to 2.9% per spike for bursts (219% over 75 to 500 spikes, our arithmetic from the stated ranges).
- Grade B. Unitary recurrent connections, 32 °C, spike counts bounded; slice cultures from newborn pups, small n, LTP measured at 10 min.

### Debanne D, Gähwiler BH, Thompson SM (1999)
Heterogeneity of synaptic plasticity at unitary CA3-CA1 and CA3-CA3 connections in rat hippocampal slice cultures. J Neurosci 19:10664-10671. doi 10.1523/JNEUROSCI.19-24-10664.1999, PMC6784957. DOI checked on Crossref.
- How read: full text in PubMed Central through the browser.
- Protocol (Methods): "repeatedly pairing (30–100 times) presynaptic stimulation with a postsynaptic burst of 5–12 action potentials"; recordings at 32 °C.
- Non-plastic share (Results): "Potentiation of unitary EPSPs to >110% of the control amplitude could not be induced in 11 of 45 cell pairs (5 of 24 unitary CA3–CA1 EPSPs and 6 of 21 unitary CA3–CA3 EPSPs)".
- Range (Results): "Potentiation of multi-unitary EPSPs never exceeded 250% of the control amplitude in CA1 or CA3 cells ... potentiation of unitary EPSPs to as much as 1300% of the control amplitude was observed".
- Value: 29% of CA3 to CA3 connections not potentiable (6 of 21).
- Grade B for the share (unitary, 32 °C); cultured tissue, and the authors read some failures as connections already at their ceiling.

### Hunt DL, Puente N, Grandes P, Castillo PE (2013)
Bidirectional NMDA receptor plasticity controls CA3 output and heterosynaptic metaplasticity. Nat Neurosci 16:1049-1059. doi 10.1038/nn.3461, PMC3740388. DOI checked on Crossref. Read for `ca3_binding_share.md`; reopened here for the conditions behind the 4.9% value.
- How read: full text in PubMed Central through the browser (Results, Figure 7 and 8 legends).
- Protocol (Results): "A tetanus consisting of 10 paired bursts (5 pulses, 100 Hz, delivered at 5 Hz) was then applied simultaneously to the MF and AC pathways ... followed by an additional 5 unpaired bursts of AC stimulation".
- Spikes (Results): "MF–on; 14.5 ± 2.2 spikes, n = 10, MF–off 14.8 ± 1.5 spikes, n = 10".
- Size (Figure 7d legend): "MF–on 127 ± 9 % of baseline vs. MF–off 173 ± 17 % of baseline".
- With prior mossy NMDA receptor LTP (Figure 8e legend): "control; 158 ± 7 % of baseline, n = 8, vs. MPEP; 234 ± 22 % of baseline, n = 8". The text says the MPEP group showed less A/C LTP, so the two labels in the legend appear swapped; spikes for these groups are only in a supplementary figure, not read.
- Temperature: the mossy NMDA receptor results were repeated at 32 °C ("Similar results were obtained at 32°C"); the A/C LTP experiments were not reported at 32 °C. Animals 17 to 30 days old (from `ca3_binding_share.md`).
- Value: 4.9% per spike (73 / 14.8) in the control group; 1.86% (27 / 14.5) with mossy NMDA receptors partly blocked, at the same spike count.
- Grade B for the LTP values; C as r, because equal spike counts gave a 2.6-fold difference in LTP.

### Hagena H, Manahan-Vaughan D (2011)
Learning-facilitated synaptic plasticity at CA3 mossy fiber and commissural-associational synapses reveals different roles in information processing. Cereb Cortex 21:2442-2449. doi 10.1093/cercor/bhq271, PMC3183418. DOI checked on Crossref.
- How read: full text in PubMed Central (Methods, Results, Discussion).
- Protocol (Methods): "A strongly decremental and nonpersistent form of synaptic potentiation was elicited using high-frequency stimulation (HFS) consisting of 2 trains of 100 pulses at 100 Hz." Implanted rats 7 to 8 weeks old at surgery, recorded awake.
- Result (Results): "When an empty hole board was inserted into the recording chamber a simultaneous application of sHFS significantly facilitated LTP compared with stimulation with sHFS alone (ANOVA, F_1,27 = 15.01; P < 0.001; n = 7 in both groups)." The sizes are in Figure 9 only.
- Value: none in the text. Shape: in awake adults the same weak tetanus fails or succeeds depending on novelty.
- Grade C for a number (figures only, spikes unknown); B for the threshold being state dependent in awake adult rats.

### Hagena H, Manahan-Vaughan D (2013)
Differentiation in the protein synthesis-dependency of persistent synaptic plasticity in mossy fiber and associational/commissural CA3 synapses in vivo. Front Integr Neurosci 7:10. doi 10.3389/fnint.2013.00010, PMC3585440. DOI checked on Crossref.
- How read: full text in PubMed Central.
- Protocol (Methods): "4 bursts of 100 pulses at 100 Hz, with a 5 min interburst interval"; "Animals participating in LTP experiments had a minimum age of 12 weeks, as we observed that application of HFS in younger animals causes epileptiform seizures."
- Result (Results): "HFS applied to animals that received vehicle-injection resulted in LTP that lasted for over 24 h." Sizes are in figures only.
- Grade C for a number. It confirms A/C LTP lasting more than 24 h in awake adult rats after 400 stimuli.

### Already in other files, used above
- Kobayashi K, Poo MM (2004), doi 10.1016/S0896-6273(03)00873-0: 1.02% and 2.13% per spike at 24 to 26 °C; near body temperature 177.3% against 172.8%. See `ca3_one_exposure_binding.md`. DOI rechecked on Crossref.
- Brandalise F, Gerber U (2014), doi 10.1073/pnas.1317667111, and Brandalise F and colleagues (2016), doi 10.1038/ncomms13480: event thresholds at 34 °C. See `ca3_one_exposure_binding.md`. DOIs rechecked on Crossref.

## 4. Leads, abstract only

- **Inglebert Y, and colleagues (2020).** Synaptic plasticity rules with physiological calcium levels. Proc Natl Acad Sci USA. doi 10.1073/pnas.2013663117, PMC7777146. Abstract: at CA3 to CA1 synapses, single pre and post spike pairs "are unable to induce any synaptic modification in 1.3 and 1.5 mM calcium", and plasticity returns only with postsynaptic bursts or high firing rates. Every slice value above used 2 to 2.8 mM calcium, so single-spike values may overstate the in vivo rule. Open in PubMed Central; the next one to read.
- **Wójtowicz T, Mozrzymas JW (2013).** Matrix metalloprotease activity shapes the magnitude of EPSPs and spike plasticity within the hippocampal CA3 network. Hippocampus 24:135-153. doi 10.1002/hipo.22205. Abstract: A/C LTP in rats 30 to 60 days old, with "analysis of LTP saturation with multiple single (1× 100 Hz) or packed (4× 100 Hz) trains". This is the nearest train-number dose-response found; not opened.
- **Rauš Balind S, and colleagues (2026).** Distinct types of dendritic Ca2+ spikes in CA3 pyramidal neurons associated with neuronal activity changes during navigation. Sci Adv. doi 10.1126/sciadv.aec6015. Abstract: in mice running a virtual track, CA3 dendritic plateaus "only occasionally induced new place fields". Bears on whether a natural event crosses the threshold in vivo.
- **Moody TD, and colleagues (1998).** Brain Res 794:75-79. doi 10.1016/S0006-8993(98)00217-0. Abstract: 5 Hz stimulation for 30 s or 3 min, with or without a beta-adrenergic agonist, "failed to induce LTP at associational-commissural (assoc-com) fiber synapses", while it potentiated CA1. A threshold point for theta-rate single pulses.
- **Zalutsky RA, Nicoll RA (1992).** Neurosci Lett 138:193-197. doi 10.1016/0304-3940(92)90503-Y. Abstract: A/C LTP "shows clear cooperativity", meaning a threshold number of co-active inputs.
- **Nomura T, and colleagues (2023).** J Neurosci 43:7913-7928. doi 10.1523/JNEUROSCI.1259-23.2023, PMC10669804. Abstract: lower SK channel activity "lowered the threshold for the induction of LTP of the associational-commissural synapses". Europe PMC served no text; may contain an induction-strength series in mice.
- **Martinez CO, and colleagues (2002).** Brain Res. doi 10.1016/S0006-8993(02)02598-2. In vivo CA3 LTP among extrinsic afferents in anaesthetised rats; closed access, abstract does not give A/C values.
- **Larson J, Munkácsy E (2015).** Theta-burst LTP. Brain Res 1621:38-50. doi 10.1016/j.brainres.2014.10.034, PMC4411212. Abstract: in CA1, "A single burst is insufficient for LTP induction" and bursts at about 5 Hz give maximal LTP. A burst-number dose-response for CA1, not CA3; Europe PMC served no text.

## 5. Unknowns

- r, or the total, after a natural episode of 5 to 15 spikes in an adult animal. No source counts postsynaptic spikes in adult tissue.
- Whether one viewing crosses the induction threshold. The thresholds recorded are about 6 to 10 dendritic NMDA spikes (slice), one TBS epoch (adult slice) and a novelty-dependent weak tetanus (awake adult). None is stated as spikes per natural event.
- The adult ceiling. Field values disagree: 0.23 to 0.29 in adult slices against 0.74 in vivo (n = 4). Whether inhibition, calcium or stimulus spread explains the gap is unread.
- How a field percent maps onto the model's mean extra input per synapse when about 29% of connections are not plastic and the rest rise unevenly.
- The labels in Hunt 2013 Figure 8e and the spike counts for those groups (supplementary figure, not read).
