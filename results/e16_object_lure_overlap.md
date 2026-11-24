# Photographs of everyday objects give lure overlaps of 0.11 to 0.94 in an object network, short of the 0.97 the model would need

Built by `scripts/e16_object_lure_overlap.py` (`results/e16_object_lure_overlap.json`) on 60 web photographs listed with their URLs in `results/source_data/e16_image_urls.json` (`scripts/e16_image_search.py`, `scripts/e16_image_download.py`). The images are a private probe and are not in the repository.

**Pictures.** Thirty kinds of everyday object (coffee mug, alarm clock, sneaker, toaster and so on) each gave two photographs from one Google Images search for "<object> white background": two products of one kind, mostly isolated on white, which differ in colour, shape detail or orientation. Thirty other kinds gave one photograph each as foils. Each lure kind's first photograph was also paired with its own mirror image and with a copy whose hue is rotated 60 degrees. These edited pairs differ less than most lures in the mnemonic similarity task (MST), so they mark the end most favourable to photographs. The pairs were picked by search rank, not matched to the MST's lure bins.

**Code.** ResNet-50 with ImageNet weights (torchvision 0.29.0, torch 2.14.0) stands in for object-selective cortex. Three layers were read: layer3 (200,704 units, a 14 × 14 map), layer4 (100,352 units, a 7 × 7 map) and the pooled output (2,048 units). Each image's response was made binary by keeping its top 6.3% of units, the share of active units in the model's vision code. Overlap is the model's Arc score, the phi coefficient of two binary patterns (0 unrelated, 1 identical).

## Overlap by layer

Median (interquartile range; minimum to maximum). 30 pairs per lure row, 435 foil pairs.

| Pair | layer3 | layer4 | pooled |
|---|---|---|---|
| Foils (unrelated objects) | 0.23 (0.17 to 0.29; 0.12 to 0.48) | 0.29 (0.19 to 0.61; −0.01 to 0.91) | 0.10 (0.06 to 0.16; −0.02 to 0.43) |
| Web pairs (two products of one kind) | 0.33 (0.27 to 0.40; 0.17 to 0.55) | 0.73 (0.40 to 0.82; 0.11 to 0.94) | 0.39 (0.32 to 0.46; 0.18 to 0.62) |
| Mirror image | 0.49 (0.34 to 0.62; 0.25 to 0.86) | 0.82 (0.73 to 0.90; 0.38 to 0.97) | 0.78 (0.73 to 0.82; 0.58 to 0.90) |
| Hue rotated 60° | 0.84 (0.80 to 0.90; 0.72 to 0.98) | 0.89 (0.82 to 0.93; 0.52 to 1.00) | 0.69 (0.64 to 0.80; 0.53 to 0.99) |
| Pairs at or above 0.971, web / mirror / hue | 0 / 0 / 2 | 0 / 0 / 3 | 0 / 0 / 2 |

The layer4 map is spatial, and on white backgrounds an object's outline and position drive much of its pattern. That is why its foils spread so widely (up to 0.91) and its web pairs sit highest.

## Through the relay stages

Each layer's median overlaps, pushed through E12's threshold map at the picture_lo shares (perirhinal 0.417, layer II 0.356). Position is (lure − unrelated) / (1 − unrelated) at layer II: 0 for an unrelated picture, 1 for a repeat. E12's familiarity module needs a C1 lure at 0.636 with unrelated pictures at 0.155, which is position 0.57.

| Layer | Layer II unrelated | Web pair: layer II lure, position | Mirror: position | Hue: position |
|---|---|---|---|---|
| layer3 | 0.091 | 0.131, 0.04 | 0.12 | 0.37 |
| layer4 | 0.113 | 0.340, 0.26 | 0.34 | 0.42 |
| pooled | 0.038 | 0.158, 0.13 | 0.36 | 0.29 |

## Verdict

| | Value |
|---|---|
| Input lure overlap needed (`results/e16_needed_input_overlap.md`) | 0.967 to 0.971 (band for need ± sd: 0.961 to 0.976) |
| Web pairs, most favourable layer (layer4) | median 0.73, range 0.11 to 0.94; none of 30 reach the need |
| Edited pairs, most favourable layer (layer4, hue) | median 0.89, range 0.52 to 1.00; 3 of 30 reach the need |
| Layer II position needed / best web median | 0.57 / 0.26 |
| Need inside the measured web range? | **outside**: above the maximum, and 0.24 above the most favourable median |

Stop rule 2 is met: the most favourable layer's median sits more than 0.1 below the need, so photographs do not close the gap through lure overlap.

## Predictions beside outcomes (`docs/e16_protocol.md`)

| Prediction | Outcome |
|---|---|
| 2. Web-pair median between 0.4 and 0.8 in every layer | partly falsified: layer4 0.73 inside; layer3 0.33 and pooled 0.39 below |
| 2. Fewer than one web pair in ten reaches the need | supported: none in any layer |
| 2. Foil median between 0.05 and 0.4 | supported: 0.23, 0.29, 0.10 |
| 3. Mirror and hue pairs overlap more than web pairs, and their medians stay below the need | supported in every layer (highest median 0.89) |

## Limits

- Pairs come from search rank, so some differ more than an MST lure (a white pillar candle against a candle on a table) and a few less. The edited pairs bound the close end.
- ResNet-50 is a stand-in. A different network or layer would give other numbers; the three layers here span 0.33 to 0.73 for the same web pairs.
- The need assumes E12's familiarity module with its depression shared by every picture. With picture-specific depression at δ 0.44, the layer II need falls to 0.352, which by the same map is an input overlap of 0.748 (`scripts/e16_alt_need.py`). The layer4 web median, 0.73, would then sit near the need (layer II position 0.26 against 0.23 needed). No measured synaptic rule gives picture-specific depression yet (`results/e12_lure_overlap_solve.md`, section 5).
