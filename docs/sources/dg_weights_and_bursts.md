# Source values for dentate gyrus perforant-path weights, granule-cell bursting and lamellar inhibition

These notes record the biological measurements behind E91 (drive-determined granule-cell bursting and recall window / excitability), E92 (Dale-compliant sparse positive log-normal entorhinal-to-dentate synapses) and E93 (local lateral dentate inhibition and lamellar mossy-fibre topography). Every DOI was checked against Crossref.

## 1. Synaptic weight distributions (log-normal, strictly excitatory)

### Song S, Sjöström PJ, Reigl M, Nelson S, Chklovskii DB (2005)
Highly nonrandom features of synaptic connectivity in local cortical circuits. *PLoS Biology* 3(3):e68. DOI: [10.1371/journal.pbio.0030068](https://doi.org/10.1371/journal.pbio.0030068). Crossref verified.
- **Preparation:** Quadruple whole-cell recordings of layer 5 pyramidal neurons in rat visual cortex slices.
- **Value:** Peak excitatory postsynaptic potential (EPSP) amplitudes follow a log-normal distribution (Figure 5A), $p(w) \propto w^{-1}\exp(-(\ln w + 0.702)^2 / (2 \times 0.9355^2))$, giving **$\sigma_{\ln w} = 0.9355$**.
- **Grade B** (direct unitary EPSP measurements; neocortex rather than dentate gyrus).

### Trommald M, Hulleberg G (1997)
Dimensions and density of dendritic spines from rat dentate granule cells based on reconstructions from serial electron micrographs. *Journal of Comparative Neurology* 377(1):15–28. DOI: [10.1002/(SICI)1096-9861(19970106)377:1<15::AID-CNE3>3.0.CO;2-M](https://doi.org/10.1002/(SICI)1096-9861(19970106)377:1<15::AID-CNE3>3.0.CO;2-M). Crossref verified.
- **Preparation:** Serial electron microscopy of 115 dendritic spines on rat dentate granule cells in the middle molecular layer (medial perforant path termination zone).
- **Value:** Spine head volumes and postsynaptic density (PSD) areas form a continuous heavily skewed spectrum spanning up to a **100-fold range** ($\ln 100 \approx 4.6$, implying $\sigma_{\ln w} \approx 1.1\text{–}1.2$ over a $\pm 2\sigma$ span). PSD area scales tightly with spine head volume.
- **Grade B** (direct dentate granule-cell perforant-path spines; morphological proxy for synaptic weight).

### Bartol TM, Bromer C, Kinney J, Chirillo MA, Bourne JN, Harris KM, Sejnowski TJ (2015)
Nanoconnectomic upper bound on the variability of synaptic plasticity. *eLife* 4:e10778. DOI: [10.7554/eLife.10778](https://doi.org/10.7554/eLife.10778). Crossref verified.
- **Preparation:** Serial EM of rat hippocampal neuropil (CA1 stratum radiatum).
- **Value:** Dendritic spine head volumes span roughly a **60-fold range** (`0.004 to 0.2 µm³`, $\ln 60 \approx 4.1$, implying $\sigma_{\ln w} \approx 1.0$) with a log-normal distribution.
- **Grade B** (hippocampal excitatory spines; CA1 rather than DG).

### Ikegaya Y, Sasaki T, Ishikawa D, Honma N, Tao K, Takahashi N, Minamisawa G, Ujita S, Matsuki N (2013)
Interpyramid spike transmission stabilizes the sparseness of recurrent network activity. *Cerebral Cortex* 23(2):293–304.
- **Value:** Unitary AMPA conductances in hippocampal CA3 follow a log-normal distribution with $\mu = 0.47\text{ nS}$, $\sigma = 0.44\text{ nS}$ ($\text{CV} = 0.94 \implies \sigma_{\ln w} = \sqrt{\ln(1 + 0.94^2)} \approx 0.80$).
- **Grade B** (hippocampal pyramidal synapses; CA3 rather than DG).

### Amaral DG, Ishizuka N, Claiborne B (1990)
Neurons, numbers and the hippocampal network. *Progress in Brain Research* 83:1–11. DOI: [10.1016/S0079-6123(08)61237-6](https://doi.org/10.1016/S0079-6123(08)61237-6). Crossref verified.
- **Value:** Each rat dentate granule cell receives roughly **3,000 to 4,000** excitatory perforant-path synapses (~3% of rat EC layer II), and the mossy-fibre projection from DG to CA3 is topographically organized along septotemporal lamellae.
- **Grade B** (quantitative neuroanatomy).

## 2. Granule-cell bursting and local lateral inhibition

### Pernía-Andrade AJ, Jonas P (2014)
Theta-gamma-modulated synaptic currents in hippocampal granule cells in vivo define a mechanism for network oscillations. *Neuron* 81(1):140–152. DOI: [10.1016/j.neuron.2013.09.046](https://doi.org/10.1016/j.neuron.2013.09.046). Crossref verified; already read in `docs/sources/gamma_wta.md`.
- **Value:** In awake rats, **65% ± 22%** of granule-cell firing events are bursts (mean 3.3 ± 0.9 spikes) and 35% are single spikes, driven by theta-modulated excitatory synaptic barrages.
- **Model link (E91):** Replacing an independent random 65/35 coin flip per event with drive-determined bursting (top 65% most strongly driven active granule cells burst) preserves the exact recorded burst share while removing uncorrelated mossy-facilitation noise on repeated stimuli.

### Espinoza C, Guzman SJ, Zhang X, Jonas P (2018)
Parvalbumin+ interneurons obey unique connectivity rules and establish a powerful lateral-inhibition microcircuit in dentate gyrus. *Nature Communications* 9:4605. DOI: [10.1038/s41467-018-06899-3](https://doi.org/10.1038/s41467-018-06899-3). Crossref verified; also in `docs/sources/ca3_inhibition_circuit.md`.
- **Value:** Lateral inhibition via $\text{PV}^+$ interneurons in DG is ~10 times more abundant than recurrent self-inhibition and operates over a local spatial scale (~100–300 µm).
- **Model link (E93):** With local lamellar inhibition (10 lamellae), silencing half of DG leaves surviving lamellae at their normal 2% firing share instead of doubling to 3.5%, and leaves lesioned CA3 lamellae driven by perforant input alone.

## 3. Active-task acetylcholine and CA3 adaptation at recall

Already verified in `docs/sources/ca3_excitability_in_vivo.md`:
- **Acquas, Wilson & Fibiger (1996)**, *J Neurosci* 16:3089–3096: dorsal hippocampal ACh rises during a conditioned retrieval cue (`212 ± 62 fmol/sample`) as much as during novelty (`169 ± 59 fmol/sample`).
- **Teles-Grilo Ruivo et al. (2017)**, *Cell Rep* 18:905–917: tonic dorsal hippocampal ACh remains 3–4× above home-cage waking across consecutive days of task performance.
- **Thompson, Moyer & Disterhoft (1996)**, *J Neurophysiol* 76:1836–1849: learning halves the CA3 post-burst slow AHP (`-13.1` to `-6.4 mV`) for 1 to 24 h.
