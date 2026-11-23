# Granule cells firing in one theta cycle number about 0.02%, far below the 2% active over minutes

The dentate gyrus (DG) is the hippocampal region whose granule cells send their axons, the mossy fibres, to the pyramidal cells of region CA3. A mossy input raises a CA3 cell's membrane potential by an excitatory postsynaptic potential (EPSP), and the same axons excite local inhibitory cells that inhibit the CA3 cell a few milliseconds later, producing an inhibitory postsynaptic potential (IPSP); that second path is feedforward inhibition. CA3 pyramidal cells that carry the spine clusters mossy terminals contact are called thorny cells. While an animal moves, hippocampal activity follows theta, a 4 to 12 Hz rhythm, so one cycle at 8 Hz lasts 125 ms. The model that uses these values gives each CA3 cell 280 mossy inputs, lets 2% of granule cells fire at study (a share of cells active over minutes of exploration), and treats each input as a 9.6 mV EPSP scaled by 0.756. That arithmetic puts about 5.6 active inputs and 40 mV on every CA3 cell, so nearly all of them fire; for only 2% of CA3 cells to fire, 0.007% to 0.04% of granule cells can be active at once (`results/diagnostics_20261123/backward_mossy.json`).

The sources read here show where that arithmetic departs from measurement. Calcium imaging in running mice gives 0.10 events per granule cell per minute, which is about 0.021% of granule cells per 125 ms theta cycle, inside that 0.007% to 0.04% range. Recordings with tetrodes (four-wire electrodes) give at most about 0.4% to 0.7% per cycle, and those denominators leave out cells that never fired. Three further facts change how the model's inputs should be read. The 280 inputs per human CA3 cell are not in the preprint of the Watson and colleagues paper the figure is credited to; the preprint gives about 220 for humans and about 50 for mice. Zucca and colleagues 2017, who lit granule cells carrying a light-gated channel in anaesthetised mice, report EPSPs that are averages over all sweeps from a lit group of 4 to 31 granule cells, measured in different cells from the spike probabilities the model pairs them with to fit each CA3 cell's distance to firing threshold. And the 9.6 mV unitary EPSP (the response to one granule cell's spike) was recorded with inhibition intact, in slices where feedforward inhibition starts about 2.2 ms after excitation and does little to the excitatory peak.

All values, quotes and locations are in `dg_ca3_in_vivo.json` (one entry per value). Rows marked "computed" are arithmetic on the sources, not values the sources report.

## Mossy inputs per CA3 pyramidal cell

| Value | Species, preparation | Source and location |
|---|---|---|
| Most thorny cells receive about 50 mossy axons (15 or more); 24% receive none or few; 2% over 100; maximum close to 300 | Mouse, electron-microscopy reconstruction, one animal, 636 cells | Zheng and colleagues 2026, Results, Fig. 2e |
| Human about 220, mouse about 50 granule-cell inputs per CA3 cell; 0.0015% and 0.011% of granule cells | Human and mouse, thorny dendrite length times bouton density | Watson and colleagues 2024 preprint v1, Results, Fig. 6E |
| One granule cell contacts 11 to 15 CA3 pyramidal cells; 12.3 ± 0.9 large terminals per axon (range 10 to 18) | Rat, in-vivo labelling of single granule cells | Acsády and colleagues 1998, Abstract and Results |
| Computed: 460,000 granule cells × 12.3 / 110,000 CA3 cells = 51 inputs per mouse CA3 cell (42 to 75) | Mouse counts with rat divergence | Watson preprint counts; Acsády 1998 |

The human value of 280 was not found. The journal version of the Watson paper is open access but its publisher's site refused automated requests, so 280 is unverified. Amaral, Ishizuka and Claiborne 1990 had no readable full text; Zheng and colleagues cite it as the rat estimate their mode of about 50 matches.

## Granule cells active per event

| Value | Species, preparation | Source and location |
|---|---|---|
| 3 of 8 awake granule cells fired; 0 of 5 anaesthetised. Of firing events, 35% single spikes and 65% bursts of 3.3 spikes | Rat, whole-cell in vivo | Pernía-Andrade and Jonas 2014, Results, Fig. 2E,F |
| 27 of 190 sampled cells active (about 14%, an overestimate); single firing location in 8 of 11 | Rat, juxtacellular (electrode just outside the cell), freely moving | Diamantaki and colleagues 2016, Results, Fig. 2F, Fig. 3 |
| 9% of detected granule-layer cells active in a given environment; 25 of 37 silent in all four | Rat, tetrodes, 15 to 20 min sessions | GoodSmith and colleagues 2017, Results, Fig. 2A |
| Identified granule cells have one field each, peak 6.44 ± 1.25 Hz | Rat, juxtacellular, 8 cells | GoodSmith and colleagues 2017, Results, Fig. 5 |
| Granule cells in active sessions: mean 0.96 ± 0.19 Hz, peak 10.04 ± 2.48 Hz | Rat, tetrodes | GoodSmith and colleagues 2019, Results |
| Mature granule cells: 0.10 ± 0.01 calcium transients per min while running | Mouse, two-photon imaging | Danielson and colleagues 2016, Fig. S2 legend |
| DG place cells per experiment: 30.50 familiar, 16.42 novel, of about 500 neurons imaged | Mouse, two-photon imaging | Hainmueller and Bartos 2018, Results |
| Computed: 0.10 per min × 0.125 s = 0.021% of granule cells per theta cycle | From Danielson 2016, 8 Hz theta (Diamantaki 2016) | |
| Computed: 9% × 0.96 Hz × 0.40 events per spike × 0.125 s = 0.43% per cycle (0.67% with 14% active) | From GoodSmith 2017 and 2019, Pernía-Andrade 2014 | |

No source reports the share of granule cells firing in one theta cycle, one pass through a field, or one new object; the computed rows are the closest estimates. The imaging estimate is low because imaged cells include silent ones and a transient may be a whole burst; the tetrode estimate is high because cells that never fired are not in its denominator.

## Transmission from one granule cell in a living animal

Henze, Wittner and Buzsáki 2002 is the only study that drove single granule cells in vivo; its full text could not be read legally, so no number is recorded. Its abstract states that single spikes "generally failed to discharge" CA3 pyramidal cells or interneurons, that trains discharged both, and that the target's discharge probability rose with the granule cell's rate. No in-vivo or anaesthetised unitary mossy EPSP was found in any text read. The nearest values come from slices: a single unitary EPSP of 9.6 ± 2.4 mV fired the CA3 cell with probability 0.12 ± 0.08 (Vyleta, Borges-Merjane and Jonas 2016, Results, Fig. 1); in slice cultures, unitary transmission failed on 0.98 ± 0.01 of granule-cell spikes at 0.1 Hz (Mori, Gähwiler and Gerber 2007, Results).

## How Zucca and colleagues 2017 measured EPSPs and spike probability

| Question | Answer from the paper |
|---|---|
| Mean over all pulses or over responses? | All pulses: amplitudes are "the peak of the synaptic response obtained from the average trace of all the sweeps" (Methods); the traces shown average "subthreshold synaptic responses" (Fig. 4C legend), so spike sweeps are left out and failures stay in |
| What is averaged across cells? | Mean ± SEM over 7 to 10 cells: 0.18 ± 0.07, 0.48 ± 0.13, 0.89 ± 0.29, 1.69 ± 0.36 mV at 0.05, 1, 3, 10 Hz (Results, Fig. 4D). Per-cell values appear only in the Fig. 4D scatter |
| Spike probability per pulse? | Yes, within 30 ms of each pulse, mean ± SEM over juxtacellularly recorded cells: 1.7 ± 1.7% (n = 4), 3.6 ± 0.8%, 5.7 ± 2%, 18.1 ± 2.8% (n = 7) (Results, Fig. 6E). These are different cells from the EPSP recordings |
| Per-cell spread | 10 Hz raised firing in 7 of 14 pyramidal cells; "a subpopulation of CA3 PCs was not affected". Computed SD across cells from SEM × √n: 0.19 to 0.22 mV at 0.05 Hz, 0.95 to 1.14 mV at 10 Hz |
| Is the input a population? | Yes: 4.5 ± 1.1% of granule cells carried the light-gated channel and an estimated 4 to 31 were lit per pulse (Methods). Computed: those cells contact about 50 to 380 CA3 cells, so a responding cell was either selected for its response or more cells were lit than estimated |
| Feedforward IPSPs | −2.98 ± 0.79, −3.32 ± 0.64, −3.87 ± 1.3, −2.19 ± 0.39 mV at 0.05 to 10 Hz, lasting 119.1 ± 14.6 ms at 1 Hz. At 0.05 Hz the response "consisted predominantly of an IPSP, and in most instances EPSPs could not be detected" |
| Other | Isoflurane anaesthesia; EPSP latency 5.1 ± 0.7 ms and duration 19.2 ± 5.7 ms; CA3 membrane potential −57 ± 1.3 mV; gabazine, a GABA-A receptor antagonist, raised spike probability at 1 Hz from 2.7 ± 0.7% to 34.8 ± 4% |

## Feedforward inhibition in the first milliseconds

In juvenile rat slices, the inhibitory current began 2.2 ± 0.4 ms after the mossy excitatory current, which rose 20% to 80% in 0.63 ± 0.03 ms; the authors conclude that "inhibition would likely have only a modest effect on the peak of the excitatory conductance". Inhibition carried more charge (4.6 ± 1.9 against 1.1 ± 0.3 pC; excitation over inhibition 0.57 ± 0.25 within cells), and blocking it with a GABA-A receptor antagonist left single-spike timing and probability almost unchanged while 3 of 7 cells developed plateau potentials (long depolarisations carrying repeated spikes) (Torborg and colleagues 2010, Results, Figs. 1, 2, 6). The 9.6 mV unitary EPSP was recorded "in the absence of blockers", so inhibition was not removed, though stimulating one bouton may recruit less inhibition than a granule-cell spike would (Vyleta and colleagues 2016, Methods and Discussion). Mori and colleagues 2004 report in their abstract that single granule-cell spikes gave a net inhibitory response in slice cultures; their full text could not be read. In vivo, interneurons fired at 7.2 ± 0.9 ms after the light and pyramidal cells at 6.8 ± 1.6 ms (Zucca and colleagues 2017, Results).

Taken together, slice data say a single mossy EPSP keeps most of its peak in the first 2 ms, and feedforward inhibition cuts its tail and stops prolonged firing. Zucca and colleagues attribute the small in-vivo EPSP at low rates to disynaptic inhibition; averaging in sweeps without a response, from few lit inputs per cell, would also make it small.
