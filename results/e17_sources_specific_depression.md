# Repetition suppression in inferior temporal cortex is specific to the picture seen, with a related picture keeping 0.17 to 0.74 of a repeat's decrement at short lag

In the mnemonic similarity task (MST), people study photographs of objects and later call 40.3% of similar new pictures (lures) "old" (Stark and colleagues 2013). The model calls 1.5% old. E12 found one reason in the model's perirhinal familiarity module: its depression lowers the response to every picture, so a never-seen picture (a foil) keeps only 10.5% of its response after a list. E16 found that if depression were specific to each picture, a lure would need an input overlap of about 0.75 with its studied picture instead of 0.97. E17 read recordings to find how specific the decrement is.

Recordings in macaque inferior temporal cortex (IT) answer part of this. When the test picture differs from the one just seen, the response loses part of a repeat's decrement. Call that part the transfer ratio T: the decrement after a related picture divided by the decrement after the identical picture. Across three studies T lies between 0.17 and 0.74 for related pictures, and near 0 or below 0 for an unrelated picture. All of these values come from short lags, one adapter shown 0.3 to 3 s before the test. No source read measures T for a once-seen picture minutes later, which is the MST condition, and none ties T to a stated overlap of the input codes.

| Condition (macaque IT unless stated) | Decrement, identical | Decrement, related | T | Source and location |
|---|---|---|---|---|
| Single units, shape 2 morph steps away (preferred shape P; less preferred L) | 0.293 (P), 0.248 (L) | 0.188 (P), 0.184 (L) | 0.64, 0.74 | Kaliukhovich, De Baene and Vogels 2013, Table 1 (80 units, De Baene and Vogels 2010 data) |
| Multi-unit sites, highly dissimilar shapes | 0.217, 0.163 | 0.053, 0.066 | 0.25, 0.40 | same table, 468 sites |
| Different object that drives the neuron equally, test 1 (long sequences) | median index 0.40 | | 0.38 to 0.47 | Sawamura, Orban and Vogels 2006, Table 1 (%AD intercepts 53 to 62) |
| Same, test 2 (pair embedded among random pictures) | median index 0.34 | | 0.17 to 0.29 | same paper, Table 3 (intercepts 71 to 83) |
| Same picture 10° away, 300 ms adapter | 0.305 | 0.214 | 0.70 | Kuravi and Vogels 2017, Results, Fig. 4 (indices 0.18, 0.12) |
| Same picture 10° away, 3000 ms adapter | 0.387 | 0.095 | 0.25 | same (indices 0.24, 0.05) |
| Unrelated picture | | test response equals the no-adapter response | about 0 | Kuravi and Vogels 2017, Fig. 2C; Sawamura 2006, Summary |
| Different shape, same-different task | | test response enhanced | below 0 | Verhoef and colleagues 2008, Fig. 6 |

Decrements are fractions of the response to the first showing. Kuravi and Vogels report a contrast index AI = (adapter − test)/(adapter + test), converted here as 2AI/(1 + AI). Sawamura and colleagues report %AD, the share of a repeat's adaptation lost when another picture came first, at equal first responses; T = 1 − %AD/100. The arithmetic is `scripts/e17_transfer_arithmetic.py`, output `results/e17_transfer_arithmetic.json`. Every source, with preparation, denominator and location, is in `results/source_data/e17_sources.json`.

## How the decrement depends on similarity

- **It falls off gradually with change.** With the same shape at another size, IT adaptation "diminished gradually with increasing size differences" over three octaves. It was significant at 0 and 1 octave over the full 250 ms window, and at 0 octave only in the second 125 ms (Verhoef and colleagues 2008, Results; values per step in figures only). The single-unit morph data show the same: two morph steps keep 0.64 to 0.74 of a repeat's decrement.
- **It is specific beyond the cell's own tuning.** Two different objects that drive a neuron equally still cross-adapt less than a repeat. The intercepts of %AD on response difference lie at 37% to 83% across every timing and selection, and the slopes are 0.05 to 0.30. So how alike a neuron's responses to two pictures are predicts little of how much one adapts the other (Sawamura and colleagues 2006, Tables 1 to 3). By the paper's definition an intercept near 60% leaves 40% of a repeat's adaptation; one Results sentence reads it as 60% kept, which would put test 1 at about 0.60, still inside the range above.
- **Population readouts transfer less for dissimilar pictures.** Multi-unit sites with highly dissimilar shapes keep 0.25 to 0.40; the authors attribute the stronger single-unit cross-adaptation to the more similar morph pairs (Kaliukhovich and colleagues 2013, Discussion).
- **A picture the cell does not respond to leaves the next response unchanged** (Sawamura and colleagues 2006, Summary), and a different adapter gives test responses like those with no adapter (Kuravi and Vogels 2017, Fig. 2C).

## Time course and lag

- At an immediate repeat in a single-exposure task, the IT grand-mean response falls by about 11%, and the fall shrinks with the number of intervening pictures from 1 to 64 (mean delays 4.5 s to 4.8 min). Values beyond 1-back appear only in a figure (Meyer and Rust 2018, Results, Fig. 5; 799 units, 107 images).
- At short lag, repeated adapters deepen suppression (Sawamura and colleagues 2006: median index 0.40 at the first repeat, 0.57 at the ninth), while a longer single adapter does not (Kuravi and Vogels 2017: 0.21, 0.22, 0.20 for 300, 1500, 3000 ms). With a 3000 ms adapter, transfer to the same picture at another position drops from 0.70 to 0.25.
- From abstracts only, not used for values: anterior-ventral IT familiarity decrements are stimulus specific and bridge more than 150 other presentations (Li, Miller and Desimone 1993); in TE, perirhinal and entorhinal cortex, familiarity decrements take 4 to 8 min to develop and some last about 24 h (Xiang and Brown 1998).

## Mechanism with measured parameters

- **Rat perirhinal slices** (Massey and colleagues 2008): 5 Hz stimulation for 10 min gives 17 ± 4% depression of field EPSPs at 60 min (n = 10). After the animal viewed familiar pictures with that hemisphere, the same protocol gives 6 ± 5%, so viewing occludes it, and blocking muscarinic receptors during viewing removes the occlusion (16 ± 3%, n = 12). Depression stays in the stimulated pathway. This is a measured depression that depends on prior viewing and is specific to the active inputs. It does not measure specificity to one picture among similar pictures.
- **Macaque IT, optogenetics** (Fabbrini and colleagues 2019): driving a neuron with light adapts its next response little (median contrast index 0.031, against 0.176 for a repeated picture), and silencing the neuron's own response to a visual adapter leaves suppression unchanged (index −0.019). The authors conclude that suppression arises before the neuron, from its inputs, with little part for local synaptic depression or for nearby IT neurons.
- **A review** of these data states that cross-adaptation depends on how much the adapted inputs overlap the inputs of the test picture (Vogels 2016, section 2.2). That is the form of the model's E12 rule, (o − u)/(1 − u) of a repeat's decrement for a lure at overlap o and unrelated overlap u, but no recording gives o for its pictures.
- Bogacz, Brown and colleagues' familiarity networks are models, not recordings, and set nothing here.

## Kirwan and colleagues 2012, read in full

Three patients with bilateral hippocampal damage and 11 matched controls studied 30 objects and then answered old, similar or new to repeats, lures (the same kind of object, another example) and foils (Table 2, objects):

| | p(old \| repeat) | p(old \| lure) | p(old \| foil) | lure − foil | d′ repeat | d′ lure | d′ lure / d′ repeat |
|---|---|---|---|---|---|---|---|
| Patients | 0.80 | 0.54 | 0.28 | 0.26 | 1.42 | 0.68 | 0.48 |
| Controls | 0.91 | 0.46 | 0.25 | 0.21 | 2.02 | 0.57 | 0.28 |

d′ is z(old | item) − z(old | foil), equal-variance. The paper reports corrected old scores of 0.26 (patients) and 0.21 (controls), not different (t(12) = 0.45). Patients said "similar" to 0.29 of lures and controls to 0.51. Over faces and objects combined, p(old | lure) is 0.38 and 0.37; that is the pair an earlier note (`docs/e8c_paper_notes.md`) cites, while E11's 0.54 and 0.26 are the object rows. Both match Table 2.

## What the recordings imply, and whether they set the rule at both ends

**Transfer from similarity to suppression.** At short lag, IT transfers 0.17 to 0.74 of a repeat's decrement to a related picture, falls off gradually as the change grows, and transfers about none to an unrelated picture. That is picture-specific depression with a graded transfer, the property the module lacks: in the module a foil loses 89.5% of its response, where the recordings give an unrelated picture about 0. The data fit a rule in which the decrement follows the overlap of the inputs two pictures share, which is the E12 form. They do not fix its slope, because no source states the input overlap of its picture pairs.

**Can the rule be set at both ends of a source-stated range?** Only in a borrowed form. A range exists for T itself, 0.17 (Sawamura and colleagues 2006, test 2) to 0.74 (Kaliukhovich and colleagues 2013, Table 1), with an unrelated picture at 0. It comes from short-lag adaptation with one adapter 0.3 to 3 s before the test, while the MST tests each picture once, minutes after study, with many pictures between. No read source measures T for that case, and the only source with a lag series (Meyer and Rust 2018) has no variant pictures. So the ends T = 0.17 and T = 0.74 can be declared with their basis stated as short-lag IT adaptation borrowed for long-lag familiarity. They are not a measured range for the module's condition, and a rule written in terms of the model's layer II overlap has no source-stated ends at all.

**Could a picture-specific rule at those ends give Kirwan's 0.26?** Yes, by arithmetic, for E12's path (vision code, perirhinal stage, layer II, module; `results/e12_shared_depression_solve.json`, picture_lo, 10 evaluation seeds):

- With picture-specific depression and δ = 0.44, foils keep their response and a repeat shifts by R = 7.26 ± 0.30 foil sd. A lure shifts by T × R. At the foil anchor (2.6% of foils called old), lures are called old 0.26 above foils when T × R = z(0.974) + z(0.286) = 1.378 sd, so T = 0.19.
- At T = 0.17 the excess is 0.21; at T = 0.74 it is 0.97. E12's own rule at the C1 lure overlap, (0.297 − 0.155)/(1 − 0.155) = 0.168, gives 0.21. So the need, 0.19, sits inside the recorded range, near its low end.
- R = 7.26 calls nearly every repeat old, while the patients called 0.80 old. If δ at test after a list were lower, so that R gave 0.80 old at the foil anchor (R = 2.78), the need rises to T = 0.49, against the patients' own d′ ratio of 0.48. The excess is then 0.05 at T = 0.17 and 0.52 at T = 0.74.

At both settings of R the two ends bracket 0.26, so a picture-specific rule run at T = 0.17 and T = 0.74 could plausibly reach the patients' rate. E11's version of the module, which reads the vision code directly and keeps shared depression, gives 0.027 above foils with the hippocampus removed (`trisynapsnet-e11/results/e11.md`). The arithmetic assumes foils lose nothing, Gaussian rates with the foils' initial spread, and one criterion. It has not been run.

## Limits

- Every transfer value is from macaque IT at short lag; perirhinal single-unit data on similar pictures were found only in abstracts or not at all. Human data read are behaviour (Kirwan and colleagues 2012) and BOLD in functional MTL regions with no perirhinal region reported separately (Motley and Kirwan 2012).
- De Baene and Vogels 2010, Li, Miller and Desimone 1993 and Xiang and Brown 1998 were not open; only abstracts or a review's statements were read, and none sets a value here. Earlier perirhinal LTD papers (Ziakopoulos and colleagues 1999, Cho and colleagues 2000, Griffiths and colleagues 2008) were not read.
- Sawamura and colleagues' related pictures are different objects matched by one neuron's response, not variants of one photograph; Kaliukhovich and colleagues' are morphs of abstract shapes; Kuravi and Vogels' are one picture at two positions. None is an MST lure.
- Kirwan and colleagues' foil rate in the similarity blocks (0.28) is ten times the model's foil anchor (0.026), so the 0.26 excess is compared at the model's own anchor, not at the patients'.
