# To be called "old" as often as people's lures, a lure would need to overlap its studied picture by about 0.97 in the vision code

Built by `scripts/e16_needed_input_overlap.py` (`results/e16_needed_input_overlap.json`). Arithmetic plus a synthetic probe of the implemented relay stages, about 16 s of compute; no images and no hippocampal run.

In E12, the vision code (E10's front end, a unit active when its value is positive, active share 0.063) feeds a perirhinal stage and then an entorhinal layer II stage. Each stage has 20,449 cells, each cell takes 710 random inputs, and the most driven share of cells fires per picture: 0.417 in the perirhinal stage and 0.356 in layer II (the picture_lo shares). Overlap is the Arc similarity score, the phi coefficient of two binary patterns: 0 for unrelated patterns, 1 for identical ones. E12's familiarity module would need a C1 lure to overlap its studied drawing by 0.636 ± 0.018 in layer II, with unrelated drawings at 0.155 there (`results/e12_lure_overlap_solve.md`, readout P3). The Omniglot lures give 0.297.

| Method | Unrelated overlap, input → layer II | Input lure overlap needed for layer II 0.636 | Band for need ± sd (0.618 to 0.654) |
|---|---|---|---|
| Threshold map, both stages (E12's arithmetic) | 0.373 → 0.150 | 0.971 | 0.965 to 0.976 |
| Implemented stages, synthetic inputs, wiring seed 1601 | 0.374 → 0.149 | 0.969 | 0.963 to 0.974 |
| Implemented stages, synthetic inputs, wiring seed 1602 | 0.374 → 0.154 | 0.967 | 0.961 to 0.972 |
| Vision code now (Omniglot C1 lures) | 0.373 → 0.155 | has 0.698 | |

Layer II lure overlap against input lure overlap on the synthetic inputs (16 lures per level, seed 1601): 0.780 → 0.378, 0.894 → 0.491, 0.950 → 0.585, 0.972 → 0.646, 0.986 → 0.715, 0.996 → 0.834. Seed 1602 differs by under 0.01 at every level.

**Reading.** The two relay stages compress similarity: an input lure must overlap its source by about 0.97 to keep 0.64 at layer II. That is below the stop-rule bound of 0.98, so the question passes to the image probe (protocol step 3). A lure at 0.97 is close to a repeat. In the vision code, unrelated drawings overlap by 0.373, so 0.97 sits 95% of the way from an unrelated drawing to an exact repeat; the Omniglot C1 lures sit 52% of the way.

**Limits.**
- The synthetic inputs are Gaussian latents cut at the top share. On the real vision code the map overstates layer II lure overlap a little (0.318 against the simulated 0.297 for C1 lures), so real inputs may need slightly more than 0.97.
- The need comes from E12's familiarity module with its shared depression in place. E12 found that depression shared by every drawing removes much of the lure signal; with picture-specific depression the layer II need falls to 0.35 (`results/e12_lure_overlap_solve.md`, section 5), which this file does not test.
