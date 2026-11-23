# Entorhinal cells firing in one theta cycle number 3% to 22% by rate arithmetic, a range that includes a hippocampal model's 6.2%

The entorhinal cortex (EC) is the cortical region that feeds the hippocampus. Its medial part (MEC) holds grid cells, which fire at the corners of a triangular lattice laid over the floor of any room the animal explores; its lateral part (LEC) holds cells that fire near objects, to odours, or at particular times within a trial. Cells in EC layer II, the second of its six layers, send their axons (the perforant path) to the dentate gyrus and to region CA3; layer II stellate cells project to both. While an animal moves, hippocampal and entorhinal activity follows theta, a 4 to 12 Hz rhythm; superficial MEC cells fire at about 8 Hz theta, so one cycle lasts about 125 ms. Recordings below come from tetrodes and silicon probes (electrodes that pick up spikes from nearby cells) and from calcium imaging (a fluorescent signal that rises when a cell fires). The model that uses these values gives each CA3 cell 710 entorhinal inputs and, in one recall cue, makes 6.2% of entorhinal units active, which puts 44 active inputs on an average CA3 cell (`results/diagnostics_20261123/backward_perforant.json`). That 6.2% comes from a vision network's response to a whole picture.

No source read here reports the share of entorhinal cells that fire in one theta cycle or one event. Rates do give an estimate. Superficial MEC cells in foraging mice have median rates of 1.64 and 1.76 Hz, so a recorded cell emits about 0.21 spikes per 125 ms cycle; if every recorded cell counts, at most 20.5% to 22% fire in a cycle. Counting only grid cells (15% to 30% of layer II cells) gives 3.2% to 6.6%. LEC cells have a median rate of 0.6 Hz, or 7.5% per cycle, and 2.75% for the slower half. The model's 6.2% falls inside that range. For the dentate gyrus the same arithmetic gave about 0.02% of granule cells per cycle, far below the 2% the model lets fire (`dg_ca3_in_vivo.md`); entorhinal rates show no gap of that size. Three facts limit these numbers. Tetrodes count only cells that fired, and no text read gives the share of layer II cells that stay silent. Medians run below means, because rates across cells are skewed over 0.001 to 10 Hz. And 39% of rat layer II cells are bursty, firing spike doublets that put two spikes in one cycle, so fewer cells fire than spikes are counted.

All values, quotes and locations are in `ec_in_vivo.json` (one entry per value). Rows marked "computed" are arithmetic on the sources, not values the sources report.

## Medial EC layer II

| Value | Species, preparation | Source and location |
|---|---|---|
| 1236 superficial MEC neurons; 37.9% spatially selective, 15.4% grid cells | Mouse, tetrodes, mostly layer II, foraging in a 70 × 70 cm box | Latuske, Toader and Allen 2015, Results, Fig. 1B |
| Median mean rate 1.76 Hz (bursty cells, n = 410) and 1.64 Hz (non-bursty, n = 406) | Mouse, tetrodes, foraging | Latuske and colleagues 2015, Results, Fig. 3D |
| Theta frequency of spiking 8.32 Hz (bursty) and 8.12 Hz (non-bursty) | Mouse, tetrodes | Latuske and colleagues 2015, Results, Fig. 7E |
| 39.3% of rat layer II cells are bursty (141 of 359) | Rat, silicon probes, reanalysed Mizuseki recordings | Latuske and colleagues 2015, Results, Fig. 9B |
| About 25% of tagged stellate cells and about 30% of layer II cells are grid cells | Mouse, tetrodes, stellate cells identified by light silencing | Rowland and colleagues 2018, Discussion |
| Layer II cells are the most strongly theta-locked EC cells; most fire at low rates, and a minority are phase-precessing grid cells | Rat, silicon probes, open field, track and maze | Mizuseki, Sirota, Pastalkova and Buzsáki 2009, Results, Fig. 3; Discussion |
| "Most principal neurons are silent or fire at low rates, with only a minority of neurons discharging at high frequency at a given time" | Rat, silicon probes | Mizuseki and colleagues 2009, Figure 8 legend |
| Mean rates of principal cells span 0.001 to 10 Hz (491 layer II cells among them) | Rat, silicon probes, waking and sleep | Mizuseki and Buzsáki 2013, Results, Fig. 1 |
| Computed: 1 × 1.64 to 1.76 Hz × 0.125 s = 20.5% to 22% of recorded cells per cycle (18.5% to 19.8% if spikes fell at random) | From Latuske 2015 | |
| Computed: grid cells only, 15.4% or 30% × 0.21 spikes = 3.2% to 6.6% per cycle | From Latuske 2015, Rowland 2018 | |

The grid-cell row uses the median rate of all cells, because no grid-cell rate was found in the texts read. Gu and colleagues 2018, who imaged layer II grid cells in virtual reality, give no share of active cells in their text.

## Lateral EC

| Value | Species, preparation | Source and location |
|---|---|---|
| Median mean rate 0.6 Hz (127 neurons); low-rate half 0.22 Hz | Rat, tetrodes, superficial and deep layers, foraging with objects | Deshmukh, Johnson and Knierim 2012, Results, Fig. 3 |
| 43% of analysed LEC units (26 of 61) and 14% of MEC units (6 of 44) fired at objects in at least one session | Rat, tetrodes in superficial LEC and MEC, box with four objects | Deshmukh and Knierim 2011, Results, Fig. 5D, Table 1 |
| Object cells were found in layer II (6), layer III (13) and on the border between them (7) | Rat, histology | Deshmukh and Knierim 2011, Results |
| 10 of 87 and 38 of 135 LEC cells were time cells (tuned to time within a trial) | Rat, tetrodes, rotation and track tasks | Wang and colleagues 2024, Results, Fig. 4 |
| 48% of 576 LEC layer II cells raised their rate to two or more of 11 odours, within 50 to 100 ms of a sniff | Mouse, silicon probes, awake and head-fixed | Bitzenhofer and colleagues 2022, Results, Fig. 3c |
| Computed: 1 × 0.6 Hz × 0.125 s = 7.5% per cycle; 2.75% for the low-rate half | From Deshmukh 2012 | |
| Computed: object cells are 30% of all 87 recorded LEC units and 11% of 56 MEC units | From Deshmukh 2011, Table 1 | |

The LEC rate mixes superficial cells, which project to the hippocampus, with deep cells, which do not. The share of layer II cells activated by a single odour appears only in a figure, so it is not recorded.

## Active entorhinal inputs per CA3 cell

If a CA3 cell's 710 inputs are drawn at random, the share active among them equals the share active in EC. At the model's 6.2% a cell receives 44 active inputs. At the per-cycle estimates above it would receive 20 (2.75%), 53 (7.5%) or 156 (22%).

## Sources that could not be read

Hafting and colleagues 2005, the first report of grid cells, is not in PubMed Central and has no open copy. Tsao, Moser and Moser 2013, on object-trace cells in LEC, is not in PubMed Central, and its publisher page refused automated requests. Nothing is recorded from either. Diamantaki and colleagues 2016 recorded dentate granule cells only and is already in `dg_ca3_in_vivo.json`.
