# Recorded CA3 completion beside the model's, at the same change of input

Built by `scripts/e13_model_curve.py` and `scripts/e13_matched_input.py`; arithmetic on E10's scored evaluation file (`cand_p0.30`, seeds 300 to 309, intact arm) and on read sources (`results/source_data/e12_sources.json`, group `ca3_completion`; `results/source_data/e13_sources_inputs.json`). No model was run.

A value is normalised within its own study: (changed − unrelated) / (same − unrelated). For CA3 the three are its overlap after a moderate change, between unrelated inputs, and for the same input twice. For the model the input is the vision code (overlap 0.397 between unrelated drawings on evaluation lists) and CA3 completion is the overlap of a test drawing's final CA3 state with its studied drawing's stored pattern (chance 0.02; an exact repeat 0.545).

## The model's curve

| Test items | Input overlap kept (normalised) | CA3 completion (normalised) | DG overlap with the studied pattern |
|---|---|---|---|
| repeats | 1.00 | 1.00 (raw 0.545) | 1.00 |
| closer lures C1 | 0.49 | 0.56 | 0.73 |
| C2 | 0.42 | 0.37 | 0.58 |
| C3 | 0.33 | 0.26 | 0.48 |
| C4 | 0.26 | 0.20 | 0.40 |
| C5 | 0.22 | 0.16 | 0.34 |
| other-drawer lures | 0.29 | 0.11 | 0.21 |

Binned over the 30,720 closer and other-drawer lures, normalised completion is 0.10 at an input of 0.07, 0.18 at 0.25, 0.40 at 0.45 and 0.57 at 0.53. CA3 keeps about as much of a lure's input change as the input itself carries, a little less below an input of 0.45 and a little more above it. An exact repeat, identical input through DG and perforant path, returns 0.545 of its stored pattern.

## Needed against recorded

| Source | Change | Recorded CA3 (normalised) | Input change | Model at that input | Reading |
|---|---|---|---|---|---|
| Vazdarjanova and Guzowski 2004, Arc | box altered (objects moved, swapped, or the box in a new room) | 0.73 (0.70 to 0.77; A/A′ read from Fig. 4a by eye) | not recorded; CA1 in the same rats keeps 0.52, used as a proxy | 0.55 at the proxy | the model is 0.19 below; it would need 0.79 of its input kept to reach 0.73 |
| Cooper and colleagues 2022, Arc | objects 70% against 90% alike on the same track | 0.48 (CA3 "not different" from LEC's "around 0.4", with Vazdarjanova and Guzowski's CA3 same and unrelated values) | LEC layer II around 0.4 against 0.31 to 0.36 for two environments; LEC's own same-track overlap not recorded, so at most 0.06 to 0.13 | at most 0.12 | the model is below unless LEC's same-track overlap is under 0.44 to 0.49 |
| Lee and colleagues 2004; Neunuebel and Knierim 2014; Neunuebel and colleagues 2013 | local and global cues rotated apart by 45° to 180° | 52% (Lee) and 31% (Neunuebel) of CA3 fields follow the local cues | LEC 9% and MEC 9% of cells follow the local cues; DG 19% | no counterpart | CA3 follows the local frame in 3 to 5 times the share of its entorhinal inputs; a share of cells, not an overlap |
| Leutgeb and colleagues 2005, Science, Table 1 | black against white box | 0.65 (population-vector r of rates) | MEC grid maps reported unchanged (secondary); CA1 0.83 | 0.78 at CA1's change | recorded CA3 changes more than CA1, by rate; the model's 0/1 states carry no rate |
| same | circle against square box | 0.29 | CA1 0.55 | 0.56 | as above |
| Leutgeb and colleagues 2005, Neuron | box morphed from square to circle in seven steps | CA3 r 0.91 at one step, 0.50 at six, "in approximately equal steps" | not recorded | none | CA3 changes gradually, as the model's curve does |

Guzowski, Knierim and Moser 2004 draw CA3 as a sigmoid against input change and CA1 as close to linear, but their figure is a schematic: the input change was assumed, not measured. So the CA1 proxy in rows 1 and 4 to 5 rests on that hypothesis.

## Reading

On the Arc measures, which count the same cells active twice as the model's completion does, recorded CA3 keeps more of its pattern than the model does at the same input change: 0.73 against 0.55 at Vazdarjanova and Guzowski's altered box with CA1 as the input proxy, and 0.48 against at most 0.12 in Cooper and colleagues' rats unless LEC's own same-track overlap is low. In the cue-conflict recordings CA3 holds the local frame in far more cells than its inputs do. On the rate measures (Leutgeb and colleagues 2005) CA3 changes more than CA1, and the model's binary states have no counterpart. The record therefore points to under-completion by the model in the measure the model uses, without fixing the input change of any one study. By the stop rule (protocol item 8) the probes of step 2 run.
