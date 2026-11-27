# Ledger of the hippocampus model's values and structural choices

This ledger lists every quantity the current hippocampus model depends on and says whether a recording stands behind it, so that any later change can be checked against one page. Of the 113 rows that carry a status, 51 are measured, 11 fitted, 42 assumed, 5 are scaling choices and 4 are contradicted by recordings named in the repository; 11 further rows only point to another row. Of the 51 measured rows, 14 carry a unit, denominator or preparation that differs from the model's use. The two lists at the end name every scaling choice and every row that is contradicted or whose unit does not match its source.

## What the model is

The model is a simulation of the hippocampus, the brain structure that stores a single experience and later recognises it. It is tested on the Mnemonic Similarity Task (MST; Stark and colleagues 2013): a person studies 128 pictures once, then sees 64 repeats (the same pictures), 64 lures (similar pictures never shown) and 64 foils (new pictures), and answers old, similar or new to each.

Regions and pathways, in the order activity passes through them:

- **Entorhinal cortex (EC)** is the cortical input to the hippocampus. A picture is presented to the model as an entorhinal code: a list of 20,449 units, of which about 6% are active.
- **Dentate gyrus (DG)** receives the entorhinal code on its granule cells. Few granule cells fire for one picture, so similar pictures are given different DG patterns.
- **Mossy fibres** are the axons of granule cells. They carry the DG pattern to CA3.
- **CA3** is a region whose pyramidal cells also connect to one another through **recurrent synapses**. The cells that fire for a picture at study form its **stored pattern**. The model has two CA3 cell types: **thorny** cells, which receive mossy input, and **athorny** cells, which receive little or none.
- **Perforant path** is the direct projection from entorhinal cortex to CA3 (and to DG).
- **CA1** receives CA3's output and a direct entorhinal input, and sends a code back to entorhinal cortex. The model compares that returned code with the test picture.

Other terms used in the tables:

- **Potentiation** is a lasting increase in a synapse's strength. A **plateau** is a long dendritic depolarisation of a cell that potentiates its recently active inputs in one event.
- **Feedback inhibition** is inhibition recruited by a region's own active cells. **Feedforward inhibition** is inhibition recruited by the input to a region. A **gain** is the multiplier that sets how much inhibition each active cell recruits.
- **Unit** of input: one unpotentiated recurrent CA3 synapse from an active cell, 0.56 mV.
- **Overlap** is the similarity score of two binary patterns (phi: 0 for independent patterns, 1 for identical ones). A lure's **keep** is the share of its source picture's entorhinal code that it keeps beyond an unrelated picture.
- **Acetylcholine** is a neuromodulator that is high while new material is stored. The model applies its recorded effects during study only.
- **Theta** is the 6 to 10 Hz rhythm of the hippocampus. The model gives study and recall one theta half-cycle each.
- **Familiarity** is a sense that an item was seen before, carried by cortex outside the hippocampus. The model draws it from a distribution measured in patients.
- **REC** is p(old given repeat) minus p(old given foil). **LDI** is p(similar given lure) minus p(similar given foil).

The current model is the one run in experiments E37 to E46 (each experiment has a protocol in `docs/` and results in `results/`). It is experiment E10's candidate `cand_p0.30` (defined in the twenty-third amendment of `docs/e10_protocol.md`), fed with E34's synthetic entorhinal codes, with three overrides from `scripts/e37_run.py`: lures at the recorded spread of keep, dentate drive at recall × 0.2, and entorhinal-to-CA3 potentiation × 3.

## Status words

- **Measured**: a recorded value. The row gives source, species and preparation, and says whether the unit or denominator matches what the model uses.
- **Fitted**: solved from a recording or set by a search to a target. The row names the target and the search.
- **Assumed**: no recording stands behind it. The row gives what the code or a protocol says about why.
- **Scaling choice**: a choice forced by running the model smaller than a brain.
- **Contradicted**: a value in use that a result file or source note in the repository says recordings contradict.

A value derived by arithmetic from a recording is listed as Measured, with the arithmetic in the note. "Mismatch" in a note marks a unit, denominator or preparation that differs from the model's use. Citations are copied as the repository gives them. "Not stated" means the files read for this ledger do not state it.

## 1. Sizes and scaling

| # | Quantity | Value in use (where) | Status | Source or basis | Species, preparation | Unit match and notes |
|---|---|---|---|---|---|---|
| 1.1 | Cell counts whose proportions the model keeps | DG 15,000,000; CA3 1,700,000; CA1 16,000,000 (`recognition.HUMAN_CELLS`) | Measured | West and Gundersen 1990 (DG, CA1); Watson and colleagues 2025 (CA3 without CA2) | Human; preparation not stated | Used as proportions, which matches. |
| 1.2 | Size of the network | 1/500 of the human counts: 30,000 DG, 3,400 CA3, 32,000 CA1 cells (`recognition.DENOMINATOR = 500`, `scaled_model`) | Scaling choice | "Assumed for cost" (`results/e41.md`, Status) | | Each stored CA3 cell receives input from about 34 cells of its own pattern against about 430 at human count (`results/e41.md`; 313 to 515 in `results/e42.md`). A probe at 1/250 changed nothing in proportion (`results/e41.md`). |
| 1.3 | Entorhinal units | 20,449 (`e34_inputs.N_UNITS`) | Scaling choice | The size of the vision network's code that E10 used. `recognition.py` docstring: at human proportions EC would need about 30 times fewer cells than CA1, and no size that fits in memory keeps it | | EC is the one region not scaled with the others. |
| 1.4 | DG cells active per picture | 2%, 600 cells (`foundations.DG_TARGET`) | Measured | Ramirez-Amaya and colleagues 2013: Arc mRNA in about 2% of granule cells after spatial exploration | Rat, in vivo, immediate-early gene count after exploration | Mismatch: a count over a session of exploration, used as the share active in one 56 ms event (`docs/e35_protocol.md`; `docs/e34_protocol.md`, "What is not tested"). |
| 1.5 | CA3 cells in a stored pattern | 2%, 68 cells (`foundations.CA3_TARGET`; `recognition.ACTIVE_SHARE`) | Contradicted | Code comments: "the stored-pattern size E8b to E9 use" and "E1d's default (rat DG, 2%)". `docs/e10_protocol.md`, Free parameters: 18% over minutes bounds it from above (Vazdarjanova and Guzowski 2004; Alme and colleagues 2014) | No CA3 recording behind the value itself | `results/e42.md`: "The model's 2% per pattern lies above the recorded per-event values": about 1.0% of CA3 pyramidal cells per sharp-wave ripple (Hájos and colleagues 2013, mouse slices) and 0.54% of human medial temporal units per picture (Waydo and colleagues 2006). The source note adds that the 2% came from immediate-early-gene counts, which those papers do not measure (`docs/sources/ca3_event_sparsity.md`). |
| 1.6 | CA1 cells active per picture | 0.5%, 160 cells (`behaviour.MODEL["ca1_plateau_share"]`) | Measured | "Wu and Maass report 0.005 as the measured value" (`docs/e4_protocol.md`, item 10) | Not stated | Also chosen by an identification score on background drawings at an earlier CA1 size of 2,118 cells, where it tied with 0.0025; not chosen again at 32,000 cells. |
| 1.7 | Entorhinal units active per picture | 6.21%, about 1,270 units | See 2.2 | | | |
| 1.8 | List length | 128 studied, then 64 repeats, 64 lures, 64 foils (`recognition.HUMAN_LOAD`, `e34_inputs.LOAD`) | Measured | The task as people take it (Stark and colleagues 2013) | Human, behaviour | The list is not scaled with the network: each CA3 cell belongs to 2.6 of a list's 128 patterns on average (`results/e42.md`). |
| 1.9 | Synapse counts per cell | Mossy 280 (kept as a count), perforant 710 (kept as a share), recurrent (kept as expected input) | See 4.1, 5.1, 7.2 | | | Three pathways are scaled by three different rules. |

## 2. Entorhinal input

| # | Quantity | Value in use (where) | Status | Source or basis | Species, preparation | Unit match and notes |
|---|---|---|---|---|---|---|
| 2.1 | Form of a picture's code | Gaussian latent per unit: a part shared by every item of a list plus a private part; the most driven share of units is active (`e34_inputs.ListInputs`) | Assumed | `docs/e34_protocol.md`: synthetic codes whose statistics come from recordings; the shared part stands for one animal | | |
| 2.2 | Share of units active | 0.0621 (`results/e34_value_quantiles.json`, `active_share`) | Assumed | The vision network's own positive share, kept so that E10's gains stay valid. Checked against 0.0275 to 0.075 per theta cycle, computed from lateral EC median rates 0.22 and 0.6 Hz × 0.125 s (Deshmukh, Johnson and Knierim 2012, in `docs/e12_protocol.md`) | Check value: lateral entorhinal cortex; species and preparation not stated | The check range is per 125 ms cycle; the model's event is 56 ms. One value, not varied. |
| 2.3 | Values of active units | The vision code's value quantiles, highest latent to highest value (`e34_inputs.to_code`) | Assumed | `docs/e34_protocol.md`: so that DG drive, perforant counts and CA1 plateaus have the value distribution E10 had | | |
| 2.4 | Overlap between unrelated pictures | 0.07 and 0.19, both run (`e34_inputs.U_ENDS`) | Measured | Lateral entorhinal cells that project to CA3, Arc score; "Maurer 2017 and Cooper 2022, read from bars" (`docs/e10_protocol.md`, thirteenth amendment; `docs/e12_protocol.md`, K1) | Species not stated; immediate-early gene count | Mismatch: Arc counts cells over minutes and the model's event is a theta half-cycle (`docs/e34_protocol.md`); none of the recordings is for a single picture and the definitions of an active cell differ (thirteenth amendment). The outcome depends on which end is run (`results/e37.md`). |
| 2.5 | Mean lure keep | 0.29 and 0.41 in E37 (`e34_inputs.T_ENDS`); 0.59 and 0.68 from E38 on (`e38_score.CONDS`) | Measured | Jannuzi and colleagues 2026, via E25: inferior temporal (IT) units, binary measure over a Poisson repeat 0.29 to 0.32 (all pairs) and 0.34 to 0.41 (most similar third); graded measure 0.59 to 0.68 | Monkey (two animals), IT single units, in vivo, one viewing of each picture | Mismatch: recorded in IT, the stage before the entorhinal relay; entorhinal lure overlap for MST pictures is unmeasured (`docs/e34_protocol.md`). E38 assumes that the model's binary keep on noiseless codes equals the graded recorded value (`docs/e38_protocol.md`). |
| 2.6 | Spread of keep across lure pairs | keep = mean × (1 + 0.197 z), z the normal quantile of the pair's rank (`e36_quick.REL_SD = 0.062 / 0.315`, `keep_recorded`) | Measured | Monkey 2's sd across pairs over the mean (Jannuzi and colleagues 2026 via E25 thirds), "a lower bound" | Monkey, IT single units, in vivo | Normal shape assumed. |
| 2.7 | Which pair gets which rank | Each MST lure pair keeps its rank by ResNet-50 layer4 overlap; foil median 0.311 subtracted (`e34_inputs.mst_pairs`, `LAYER`, `FOIL_MEDIAN`) | Assumed | `docs/e34_protocol.md`: "stand-in, not a recording"; layer4 is the network's last stage | | E33's layer4 bins are graded but not monotone (Spearman −0.19 over pairs). |
| 2.8 | Cap on a lure's keep | 0.99 (`e34_inputs.T_CAP`) | Assumed | Basis not found in the repository | | |
| 2.9 | Lure bins | Each lure is given one of 1,152 MST lure pairs at random; its bin is that pair's MST bin (`e34_inputs.ListInputs`) | Measured | Bins come from a normative group's p(old given lure) (Stark and colleagues 2013) | Human, behaviour | No recording gives neural similarity by bin (`docs/e38_protocol.md`). The model's bins differ little in keep, and its bin curve is flat against people's rise of 0.48 (`results/e38.md`). |
| 2.10 | How a repeat is presented | The studied code itself, an exact copy (`e34_inputs.ListInputs`: `self.study[repeats]`) | Contradicted | "E10 convention" (`docs/e34_protocol.md`) | | `results/e39_arms.md`: "Assumed, and wrong against every recording in hand". IT units keep about 0.34 to 0.39 on a repeat (Poisson estimate); CA3 and CA1 reactivate 0.81 and 0.76 of cells over two 6-minute visits (Vazdarjanova and Guzowski 2004). No entorhinal value is in hand. With exact copies every route into CA1 returns the same signal. |
| 2.11 | Foils | New items with the list's shared part (`e34_inputs.ListInputs`) | Assumed | `docs/e34_protocol.md` | | |
| 2.12 | One code for every target | DG, CA3's perforant path and CA1 all receive the same code (`foundations.LAYER2 = None`) | Assumed | `docs/e34_protocol.md`: the code "stands for layers II and III together" | | |
| 2.13 | Baseline for CA1's entorhinal drive | Mean code of 512 further items of the same list (`e34_inputs.N_BASELINE`) | Assumed | `modules.CA1BTSP` docstring: a stand-in for feedforward inhibition that rises with the input a cell usually gets. Basis for 512 not found in the repository | | |

## 3. Dentate gyrus

| # | Quantity | Value in use (where) | Status | Source or basis | Species, preparation | Unit match and notes |
|---|---|---|---|---|---|---|
| 3.1 | Entorhinal-to-DG wiring | Every granule cell receives from every entorhinal unit; fixed weights uniform in ± √(6 / (units + cells)); 25% set to zero (`recognition.StreamDG`; `MODEL["dg_knockout"] = 0.25`) | Assumed | Class docstring: "DG as AHA builds it" (AHA is the earlier model the repository's DG copies). No recording cited | | |
| 3.2 | Record of recently active granule cells | None (`record=False` in `foundations._main`; `MODEL["dg_gamma"]` unused) | Assumed | `foundations.py` docstring, fix 1: "AHA's record has no measured counterpart" | | |
| 3.3 | Active share | 2%, 600 cells | See 1.4 | | | |
| 3.4 | Form of feedback inhibition | gain × min(active cells, 4% of cells) (`foundations.DG_SATURATION`, `inhibition_of`) | Measured | Braganza and colleagues 2020, Figure 2H: net feedback inhibition rises with the share of active granule cells and levels off at about 4% | Mouse, dentate gyrus slices | Matches (share of granule cells active). |
| 3.5 | Threshold | 0 (`foundations.DG_THETA`) | Assumed | Code comment: "no DG threshold is measured in input units" | | |
| 3.6 | Gain | 4.190e-05 at both overlaps (`results/e37_gains_u0.07.json` and `_u0.19.json`, `dg.gain`, copied from E34) | Fitted | Target: 2% of granule cells (600) active per studied item. Search: bisection (`foundations.calibrate_gain`) on every list of background seeds 0 to 4 | | Inherits the mismatch of 1.4. |
| 3.7 | Dynamics | None: the active set is computed in one step from the drive (`foundations.feedback_inhibition`) | Assumed | No time constants are entered for DG | | CA3 runs in 2 ms steps; DG does not. |
| 3.8 | Granule cells that burst in an event | 65%, drawn at random per cell and event (`foundations.GRANULE_BURST_SHARE`) | Measured | Pernía-Andrade and Jonas 2014: 65% ± 22% of firing events were bursts | Rat, awake, in vivo | Matches (share of events). |

## 4. Mossy fibres

| # | Quantity | Value in use (where) | Status | Source or basis | Species, preparation | Unit match and notes |
|---|---|---|---|---|---|---|
| 4.1 | DG inputs per CA3 cell | 280, kept as a count at every scale (`recognition.MOSSY_IN_DEGREE`) | Scaling choice | Count: Watson and colleagues 2025, derived for human. Code comment: the human connection probability (280 of 15 million) would leave a scaled-down CA3 cell with less than one DG input | Human, derived | Each CA3 cell samples 280 of 30,000 granule cells (0.93%) where a human cell samples 280 of 15 million. Mouse electron microscopy gives most thorny cells around 50 mossy inputs (Zheng and colleagues 2026, in `docs/e10_protocol.md`). |
| 4.2 | Cells that receive mossy input | Thorny cells only | Measured | Zheng and colleagues 2026: 24% of pyramidal cells receive no or minimal mossy input | Mouse, electron microscopy | "Minimal" is entered as none. |
| 4.3 | Strength per active input | 9.6 mV = 17.1 units (`e10_cortical_inhibition.settings`: `mossy=fd.units(9.6)`; `dgrecall.MOSSY_EPSP_MV`) | Measured | Vyleta, Borges-Merjane and Jonas 2016: unitary EPSP 9.6 ± 2.4 mV (6 to 8 pairs) | Rat, slices, 31 to 34 °C | Mismatch: a slice value with inhibition not preserved; no in-vivo unitary mossy potential was found (`docs/e10_protocol.md`, thirteenth amendment). The `foundations.py` docstring describes 2.29 units (Zucca and colleagues 2017, in vivo), which is the failed `full` condition; the candidate overrides it. |
| 4.4 | Spread of weights across synapses | Uniform in [0, 1), rescaled to the mean strength (`recognition.MossyFibres`, `dgrecall.mossy_units`) | Assumed | No source cited in code or protocol | | |
| 4.5 | Facilitation over a granule-cell burst | × 1, × 2.57, × 3.12 on the first, second and third spike, then × 3.12; bursting cells only (`foundations.FACILITATION`) | Measured | Vyleta, Borges-Merjane and Jonas 2016: EPSC2 / EPSC1 2.57, EPSC3 / EPSC1 3.12 at 50 Hz, single boutons | Rat, slices, 31 to 34 °C | Current ratios applied to potentials. |
| 4.6 | Interval between burst spikes | 4.06 ms (`foundations.GRANULE_BURST_ISI_MS`) | Measured | Kowalski and colleagues 2016, granule cells | In vivo; species not stated for granule cells | |
| 4.7 | Feedforward inhibition, size and form | One response of 3.044 mV (5.44 units) per event onto every thorny cell, whatever its number of active inputs (`e10_sweep.group_inhibition`; `foundations._mossy(6.44)`) | Measured | Zucca and colleagues 2017: IPSP after light activation of one or a few granule cells, interpolated between 3 and 10 Hz at 6.44 Hz, the field rate of granule cells (GoodSmith and colleagues 2017) | Zucca: mouse, anaesthetised, in vivo. GoodSmith: rat, running, juxtacellular, 8 cells | The recorded response is that of a lit group with an unknown number of contacts. Code comment and protocol disagree: `foundations.feedforward_inhibition` and the module docstring multiply 5.44 units by each cell's average active inputs; the thirteenth amendment replaced that with one response per event, and the candidate uses the amendment's rule. |
| 4.8 | Feedforward inhibition, which cells | Thorny cells only, spread evenly (`spread="even"`) | Assumed | Even spread: "unmeasured for one pyramidal type" (`docs/e10_protocol.md`, Free parameters). The restriction to thorny cells is measured: mossy-driven interneurons target thorny cells (Zheng and colleagues 2026) | Mouse, electron microscopy (thorny restriction) | |
| 4.9 | Feedforward inhibition, delay | One step, for a recorded 2.2 ms (`foundations.FFI_DELAY_MS`) | Measured | Torborg and colleagues 2010: EPSC to IPSC onset 2.2 ± 0.4 ms | Young adult mice per the code comment; preparation not stated | Rounded to the 2 ms step. |
| 4.10 | Feedforward inhibition, duration after input ends | 78.4 ms (`foundations.FFI_DURATION_MS`) | Measured | Zucca and colleagues 2017: 98.2 ms at 1 Hz, 65.4 ms at 10 Hz, interpolated at 6.44 Hz | Mouse, anaesthetised, in vivo | |
| 4.11 | Strength at study | × 0.756 on excitation, × 1 on feedforward inhibition | See 10.2, 10.4 | | | |
| 4.12 | Strength at recall | × 0.2 on excitation and on feedforward inhibition (`e37_run.M_RECALL`, `V`; applied by `e35_probe.patched`) | Measured | Madroñal and colleagues 2016: silencing granule cells cut the mossy-relayed CA3 field potential by about 80% with the direct entorhinal component unchanged, and trace fear recall stayed intact (`docs/e13_protocol.md`) | Mouse; preparation not stated | Mismatch: the recording gives the largest cut under a drug that left recall intact, and the model uses it as the drive present at every recall. Applying the same factor to the feedforward inhibition is the protocol's choice (`docs/e35_protocol.md`). |

## 5. Perforant path to CA3

| # | Quantity | Value in use (where) | Status | Source or basis | Species, preparation | Unit match and notes |
|---|---|---|---|---|---|---|
| 5.1 | Entorhinal synapses per CA3 cell | 710: the rat's share, 3,750 of 108,000 layer II cells, applied to 20,449 units (`modules.PP_SYNAPSES`, `EC2_CELLS`, `PP_SHARE`; `recognition.wire_perforant`) | Scaling choice | Treves and Rolls 1992, quoting Amaral and colleagues 1990 (3,750 per rat CA3 cell); Arellano and Rakic 2026 (108,000 rat EC layer II neurons) | Rat, anatomy | Mismatch: the share is kept and the count is not, so a model cell has 710 synapses where a rat cell has 3,750 (`results/e46.md`). With 3,750 the no-DG arm gives the DG patient's pattern and the intact arm gets worse (two lists). Rat anatomy sits inside a network sized by human proportions. |
| 5.2 | Input to athorny cells | As thorny cells | Assumed | "Unmeasured by type" (`docs/e10_protocol.md`, Free parameters) | | |
| 5.3 | Strength of an unpotentiated synapse | 0.34 mV = 0.607 units (`dgrecall.PERFORANT_EPSP_MV`, `foundations.PP_BASE`) | Assumed | Baker and colleagues 2011, Table 4: a computer model's predicted unitary response | The model was built on adult rat slice data | Code comment and result file disagree: the code and `docs/e10_protocol.md` call this a model prediction; `results/e46.md` calls the unitary size measured. A recorded value in the source notes is 0.3 ± 0.1 mV (Perez-Rosello and colleagues 2011, in `docs/sources/ec_ca3_potentiation_against.md`). |
| 5.4 | Which entorhinal units count as active | Any unit with a positive value, each counted as 1 (`MODEL["pp_presynaptic"] = "positive"`) | Fitted | `modules.perforant_parameters`: "chosen on background-alphabet drawings" in E3 | | The E3 target was not read for this ledger. `pp_normalise` and `pp_emax` stay in the configuration, and `foundations.perforant_input`, which computes the candidate's perforant drive, does not use them. |
| 5.5 | Potentiated over unpotentiated | × 3 (`e37_run.L_PP`, `OVER["pp_ltp"]`), in place of `foundations.PP_LTP = 1.567` | Fitted | Target: CA3 keeps 0.72 to 1.23 of the lure similarity that IT units keep (Jannuzi and colleagues 2026, monkeys). Search: arithmetic on CA3's own inputs with dentate drive at recall × 0.2 (E36), then two-list looks at × 3 and × 5 (`docs/e37_protocol.md`) | | Never measured at this synapse; every measured value is at or below about × 2 (`docs/sources/ec_ca3_potentiation_against.md`). The measured field value is × 1.567 (McMahon and Barrionuevo 2002, rat slices). On E37's lists the ratio reached 0.69 and 0.54, short of the target (`results/e37.md`). The fit was solved at 710 synapses and "has to be redone" at the rat's count (`results/e46.md`). |
| 5.6 | Share of eligible synapses potentiated in one event | 1 onto a cell with a plateau; 0.0785 onto other stored cells (`e10_plateau.hits`, `BASE_F`) | Assumed | `docs/e10_protocol.md`, changes 21 and 25: no per-event measurement was found for the perforant path, so the recurrent value is borrowed | | Li and colleagues 2024 expect the entorhinal change in CA3 to be "relatively small" (`docs/sources/plateau_potentiation.md`). |
| 5.7 | Feedforward inhibition from the perforant path, size | ρ = 0.85 × the mean perforant input over CA3 cells, subtracted from every cell (`e10_cortical_inhibition.RHO_AT_REST = 2.7 × 18 / 57`) | Measured | Robert and colleagues 2025: disynaptic IPSC about 2.7 times the monosynaptic EPSC (1.2 against 0.45 nA at saturation, n = 39). Converted with driving forces of 18 and 57 mV at the in-vivo rest of −57 mV (Zucca and colleagues 2017) and a chloride reversal of −75 mV (as quoted by Torborg and colleagues 2010) | Mouse, slices | Mismatch: "ρ is not measured in the model's units" (fourteenth amendment). A current ratio at saturation is used as a ratio of potentials at every input level. |
| 5.8 | Feedforward inhibition from the perforant path, form | Pooled: the same amount for every CA3 cell, both types (`e10_cortical_inhibition.inhibited`) | Assumed | Fourteenth amendment: pooled, as the mossy feedforward inhibition is spread evenly | | |
| 5.9 | Its reduction at recall | × 0.68 (`e10_cortical_inhibition.RECALL_REDUCTION`) | Measured | Robert and colleagues 2025: the lateral entorhinal GABAergic projection lowers that IPSC to 0.68 of its size (0.22 to 0.15 nA, n = 11) | Mouse, slices | That the projection acts at retrieval and not at study is assumed (fourteenth amendment). |
| 5.10 | Strength at study | × 0.645 | See 10.3 | | | |

## 6. CA3 cells

| # | Quantity | Value in use (where) | Status | Source or basis | Species, preparation | Unit match and notes |
|---|---|---|---|---|---|---|
| 6.1 | Cell types and shares | Thorny 76%, athorny 24% (816 of 3,400) (`foundations.ATHORNY_SHARE`) | Measured | Zheng and colleagues 2026: 24% of 636 pyramidal cells. Range 12% (Watson and colleagues 2026, preprint) to 34% (Sammons and colleagues 2024) | Mouse, electron microscopy | Matches (share of pyramidal cells). An in-vivo count gives 16% bursting units (Hunt and colleagues 2018), used as a check only. |
| 6.2 | Thorny threshold | 3.3 units (`foundations.THETA_IN_VIVO`) | Measured | Guzman and colleagues 2016: "we estimated that 3.3 inputs would be required" in vivo; 7.3 ± 1.9 in slices | Rat; an estimate for in-vivo conditions made from slice recordings | Unit matches (coincident unitary inputs). The in-vivo value is the authors' estimate, not a recording. |
| 6.3 | Athorny threshold | × 0.40 of thorny (`foundations.ATHORNY_THETA = 100 / 250`) | Measured | Linaro, Levy and Hunt 2022, S1 Table: rheobase medians 100 against 250 pA | Mouse, slices, 32 °C | A ratio of injected currents is used as a ratio of coincident synaptic inputs (code comment: "A synaptic input is a current"). |
| 6.4 | Spread of thresholds within a type | Log-normal, log-sd 0.727 thorny and 0.814 athorny (`foundations.THETA_SPREAD`) | Measured | Linaro, Levy and Hunt 2022, S1 Table: rheobase interquartile ranges 150 to 400 and 50 to 150 pA | Mouse, slices, 32 °C | Log-normal shape assumed. |
| 6.5 | Membrane time constant | 50 ms, both types (`foundations.TAU_MS`) | Measured | Kowalski and colleagues 2016: 50 ± 4 ms, 9 cells | Rat, anaesthetised, in vivo | No value by cell type was found. |
| 6.6 | Shape of the f-I curve | Rate proportional to ln(input / rheobase); 10 Hz per unit of ln at study (`foundations.FI_GAIN_HZ`) | Measured | Kowalski and colleagues 2016: semi-logarithmic fit, gain 10 ± 1 Hz, current threshold 18 ± 3 pA | Rat, anaesthetised, in vivo | Both types share the curve; no slope by type was found. |
| 6.7 | Scale K of the rate rule where adaptation is on (recall) | 12.0 thorny, 8.85 athorny (`foundations.adapted_rule`; values in `docs/e10_protocol.md`, twenty-third amendment) | Fitted | Target: the in-vivo f-I curve at ten 1 s current steps of 20 to 200 pA (Kowalski and colleagues 2016). Search: least squares over K from 1 to 60 in steps of 0.05, on the model's own cell (change 22) | | |
| 6.8 | Highest rates | 59.2 Hz thorny, 200 Hz athorny (`foundations.FI_MAX_HZ`) | Measured | Linaro, Levy and Hunt 2022, S1 Table: highest initial frequency recorded by type | Mouse, slices, 32 °C | An initial frequency is used as a ceiling on sustained rate. |
| 6.9 | Adaptation | τ 84.93 ms; a spike adds 206.84 pA over the cell's rheobase; athorny × 1.2 / 6.2 (`foundations.ADAPT`). On at recall, off at study | Fitted | Ecker and colleagues 2022, Table 2: an adaptive exponential integrate-and-fire model fitted to responses of CA3 pyramidal cells to 800 ms current steps. Athorny scale from afterhyperpolarisation medians, −1.2 against −6.2 mV (Linaro, Levy and Hunt 2022) | Ecker: mouse. Linaro: mouse, slices, 32 °C | The fit is the cited authors', not this repository's. Off at study because acetylcholine blocks the adaptation current (abstracts only; `docs/e10_protocol.md`, change 20). |
| 6.10 | Athorny onset burst | 143 Hz for 24.8 ms (`foundations.BURST_HZ`, `BURST_MS`) | Measured | 143 Hz: athorny median initial frequency (Linaro, Levy and Hunt 2022). 24.8 ms: a CA3 burst in vivo, 4.18 spikes at 7.8 ms (Kowalski and colleagues 2016) | Linaro: mouse, slices, 32 °C. Kowalski: rat, anaesthetised, in vivo | Two preparations combined. |
| 6.11 | Silence needed before an athorny cell bursts again | 500 ms (`foundations.REARM_MS`) | Measured | Read off plotted traces: no burst repeated within 500 ms (Linaro, Levy and Hunt 2022; Hunt and colleagues 2018) | Mouse, slices | "A lower bound from a few traces" (`docs/e10_protocol.md`, change 23). |
| 6.12 | Thorny onset burst | None at recall; 99.75 Hz at study | See 10.7 | | | |
| 6.13 | Output of a firing cell onto others | Rate × 54.4 ms (`foundations.OUTPUT_WINDOW_MS`) | Measured | Guzman and colleagues 2016, Table S1: decay of the unitary CA3 to CA3 EPSP at 34 °C | Rat, slices, 34 °C | |
| 6.14 | Which cells belong to a pattern | Cells whose rate, with burst, gives at least one spike over the window (`foundations.SPIKES_TO_JOIN`) | Assumed | `docs/e10_protocol.md`, change 14: spike-timing-dependent plasticity pairs spikes up to about 140 ms apart (Mishra and colleagues 2016), longer than the window | | |

## 7. CA3 recurrent synapses

| # | Quantity | Value in use (where) | Status | Source or basis | Species, preparation | Unit match and notes |
|---|---|---|---|---|---|---|
| 7.1 | Connection rates by type pair | Athorny to athorny 15%, thorny to athorny 11%, thorny to thorny 8%, athorny to thorny 4% (`foundations.SAMMONS_RATES`) | Measured | Sammons and colleagues 2024, multipatch | Mouse, slices | Used only as ratios to the thorny-to-thorny rate: 1.875, 1.375, 1, 0.5. |
| 7.2 | Dense stand-in for sparse wiring | A pair with expected input e is connected with probability e / (e + 1) at weight e + 1: thorny to thorny 0.5 at weight 2 (`foundations.sparse_pairs`, `recurrent_wiring`) | Scaling choice | `docs/e10_protocol.md`, change 15: keeps each cell's mean input and gives it the binomial spread of a sparse network at 0.92% connection probability (Guzman and colleagues 2016) | Spread basis: rat. Ratios: mouse | Two species: the spread is built on the rat's 0.92% and the ratios on mouse rates of 4% to 15%. About 34 pattern cells feed a stored cell where a human count gives about 430. Shrinking the spread to human size changed nothing (`results/e42.md`). |
| 7.3 | Strength of an unpotentiated synapse | 1 unit = 0.56 mV, equal across types (`foundations.RECURRENT_EPSP_MV`) | Measured | Guzman and colleagues 2016: unitary EPSP 0.56 ± 0.01 mV, 40 connections | Rat, slices | Matches. |
| 7.4 | Potentiated over unpotentiated | × 1.78 (`foundations.REC_LTP`; `e37_run.L_REC`) | Measured | Mishra, Kim, Guzman and Jonas 2016: compound EPSPs to 178.0% after pre-post pairing | Rat, acute slices, 300 pairings at 1 Hz | Mismatch: 300 pairings in a slice, used for one viewing of a picture; a compound EPSP ratio used for single synapses. Every recorded way of potentiating these synapses needs 15 to 300 pairings (`docs/sources/one_shot_completion.md`). |
| 7.5 | Share of connected pairs potentiated in one event, cells without a plateau | f = 0.0785 = 1.02 × 6 / 78 (`e10_plateau.BASE_F`; `foundations.event_fraction`) | Measured | 1.02% of baseline per postsynaptic spike (Kobayashi and Poo 2004); 6 spikes per picture (Ison and colleagues 2011); 78% full gain | Kobayashi and Poo: rat, slices, 24 to 26 °C. Ison: human medial temporal units, patients with epilepsy | Mismatch: "percent per spike" read as a share of synapses that switch is an interpretation, and 6 spikes lies below the 10 the slope was measured at, so the value "is an extrapolation" (`docs/e10_protocol.md`, change 21). |
| 7.6 | Plateau rule | A stored cell has a plateau with probability p; a cell with a plateau potentiates every connected input from its pattern at once (`e10_plateau.potentiate`, `potentiated_set`) | Measured | Li, Briguglio, Romani and Magee 2024: a plateau potentiates the inputs active within about 2 s in one experience | Mouse, running, in vivo, whole cell | The ± 2 s window and the depotentiation of inputs 2 to 5 s away are not entered (`docs/e10_protocol.md`, change 27 and sixteenth amendment). |
| 7.7 | Plateau probability p | 0.30 (`e10_candidate.CANDIDATES`; `e34_run.ARM_INDEX = 1`) | Contradicted | `docs/e10_protocol.md`, correction of 2026-11-23: recorded range per cell joining a pattern 0.09 (Dong, Madar and Sheffield 2021) to 0.30 (Li and colleagues 2024, 14 of 46 place cells) | Mouse, in vivo | Protocol and result files disagree. The protocol puts 0.30 at the top of the recorded range. `results/e39_arms.md` and `results/e42.md` say the recorded share per experience is 0.05 to 0.09 and that 0.30 "is already above the recordings". Mismatch on either reading: Li's count is per session on a familiar belt, not per single new experience (the protocol's own limit). |
| 7.8 | Share of a pattern's connected pairs potentiated after one viewing | 0.37 (an outcome of 7.5 to 7.7; `results/e39_arms.md`, section 5) | Not a set value | | | Listed because later probes vary it directly (`results/e41.md` to `e43.md`). Not counted. |
| 7.9 | Timing of potentiation | Expressed at once; none lost; none at test (`express=False`) | Assumed | `docs/e10_protocol.md`, change 21, departures: expression in CA1 takes seconds to appear | | |
| 7.10 | Strength at study | × 0.424 | See 10.1 | | | |

## 8. CA3 inhibition

| # | Quantity | Value in use (where) | Status | Source or basis | Species, preparation | Unit match and notes |
|---|---|---|---|---|---|---|
| 8.1 | Form of feedback inhibition | One pooled current, gain × the summed output of all CA3 cells, linear, no ceiling (`foundations.inhibition_of` with `cap=None`) | Assumed | `docs/e10_protocol.md`, Free parameters: "CA3 unmeasured, the proposal's linear rule" | | For: cycle by cycle, recorded CA3 inhibition is proportional to excitation and shared across cells (Atallah and Scanziani 2009, in `results/e45.md`). Against: cells that stay silent in ripples receive about twice the inhibitory conductance of cells that fire (Hájos and colleagues 2013), and DG's inhibition has a ceiling (`results/e42.md`, `e44.md`). `results/e42.md` names this form as the part that decides recall. |
| 8.2 | Delay | One step, 2 ms (`foundations.DT_MS`) | Measured | Bazelot and colleagues 2010: 2.0 ± 0.6 ms | Not stated | The step equals the delay, so the model cannot resolve which cells reach threshold inside it (`results/e45.md`, addition). |
| 8.3 | Decay | 6.9 ms (`foundations.IPSC_DECAY_MS`) | Measured | Bazelot and colleagues 2010: field IPSP decay 6.9 ± 1.9 ms | Not stated | Other recorded decays: 13.2 ms (slice) and 13.9 ms (in vivo) for gamma IPSCs in rat CA3 (Atallah and Scanziani 2009, in `docs/sources/gamma_wta.md`). |
| 8.4 | Gain at study | 2.156 at both overlaps (`results/e37_gains_u*.json`, `study.gain`) | Fitted | Target: mean stored pattern of 68 cells. Search: `foundations.calibrate_study_gain` (relative tolerance 0.01) on list 0 of background seeds 0 to 3 | | Inherits the contradiction of 1.5. |
| 8.5 | Gain at recall | 1.734 at overlap 0.07, 1.828 at 0.19 (`recall.gain`) | Fitted | Same target and search, in the recall circuit: no acetylcholine, perforant feedforward inhibition × 0.68, mossy drive × 0.2 (`e37_run.cmd_gains`) | | Mismatch: per firing cell the model's inhibition is about 1.6 times its recurrent excitation; recordings give about 1.4 to 5 with mouse connectivity and about 20 to 70 with the rat connectivity the model is built on (`results/e44.md`, mixed species declared). Cells firing at recall are an outcome: 37 cells join the recall state of a repeat and about 157 fire at the end of the window (`results/e42.md`, `e44.md`). |
| 8.6 | Feedback inhibition onto athorny cells | × 1.83 a thorny cell's (`foundations.ATHORNY_INHIBITION`) | Measured | Zheng and colleagues 2026, Figure 6a: 7,862 perisomatic synapses onto sparsely thorny and 13,616 onto thorny cells, per cell at a 24% share | Mouse, electron microscopy | Synapse counts read off a figure and used as a ratio of strength. |

## 9. Timing

| # | Quantity | Value in use (where) | Status | Source or basis | Species, preparation | Unit match and notes |
|---|---|---|---|---|---|---|
| 9.1 | Time step | 2 ms (`foundations.DT_MS`) | Measured | The delay of feedback inhibition (see 8.2) | Not stated | |
| 9.2 | Decay of excitatory currents | 8.7 ms for recurrent, perforant and mossy alike (`foundations.EPSC_DECAY_MS`) | Measured | Guzman and colleagues 2016, Table S1: unitary CA3 to CA3 EPSC decay 8.7 ± 1.2 ms | Rat, slices, 34 °C | Recorded at recurrent synapses; applied to perforant and mossy currents without a source for those. |
| 9.3 | Study window and recall window | 56 ms each (`foundations.THETA_HALF_CYCLE_MS`, `STUDY_WINDOW_MS`, `RECALL_WINDOW_MS`) | Measured | Theta at 8.56 + 2.14 Hz per m/s (Wells and colleagues 2013), 8.93 Hz at 17.5 cm/s; encoding and retrieval at opposite phases (Siegle and Wilson 2014) | Rat, running, in vivo | Mismatch: one half-cycle stands for a picture viewed for about 2 s, which spans many cycles the model does not run (`results/e41.md`, Status). A rat's running speed sets the period for a person looking at pictures. |
| 9.4 | Theta and gamma rhythms | Not simulated; one window of constant input per item | Assumed | | | |
| 9.5 | Order of study | Each picture's pattern forms in list order on the synapses earlier pictures potentiated (`foundations.py` docstring) | Assumed | `docs/e10_protocol.md`, third amendment | | |
| 9.6 | Carry-over between items | None: no activity, adaptation or burst clock carries from one item to the next; nothing is learned at test | Assumed | `docs/e10_protocol.md`, change 23 and Terms | | |

## 10. Acetylcholine factors (at study only)

| # | Quantity | Value in use (where) | Status | Source or basis | Species, preparation | Unit match and notes |
|---|---|---|---|---|---|---|
| 10.1 | Recurrent synapses | × 0.424 (`foundations.ACH`) | Measured | Prince and colleagues 2021: recurrent EPSC to 42.4 ± 8.2% of baseline in 5 µM carbachol | Mouse, slices, 33 to 35 °C | A bath concentration matched by the authors to light-released acetylcholine. |
| 10.2 | Mossy excitation | × 0.756 (`foundations.ACH`) | Measured | Prince and colleagues 2021: mossy EPSC to 75.6 ± 17.0% | Mouse, slices, 33 to 35 °C | |
| 10.3 | Perforant synapses | × 0.645 (`foundations.ACH`) | Measured | Kremin and Hasselmo 2007: field EPSP in CA3 stratum lacunosum-moleculare down 35.5 ± 5.5% at 5 µM carbachol | Rat, slices | A field value. |
| 10.4 | Mossy feedforward inhibition | × 1 (`foundations.ACH`) | Measured | Prince and colleagues 2021: "no consistent effect on the 1st IPSC in a train" (fourth IPSC to 29.3%) | Mouse, slices, 33 to 35 °C | |
| 10.5 | Feedback inhibition | × 1 (`foundations.ACH`) | Assumed | `docs/e10_protocol.md`, change 18: left as it is, since its strength is the gain the search sets | | Light-released acetylcholine made the perisomatic IPSC 13.98% smaller (Humphries 2023), run as a range only. |
| 10.6 | Athorny onset burst | × 0.5, so 71.5 Hz (`foundations.ACH`) | Measured | Hunt and colleagues 2018: athorny measures fall to 0.4 to 0.6 of baseline | Mouse slices (light-released acetylcholine) and rat slices (5 µM carbachol) | "Values read off plots", estimates. |
| 10.7 | Thorny onset burst | 99.75 Hz for 24.8 ms = 5.7 Hz × 17.5 (`foundations.THORNY_ACH_BURST_HZ`) | Measured | Thorny initial frequency about 10 to about 175 Hz with light-released acetylcholine (Hunt and colleagues 2018), applied to the recorded thorny median 5.7 Hz (Linaro, Levy and Hunt 2022) | Mouse, slices | A fold change from one paper applied to the baseline of another; values read off plots. |
| 10.8 | Adaptation | Off (`foundations.adapt_at`) | Assumed | `docs/e10_protocol.md`, change 20: acetylcholine blocks the adaptation current (abstracts only) | | |
| 10.9 | Depolarisation of pyramidal cells | Not entered | Assumed | `docs/e10_protocol.md`, change 18: the recorded 4.8 mV and the model's threshold "are not on one scale"; recorded as a departure | | Recorded in mouse slices (Prince and colleagues 2021). |
| 10.10 | When the factors apply | At study only (`foundations.ach_at`) | Assumed | `docs/e10_protocol.md`, change 19: scopolamine in CA3 disrupted encoding and not retrieval (Rogers and Kesner 2004, abstract only) | | |

## 11. CA1

| # | Quantity | Value in use (where) | Status | Source or basis | Species, preparation | Unit match and notes |
|---|---|---|---|---|---|---|
| 11.1 | Cells | 32,000 | See 1.2 | | | |
| 11.2 | Plateau share at study | 0.5%, 160 cells | See 1.6 | | | |
| 11.3 | Which cells have a plateau | The most driven 160 by entorhinal input through a fixed random projection with weights uniform in [0, 1), taken relative to the baseline in row 2.13 (`modules.CA1BTSP`, `foundations.plateau_source`) | Assumed | `docs/e4_protocol.md`: "structural, stand-in" for a plateau threshold | | |
| 11.4 | CA3-to-CA1 connection probability | 0.6 (`MODEL["ca1_connect"]`) | Assumed | Wu and Maass 2025, a model's value (`docs/e4_protocol.md`) | | No recording is cited for it in the repository. |
| 11.5 | Chance that an eligible synapse changes (`ca1_gate`) | 0.5: a synapse from an active CA3 cell onto a plateau cell flips between 0 and 1 (`MODEL["ca1_gate"]`; `recognition.CA1Sparse.btsp`) | Assumed | Wu and Maass 2025, Equation 1, a reduction of recorded plasticity to binary synapses (`modules.CA1BTSP` docstring) | | |
| 11.6 | What fires CA1 at recall | CA3 input alone; a cell with no CA3 input stays silent; the 160 most driven cells fire (`foundations.CA1Quiet`) | Measured | Takahashi and Magee 2009: entorhinal input alone gave 0.1 action potentials against 2.2 for CA3 input | Rat, slices | The fixed count of 160 firing cells is a stand-in for feedback inhibition (`docs/e4_protocol.md`). |
| 11.7 | Gain from direct entorhinal input | × 1.30 on the CA3 drive of cells whose entorhinal input from the test picture would reach a plateau (`foundations.PLATEAU_GAIN`) | Measured | Bittner and colleagues 2015: plateaus raise a CA1 cell's in-field peak firing rate by about 30% | Mouse, awake, in vivo | Mismatch: a rise in peak firing rate of place cells, used as a multiplier on synaptic drive before the most driven cells are picked. |
| 11.8 | Return path to entorhinal cortex | CA1-to-EC weights grow by CA1 activity × entorhinal activity in the same presentation, with no ceiling (`modules.CA1BTSP`) | Assumed | Docstring: Wu and Maass's second step without their ceiling of 1, because the codes are graded | | |
| 11.9 | CA1 with CA3 removed | The test picture's own plateau cells fire, and their return synapses give back a code (`foundations.Memory.no_ca3`) | Contradicted | `docs/e10_protocol.md`, amendment: the arm stands for CA1 driven by its entorhinal input alone | | `results/e39_arms.md`, section 6: "The arm contradicts the model's own rule" (11.6), and fires CA1 without CA3 as sharply as CA3 does "against slice and silencing recordings" (`docs/sources/ca1_direct_route.md`). Recordings on removing CA3 are mixed and none tested lures. |

## 12. Readouts and decision

| # | Quantity | Value in use (where) | Status | Source or basis | Species, preparation | Unit match and notes |
|---|---|---|---|---|---|---|
| 12.1 | Hippocampal signal R1 (E37, E38) | Cosine between the test picture's entorhinal code and the code CA1 returns (`foundations.signals_for`) | Assumed | `docs/e10_protocol.md`, Terms: "computed outside the circuit, a stand-in for CA1's mismatch signal" | | A lure's highest possible R1 is its own similarity to its source, so R1 cannot make a lure look like a repeat; a person with DG damage called lures old about five times as often as similar (Baker and colleagues 2016), and human CA1 responds to lures 0.59 to 0.83 of the way toward a repeat (Bakker and colleagues 2008) (`results/e39_arms.md`, section 6). |
| 12.2 | Retrieval-strength readout B (E40 on) | Largest overlap of CA3's final state with any stored CA3 pattern (`best_overlap`; `scripts/e40_score.py`) | Assumed | `docs/e40_protocol.md`: "no recording measures it" | | Code comment and protocol disagree: the `foundations.py` docstring says nothing reads a list of stored patterns to answer and that such overlaps are logged as checks; B answers from that logged overlap. |
| 12.3 | "New" threshold | The level below which 0.820 of background foils fall (`e37_score.P_NEW_FOIL`) | Fitted | Target: young adults' p(new given foil) 0.820 (Stark and colleagues 2013, Table 2). Search: a quantile of the signal on 40 background lists | Human, behaviour | |
| 12.4 | "Old" threshold | E37: the level 0.812 of background repeats exceed. E38 on: the level at which the whole rule calls 0.812 of background repeats old (`e37_score.P_OLD_REP`; `e38_score.thresholds`) | Fitted | Target: young adults' p(old given repeat) 0.812 (Stark and colleagues 2013, Table 2). Search: quantile; from E38, a grid of 401 quantiles averaged over 20 familiarity draws | Human, behaviour | E37's version let familiarity add old answers on top (REC 0.905 against people's 0.786). |
| 12.5 | Familiarity strength | Foils N(0, 1), repeats N(1.42, 1), drawn per item (`e37_score.Z_REP`, `fam`) | Measured | Kirwan and colleagues 2012, patients with hippocampal damage | Human, patients, behaviour | Drawn at patients' strength, so the arm with no hippocampus matches patients by construction (`docs/e37_protocol.md`). |
| 12.6 | Familiarity of a lure | N(0.68 × keep / mean keep, 1) (`e37_score.Z_LURE`) | Assumed | No source is given for scaling a lure's familiarity by its keep. The mean, 0.68, is measured (Kirwan and colleagues 2012) | Human, patients, behaviour (the mean) | |
| 12.7 | Independence and spread of familiarity | Independent of the hippocampal signal; sd 1 for every item type (`e37_score.fam`) | Assumed | `docs/e37_protocol.md`: "independent of the hippocampal signal"; familiarity "is not a module here" | | |
| 12.8 | Familiarity criterion | Set so that 2.6% of background foils are called old under the whole rule (`e37_score.FOIL_OLD`, `crit`) | Fitted | Target: young adults' p(old given foil) 0.026 (Stark and colleagues 2013). Search: grid from −2 to 6 in 801 steps | Human, behaviour | |
| 12.9 | Decision rule | Old if the signal passes the "old" threshold, or if familiarity passes its criterion and the signal passes the "new" threshold; new if the signal is below the "new" threshold; otherwise similar (`e37_score.score`). Protocols call this "gated familiarity" | Assumed | `docs/e37_protocol.md`: "assumed rule" | | Recordings fit a recollection-first rule with a separate familiarity route; none measures a weight or compares rules (`docs/sources/decision_stage.md`). An either-route rule does worse (`results/e40.md`, addition). |
| 12.10 | Number of familiarity draws | 20, rates averaged (`e37_score.DRAWS`) | Assumed | Basis not found in the repository | | A scoring setting. |
| 12.11 | Criterion with no hippocampus | Set so 0.80 of repeats are called old (`e37_score.score`) | Fitted | Target: patients' old rate to targets, 0.80 (Kirwan and colleagues 2012) | Human, patients, behaviour | Reported, not counted as a test. |
| 12.12 | Thresholds for lesion arms | The intact model's thresholds and criterion (primary); the arm's own (reported) | Assumed | `docs/e34_protocol.md`: "damage does not retune the criterion" | | `results/e40.md`: the reading of the no-DG arm changes with this choice. |

## 13. Lesion arms

| # | Arm | What it removes (where) | When | Status | Source or basis | Notes |
|---|---|---|---|---|---|---|
| 13.1 | No DG (`no_dg`) | Mossy excitation and its feedforward inhibition. Stored patterns are the 68 CA3 cells with the most connected active perforant inputs, picked as a fixed count (`foundations.pp_patterns`; `recall`: `with_dg`) | Study and test | Assumed | `foundations.run_list` comment: without DG, CA3 stores the perforant path's own patterns (E8b) | Gains stay the intact model's. Patient BL's damage also took part of CA3 (`docs/e40_protocol.md`). Against recordings after DG loss the arm matches fewer active CA3 cells and distinct patterns for different inputs, and misses the overlap of similar inputs (`results/e44.md`). |
| 13.2 | No recurrent synapses (`no_recurrent`) | Every recurrent weight set to 0 (`foundations.recall_arms`) | Test only; study is intact | Assumed | | The stored patterns were formed with recurrent input present. |
| 13.3 | No CA3 (`no_ca3`) | CA3's output to CA1; CA1 fires the test picture's plateau cells (`foundations.Memory.no_ca3`) | Test only; CA1 learned from intact CA3 | See 11.9 | See 11.9 | Contradicted; counted once, in row 11.9. |
| 13.4 | Partial CA1 (`ca1_partial`) | 57% of CA1 cells, chosen at random (`foundations.CA1_LOSS`, `ca1_survivors`, `CA1Partial`) | Study and test | Measured | Case BR, about 57% CA1 volume loss on MRI (Mitchnick 2023). Human, one case | Mismatch: a volume loss "taken as cell loss" (`docs/e10_protocol.md`, Free parameters). |
| 13.5 | No hippocampus | The hippocampal signal; familiarity alone answers (`e37_score.score`) | Test only (scoring) | Assumed | `docs/e37_protocol.md`: patients' pattern by construction | Not a test of the model. |

## List (a): every scaling choice

- 1.2 Network size: 1/500 of human cell counts.
- 1.3 Entorhinal units: 20,449, not scaled with the other regions.
- 4.1 Mossy inputs per CA3 cell: the human count of 280 kept, so the connection probability is about 500 times a human's.
- 5.1 Entorhinal synapses per CA3 cell: the rat's share kept, giving 710 where the rat's count is 3,750.
- 7.2 Recurrent wiring: a dense stand-in that keeps each cell's expected input and its spread, with about 34 pattern cells feeding a stored cell against about 430 at human count.

Two rows are not scaling choices but follow from them: the list stays at 128 pictures while the network shrinks (1.8), and three pathways are scaled by three different rules (1.9).

## List (b): every contradicted or mismatched row

Contradicted:

- 1.5 CA3 pattern size of 2%: above the recorded per-event shares of about 1% and 0.54% (`results/e42.md`).
- 2.10 Repeat shown as an exact copy: "wrong against every recording in hand" (`results/e39_arms.md`).
- 7.7 Plateau probability 0.30: above the recorded 0.05 to 0.09 per experience by the result files, at the top of the recorded range by the protocol's corrected count.
- 11.9 and 13.3 CA1 with CA3 removed: fires CA1 from entorhinal input alone, against the model's own rule and against slice and silencing recordings.

Unit, denominator or preparation does not match:

- 1.4 and 3.6 DG active share: a count over a session of exploration, used per 56 ms event.
- 2.2 Entorhinal active share: checked against a per-125 ms range.
- 2.4 Unrelated overlap: Arc counts over minutes, used per event; not recorded for single pictures.
- 2.5 Lure keep: recorded in monkey IT, used as the entorhinal value; binary and graded readings differ (0.29 to 0.41 against 0.59 to 0.68).
- 4.3 Mossy strength: a slice value with inhibition not preserved, used in place of an in-vivo value.
- 4.7 Mossy feedforward inhibition: the response to a lit group of granule cells, used as one response per event.
- 4.12 Dentate drive at recall × 0.2: the largest drug-induced cut that left recall intact, used as the normal drive at recall.
- 5.1 Perforant synapse count: 710 against the rat's 3,750 (also a scaling choice).
- 5.3 Perforant unit size: a model's prediction; one result file calls it measured.
- 5.5 Perforant potentiation × 3: fitted, above every measured value (at or below about × 2), short of its own target on E37's lists, and due to be refitted at the rat's synapse count.
- 5.7 Perforant feedforward inhibition ρ 0.85: a current ratio at saturation, converted by driving forces.
- 6.3 Athorny threshold: a ratio of injected currents used as a ratio of synaptic inputs.
- 7.2 Recurrent stand-in: spread from the rat's connection probability, ratios from mouse rates.
- 7.4 Recurrent potentiation × 1.78: 300 pairings in a slice, used for one viewing.
- 7.5 Share potentiated per event 0.0785: percent per spike read as a share of synapses, extrapolated below the measured spike count, with spikes per picture from human patients.
- 8.5 Recall gain: fitted to a cell count; the resulting inhibition per firing cell is weak beside recorded CA3 inhibition (`results/e44.md`).
- 8.6 Athorny inhibition × 1.83: synapse counts used as strength.
- 9.3 Windows of 56 ms: one theta half-cycle of a running rat, used for a 2 s viewing by a person.
- 11.7 CA1 gain 1.30: a rise in place-field peak firing, used as a multiplier on synaptic drive.
- 12.1 Readout R1: by construction cannot give the DG patient's error (`results/e39_arms.md`).
- 13.4 Partial CA1 lesion: volume loss taken as cell loss.

Code and documents disagree:

- 4.3 and 4.7: the `foundations.py` docstring and `feedforward_inhibition` describe the failed `full` condition (2.29 units of mossy excitation, inhibition per active input); the candidate uses 17.1 units and one inhibitory response per event.
- 5.3: code and protocol call the perforant unit size a model prediction; `results/e46.md` calls it measured.
- 7.7: the protocol's recorded range for the plateau probability is 0.09 to 0.30; two result files give 0.05 to 0.09.
- 12.2: the `foundations.py` docstring says no answer reads the list of stored patterns; readout B does.

Basis not found in the repository: the 0.99 cap on lure keep (2.8), the 512 items behind CA1's baseline (2.13), the uniform spread of mossy weights (4.4), and the 20 familiarity draws (12.10).

## Changes since this ledger was written (added 2026-11-27)

- 5.1 Perforant synapses per CA3 cell: 3,750, the rat's count, from E47 on (`e47_run.PP_DEGREE`). No longer scaled. Measured.
- 5.5 Potentiated over unpotentiated perforant synapse: x1.567 from E47 on (`e47_run.L_PP`), the measured value. The fitted x3 is dropped; CA3's keep ratio is 0.89 to 1.05 without it (`results/e47.md`). Measured. Fitted values: 10.
- 12.4, 12.8, 12.9 Decision rule and criteria, from E52 on: recalled if CA3's best overlap passes n; a recalled item is old if the DG support signal passes s or familiarity passes c, otherwise similar; not recalled is new (`e52_score.py`). n, s and c are set from people's foil and repeat totals on background lists. Assumed rule, fitted criteria; predicted unseen lists in E52.
- 12.6 Familiarity of a lure: the proportional rule gives a repeat 1.00 against the recorded 1.42 (`results/e51.md`). Contradicted at that point; a line through the recorded repeat and mean-lure strengths is scored beside it. Contradicted values: 5.
- New row, DG support signal: share of connected recurrent pairs that are potentiated among the 68 CA3 cells a test item's mossy input selects (`e49_support.support`). Computed from the model's own synapses; how a downstream cell would read it is not modelled. Assumed readout.
