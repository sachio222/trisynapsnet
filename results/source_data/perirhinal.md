# False "old" answers to similar pictures survive hippocampal damage, and perirhinal cortex signals familiarity by weaker responses after one viewing

Recognition memory is the judgement that something has been met before. Psychologists split it into two kinds of evidence: recollection, recalling details of the earlier episode, and familiarity, a sense of having seen the item with no details attached. The mnemonic similarity task measures both against similar items. People study pictures of objects, then see repeats, lures (pictures similar to studied ones) and foils (new pictures), and answer "old", "similar" or "new" to each. Young adults call 40% of lures "old" (Stark and colleagues 2013, Table 2). A hippocampal model built from measured parts calls 1.5% of lures "old" while matching people on repeats, foils and "similar" answers, so it lacks the source of those false "old" answers.

Perirhinal cortex is the strip of cortex along the rhinal sulcus at the end of the ventral visual stream, the chain of visual areas that identifies objects. It receives most of its input from the last of those areas, inferotemporal cortex (area TE in monkeys), and sends its output to lateral entorhinal cortex, which in turn drives the dentate gyrus (DG) and CA3 of the hippocampus. Its best known signal is repetition suppression: many of its cells fire less to a picture the second time it is seen.

The sources read here support three statements. False "old" answers to lures do not fall after hippocampal damage: three amnesic patients said "old" to 54% of object lures against 46% for controls (Kirwan and colleagues 2012). Damage to perirhinal cortex that spares the hippocampus lowers familiarity and leaves recollection intact in people, and removes object recognition in monkeys and rats. And perirhinal and TE cells signal that a picture was seen once before by firing less, from a single viewing, for minutes to about a day, through a form of long-term depression (LTD), a lasting weakening of active synapses, that has been measured in perirhinal slices. What has not been measured is how perirhinal cells respond to a lure, how large one viewing's suppression is in perirhinal cells, and the size of single perirhinal-to-entorhinal connections.

All values, exact quotes and locations are in `perirhinal.json`, one entry per finding. Entries marked "abstract only" come from studies whose full text could not be read legally; "secondary" entries report a study as described by the paper that was read. Lesion results are listed apart from drug, inactivation, ageing and recording results.

## Lesions

| Finding | Species, preparation | Source and location |
|---|---|---|
| p(old \| lure) for objects 0.54 (SD 0.07) in patients against 0.46 (0.18) in controls; faces 0.22 against 0.28; p(old \| lure) minus p(old \| foil) 0.26 against 0.21 (p = 0.66). "Similar" answers to lures fell (0.29 against 0.51) and "new" answers rose (0.17 against 0.03) | Human, 3 patients with hippocampal volume reduced by 33 to 44%, no other medial temporal region reduced | Kirwan and colleagues 2012, Results, Table 2 |
| Familiarity below every control (z −1.83, −2.12, −1.98 across three methods), recollection above average (z 3.65), more "know" answers to new words (z 5.47); worse at a 400 ms response deadline | Human, one patient after left resection of amygdala, perirhinal and entorhinal cortex, hippocampus spared | Bowles and colleagues 2007, Results, Fig. 2 |
| Right posterior perirhinal cyst impaired perception of similar faces; memory for a studied face among similar lures was spared | Human, 3 patients with focal lesions | Inhoff and colleagues 2019, Abstract, Discussion |
| Perirhinal ablation gave a deficit on delayed nonmatching-to-sample nearly as severe as entorhinal plus perirhinal ablation | Rhesus monkey, aspiration lesions | Meunier and colleagues 1993, abstract only |
| Perirhinal lesions impaired recognition at the shortest delay on two tasks; hippocampal lesions only at 60 s or more | Rhesus monkey | Nemanic and colleagues 2004, Abstract |
| Perirhinal plus postrhinal lesions impaired object recognition at every delay; hippocampal lesions did not | Rat, excitotoxic lesions | Winters and colleagues 2004, Results |
| Lesions impaired recognition of objects that shared features | Rat | Bartko and colleagues 2007, Abstract |
| After perirhinal lesions rats treated novel objects as familiar; keeping them in the dark during the delay prevented it | Rat | McTighe and colleagues 2010, abstract only; described in full by Romberg and colleagues 2012, Discussion |

Kirwan and colleagues do not name perirhinal cortex as the source of the surviving "old" answers. Their patients also called 21% to 28% of unrelated foils "old", far above the 2.6% in the task norms, so the cleaner lure-specific figure is p(old | lure) minus p(old | foil), 0.21 in controls and 0.26 in patients for objects. The rat result of McTighe and colleagues runs the other way from a lost signal: without perirhinal cortex, new objects felt familiar, which the authors attribute to familiarity judged from simple features shared by many objects.

## Drugs, inactivation and ageing

| Finding | Species, preparation | Source and location |
|---|---|---|
| Blocking AMPA-receptor removal, the step that expresses LTD, in perirhinal cortex abolished object recognition at 5 min and 24 h (discrimination ratio −0.10 against 0.41 and 0.37); spatial object-in-place memory intact | Rat, viral peptide expression, 8 per group | Griffiths and colleagues 2008, Results, Fig. 2 |
| Scopolamine, a muscarinic blocker, abolished object recognition when given before study, systemically or into perirhinal cortex, and had no effect after study | Rat | Warburton and colleagues 2003, Results, Fig. 1A |
| With age p(old \| lure) rises from 0.40 (ages 20 to 39) to 0.48, 0.55 and 0.59; repeats stay near 0.81 | Human, 98 adults | Stark and colleagues 2013, Table 2 |
| Aged rats treated novel objects as familiar | Rat | Burke and colleagues 2010, Abstract |
| Aged rats were impaired against lures sharing more features with the target | Rat | Johnson and colleagues 2017, Abstract |
| Older adults showed lower anterolateral entorhinal and higher DG/CA3 activity on object lures, and no age effect in perirhinal cortex | Human, fMRI | Reagh and colleagues 2018, Results, Discussion |

## Familiarity signal

| Finding | Species, preparation | Source and location |
|---|---|---|
| 454 of 1,162 visually responsive cells in TE, perirhinal and entorhinal cortex (38%) responded by familiarity or recency; 98% of these by decreases; hippocampus 1 of 40. Memory spans of about 24 h; familiarity-type decrements took 4 to 8 min to develop | Rhesus monkey, 2,072 cells | Xiang and Brown 1998, abstract only |
| 120 cells (9.7% of visually responsive) fired less on the second viewing; decrements held across 20 or more intervening pictures; 6 cells kept a difference after more than 24 h | Rhesus monkey, 2,705 cells | Fahy, Riches and Brown 1993, abstract only |
| About 25% of perirhinal cells respond strongly to novel objects and weakly to seen ones; about 10% are "novelty" cells; response differences within 100 ms; 8 of 1,122 cells (under 1%) increased | Rhesus monkey, review of recordings | Bogacz and Brown 2003, Introduction (secondary) |
| Suppression was largest for each cell's preferred pictures | Rhesus monkey | Li and colleagues 1993, as described by Bogacz and Brown 2003 (secondary) |
| 30 of 120 perirhinal cells responded to pictures; 19 of those 30 (16% of all) changed with familiarity, 14 by decreases | Rat, tetrodes | von Linstow Roloff and colleagues 2016, Abstract, Results |
| One viewing lowered the mean TE response by about 11% at an immediate repeat, less with each intervening picture up to 64; about half of 799 cells carried the signal; about 800 cells matched behaviour | Rhesus monkey, inferotemporal cortex | Meyer and Rust 2018, Results, Figs. 5, 8, 9 |
| Monkeys' judgments did not change with image contrast; a plain spike count changed with contrast and did not match them, and a count corrected for contrast did | Rhesus monkey, inferotemporal cortex | Mehrpour and colleagues 2021, abstract only |
| Perirhinal Fos-labelled nuclei per frame 42.5 for novel and 38.4 for familiar pictures (10% fewer) | Rat | Warburton and colleagues 2003, Table 1 |

## Plasticity

| Finding | Species, preparation | Source and location |
|---|---|---|
| 200 stimuli at 1 Hz paired with −40 mV left responses at 46% ± 6% of baseline; unstimulated input unchanged; blocked by the NMDA-receptor antagonist D-AP5 | Rat, perirhinal slices | Griffiths and colleagues 2008, Results, Fig. 1 |
| LTD of 44% ± 5% at −70 mV, removed by scopolamine; LTP (lasting strengthening) of 29% ± 7% after 100 Hz trains, unaffected | Rat, perirhinal slices | Warburton and colleagues 2003, Figs. 3 and 4 |
| The same 200 stimuli gave LTD at −40 or −70 mV and LTP at −10 mV; LTD size against calcium buffering was U-shaped | Rat, perirhinal slices | Cho and colleagues 2001, abstract only |

## Anatomy and cell numbers

| Finding | Species, preparation | Source and location |
|---|---|---|
| Visual object information from TE and rostral TEO reaches mainly perirhinal cortex | Rhesus monkey, tracing reviewed | Villard and colleagues 2024, Discussion (secondary, after Suzuki and Amaral 1994) |
| Perirhinal cortex projects to the rostral two-thirds of entorhinal cortex in a feedforward pattern | Rhesus monkey, tracing | Suzuki and Amaral 1994, abstract only |
| Perirhinal cortex projects mainly to layers II and III of lateral entorhinal cortex, area 35 more than area 36; 54 of 73 entorhinal layer II cells (74%) gave presumed monosynaptic responses to perirhinal stimulation | Rat, tracing and slice recording | Doan and colleagues 2019, Results, Fig. 2 |
| No direct perirhinal projection to DG or CA3; weak projections to CA1 and subiculum. Ventral CA1 supplies about 40% (area 35) and 54% (area 36) of hippocampal-region input back to perirhinal cortex | Rat, tracing | Agster and Burwell 2013, Introduction, Results, Table 5 |
| Area 36 sends moderate to heavy projections to ventral temporal cortex (TEv) | Rat, tracing | Agster and Burwell 2009, Results |
| Perirhinal neurons: rat 303,540, monkey 5,865,147; entorhinal: rat 640,703, monkey 3,532,411. Computed: 0.47 perirhinal neurons per entorhinal neuron in rat, 1.66 in monkey. In area 36 about 22% of neurons sit in layer II and 30% in layer III | Rat (Rapp and colleagues 2002, as tabulated), rhesus monkey stereology | Villard and colleagues 2024, Results, Tables 2 and 3 |
| Monosynaptic connections between perirhinal cells were detected from spike timing; their proportions appear only in a figure | Rat, tetrodes | Maurer and colleagues 2017, Fig. 4B |

## Models with a familiarity readout

Bogacz and Brown 2003 compare perirhinal familiarity networks. In their anti-Hebbian network, one viewing weakens the synapses from active inputs onto the active cells, as homosynaptic LTD does, so the same picture later drives those cells less; familiarity is read from the summed activity of the cell population. Measured inputs are the share of responsive cells, the sign of the change and pairwise response correlations (mean 0.05, SD 0.313; Erickson and colleagues 2000). Weight sizes, learning rate and decision threshold are not measured. Norman and O'Reilly 2003 read familiarity as the mean activity of the 10% most active cells of a 1,920-unit cortical layer trained by a Hebbian rule; layer size, activity level, 25% connectivity and learning rate (0.004) are model choices. In their simulations lure familiarity "smoothly tracks target–lure similarity", while hippocampal recall stays at floor until lures overlap studied items by more than 60%.

## Responses to similar items

No perirhinal single-cell recording of responses to lures was found among texts that could be read. The nearest measurement is Jannuzi and colleagues 2026: a repetition-suppression readout of monkey inferotemporal cells, trained on exact repeats, classified lures as repeated less often than the lures' visual similarity to the studied picture predicted, in TE as in the hippocampus (sharpening 0.21 and 0.24 in TE, 0.15 and 0.27 in hippocampus, two monkeys). Human fMRI places object-lure processing in perirhinal and lateral entorhinal cortex (Reagh and Yassa 2014, abstract only) and shows anterolateral entorhinal activity rising as lures become less similar (Reagh and colleagues 2018).

## What a measured perirhinal module would need

| Part | Measured value | Gap |
|---|---|---|
| Input | TE is the main visual input in monkeys; TEv and area 36 are reciprocally linked in rats | Connection probability and synaptic strength from TE to perirhinal cells |
| Cell number | Rat 303,540 against 640,703 entorhinal neurons (0.47 per entorhinal neuron); monkey 1.66 | Whether rat counts are per hemisphere was not stated in the table read |
| Share of cells with a familiarity signal | About 25% of monkey perirhinal cells; 38% of visually responsive TE, perirhinal and entorhinal cells; 16% of rat perirhinal cells | Perirhinal-only share in the largest monkey sample (Xiang and Brown 1998 full text) |
| Sign | Decreases in 98% of differential cells; increases under 1% | None |
| Size after one viewing | 11% mean drop in TE at an immediate repeat; 10% fewer Fos-labelled perirhinal nuclei | Perirhinal single-cell drop after one viewing |
| Onset | One viewing for recency and novelty cells; 4 to 8 min for familiarity cells; difference within 100 ms of picture onset | None for a one-viewing study list |
| Duration | Across 20 or more intervening pictures; examples to about 24 h; TE signal falls with each intervening picture up to 64 | Decay curve for perirhinal cells |
| Learning rule | NMDA-receptor-dependent homosynaptic LTD to 46% of baseline after 200 stimuli at 1 Hz; needs muscarinic activation; blocking its expression removes object recognition | Depression per synapse from one natural viewing |
| Readout | A weighted linear readout of about half of TE cells matches monkey behaviour; a raw spike count fails when contrast varies | How downstream cells read the perirhinal population; the decision threshold |
| Output | Layers II and III of lateral entorhinal cortex; 74% of recorded layer II cells monosynaptically driven; no direct DG or CA3 input; weak input to CA1 | Unitary EPSP size and connection probability onto entorhinal cells |
| Similar items | TE suppression generalises to lures less than their visual similarity predicts | Perirhinal responses to lures at graded similarity |
| Behaviour to match | p(old \| lure) 0.40 in young adults and 0.46 to 0.54 for objects with or without hippocampal damage; rises to 0.59 with age | How a familiarity signal and hippocampal recall combine into one "old" answer has not been measured |
