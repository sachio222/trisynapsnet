# E16 protocol: would photographs of everyday objects give the model lures similar enough to call "old" as often as people do?

Written on 2026-11-24, before any E16 step. This file is never edited after the first step; later changes are appended as dated additions, each written before the step it covers.

In the mnemonic similarity task (MST), people study pictures of everyday objects, then answer "old", "similar" or "new" to repeats, to lures (similar pictures of the same kind of object) and to foils (new pictures). People call 40.3% of lures "old" (Stark and colleagues 2013); E10's best hippocampus (`cand_p0.30`) calls 1.5% old. The model sees handwritten Omniglot characters, and its lures are distorted copies of studied drawings. E16 asks whether photographs of everyday objects, which the MST uses, would give lures that overlap their studied pictures enough to close the gap.

## Terms and values carried in (read in `results/e12_lure_overlap_solve.md` and `results/e12_backward_solve.json`)

- **Overlap.** E10's Arc similarity score (Vazdarjanova and Guzowski 2004), `trisynapsnet.model.entorhinal.pair_score` and `score`: for two binary patterns, the phi coefficient, 0 for independent patterns and 1 for identical ones.
- **Vision code.** E10's front end, a single-layer sparse convolution trained on Omniglot drawings, 20,449 numbers per drawing; a unit counts as active when its value is positive. Active share 0.063; overlap between unrelated drawings 0.373; a C1 lure (the most similar distortion level) overlaps its studied drawing by 0.698.
- **Layer II path.** E12 feeds the vision code to a perirhinal stage, then a lateral entorhinal layer II stage (`entorhinal.Stage`: 20,449 cells, 710 random inputs per cell, the most driven share of cells fire per drawing). At picture_lo the shares are 0.417 (perirhinal) and 0.356 (layer II). There the C1 lure overlap falls to 0.297 and unrelated overlap to 0.155.
- **Need at layer II.** With unrelated overlap 0.155 at layer II, E12's familiarity module would need a C1 lure overlap of about 0.636 ± 0.018 (readout P3) to call 40% of lures old at a foil anchor of 2.6%. The threshold map in that file gives 0.971 as the vision-code lure overlap that would produce it, with both stages kept.

## Step 2. Arithmetic and a synthetic probe, no images

1. Recompute the threshold-map inverse: the input lure overlap that gives layer II C1 lure overlap 0.636 at the picture_lo shares, at the vision code's unrelated overlap.
2. Because the map overshoots the simulated C1 lure output (0.318 against 0.297 in E12), run the implemented two-stage chain (`entorhinal.Stage`, k 710, picture_lo shares, 20,449 cells) on synthetic binary inputs at active share 0.063: a shared Gaussian factor sets unrelated overlap near 0.373, and a second weight sets each lure's overlap with its source over a grid from about 0.70 to 0.995. Read the input overlap at which layer II C1 lure overlap reaches 0.636 by interpolation. Run time expected under 10 minutes; one process.
3. Also report, from the same runs, layer II unrelated overlap, so a later input code with a different unrelated overlap can be set beside it.

**Prediction 1.** The needed input lure overlap lies between 0.96 and 0.99 by both the map and the probe; the probe gives the higher value.

**Stop rule 1.** If the needed input lure overlap is 0.98 or more, or layer II never reaches 0.636 below an input overlap of 1, photographs cannot fix the gap through lure overlap. Record that and skip to the summary (step 5); no images are collected.

## Step 3. Images (private probe, only if stop rule 1 is not met)

4. About 30 lure pairs of everyday objects (two photographs of one kind of object differing slightly in colour, orientation, shape detail or number, isolated on plain backgrounds where possible) and about 30 unrelated objects as foils, from a web image search. Images stay in a private scratch folder and are never committed; only a JSON list of URLs and pair labels is committed. The pairs are picked by eye and are not matched to MST lure bins.

## Step 4. Lure overlap in a pretrained object network

5. ResNet-50 with ImageNet weights (torchvision), standing in for object-selective cortex. Three declared layers: layer3 output, layer4 output (both spatial maps) and the 2,048-unit pooled output. Each image's response is made binary by keeping its top 6.3% of units (the vision code's active share), and overlap is the same Arc score.
6. Report for each layer: lure-pair overlap (median, range, interquartile range) and foil-pair overlap (all pairs among foils). The verdict uses the layer with the highest median lure overlap, the end most favourable to photographs.
7. Push each layer's measured lure and foil overlaps through the same layer II arithmetic (threshold map, picture_lo shares), so the comparison also holds if the photo code's unrelated overlap differs from 0.373.

**Prediction 2.** Median lure-pair overlap lies between 0.4 and 0.8 in every layer, and fewer than one pair in ten reaches the step-2 need. Foil overlap lies between 0.05 and 0.4.

**Stop rule 2.** If the most favourable layer's median lure overlap is below the step-2 need by more than 0.1, photographs do not close the gap through lure overlap, and no front-end rebuild probe follows.

## Step 5. Summary

8. `results/e16.md`: answer first, then a table of needed and measured values, then what the result means for a full front-end rebuild on photographs.

## Limits declared now

- E10's own hippocampus reads the vision code without layer II; the need computed here is for E12's path, the one with a solved need.
- Web photographs picked by eye are not the MST's pictures, whose licence does not cover reuse (`results/e15.md`).
- An ImageNet network is a stand-in for object-selective cortex, not a recording of it.

## Addition 1 (2026-11-24, after step 2, before any image search)

Step 2 gave a need of 0.967 to 0.971 (`results/e16_needed_input_overlap.md`), below the 0.98 bound, so step 3 runs.

- **Search.** Google Images through treg's Serper endpoint, $0.002 per query, one query per object kind (30 lure kinds, 30 foil kinds), about $0.12 in all. Queries name only the object and "white background".
- **Web pairs.** For each lure kind, the first two results that download and decode form the pair: two photographs of one kind of object, which differ in colour, shape detail or orientation by however much the two products differ. Each foil kind gives one image.
- **Edited pairs, added as the end most favourable to photographs.** Each lure kind's first image is also paired with its own mirror image (orientation change) and with a copy whose hue is rotated by 60 degrees (colour change). These are closer than most MST lures, so they bound the measured range from above.
- Predictions 2 and stop rule 2 apply to the web pairs. Prediction 3, for the edited pairs: mirror and hue pairs give higher overlap than web pairs, and their median still lies below the need in every layer.
