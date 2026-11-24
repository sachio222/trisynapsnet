# Familiarity needs similar drawings to stay similar, and the measured layer II keeps too little of it

Built by `scripts/e12_lure_overlap_solve.py` on files already written; no model run. Written on 2026-11-24, after the picture_lo scored run and before any event_lo or event_hi score was read.

At picture_lo the module called 0.4% to 2.3% of closer lures old in every foil-anchored cell (people 40.3%). Layer II lowered the overlap between unrelated drawings from the vision code's 0.373 to 0.155, but it also lowered a C1 lure's overlap with its studied drawing from 0.698 to 0.297. This file works out how much lure overlap the module would need, what the per-cycle code will give, and which part of the chain removes it.

## 1. The lure overlap the module needs

For each evaluation seed, the familiarity signal of each closer-lure level is expressed as a shift from the foils' mean in foil standard deviations. A line is fitted through foils (at the unrelated overlap, shift 0), the five lure levels (at their layer II overlaps from the two-stage solve) and repeats (overlap 1). The needed shift is the one at which 40% of a lure distribution shaped like the foils passes the foil-anchored criterion (2.6% of foils old).

| Readout | Needed shift (foil sd) | C1 shift now | Repeat shift | Needed layer II lure overlap, mean ± sd over seeds |
|---|---|---|---|---|
| P1 | 2.10 | -0.10 | 0.27 | 5.309 ± 0.828 |
| P2 | 1.43 | -0.44 | 2.80 | 0.691 ± 0.024 |
| P3 | 1.34 | -0.47 | 3.11 | 0.636 ± 0.018 |

| Familiarity cells' mean rate | repeat | foil | C1 lure | C5 lure |
|---|---|---|---|---|
| initial weights | 1.469 | 1.466 | 1.471 | 1.471 |
| after the list | 0.075 | 0.154 | 0.167 | 0.173 |

After one list, a never-seen foil keeps only 11% of its initial response. Repeats keep 5%. Closer lures keep slightly more than foils, so the module rates them less familiar than drawings never seen (C1 shift −0.47 foil sd in P3). Most of the depression is shared by every drawing, as E11b found with the vision code, and it is larger here. An item's loss then tracks how much it overlaps the whole studied list more than how much it overlaps its own source. The distorted lures share less of that common part. The line in the table above takes the lure levels at face value, so its needed overlap mixes the two effects: overlap with the source and overlap with the whole list.

C1 lures now overlap their studied drawing by 0.297 in layer II. With the unrelated overlap held at 0.155, the module would need about 0.64 (P3). That is about two thirds of the way from unrelated drawings to an exact repeat, against the vision code's 0.70 at a 0.37 unrelated overlap.

## 2. Prediction for event_lo and event_hi, before their scores

| Condition | Per-event unrelated overlap | Per-event lure overlap C1 / C5 | Union unrelated overlap (K1) |
|---|---|---|---|
| event_lo | 0.027 | 0.082 / 0.045 | 0.155 |
| event_hi | 0.047 | 0.126 / 0.075 | 0.148 |

The per-cycle code decorrelates lures as much as the picture code does, and more. Its C1 lure overlap, 0.08 to 0.13, is about three times its unrelated overlap but far below the needed value. Prediction, written before the event scores: in the foil-anchored cells p(old | lure) stays below 0.10 at both event conditions, and H1 is falsified there.

## 3. The threshold map against the simulated stages

| Case | Input overlap | Shares | Arithmetic | Simulated |
|---|---|---|---|---|
| single stage, 7.5%, k 400 | 0.373 | 0.075 | 0.153 | 0.165 |
| single stage, 7.5%, k 400, C1 lure | 0.698 | 0.075 | 0.387 | 0.358 |
| two stages, picture_lo | 0.373 | 0.417, 0.356 | 0.150 | 0.155 |
| two stages, picture_lo, C1 lure | 0.698 | 0.417, 0.356 | 0.318 | 0.297 |
| two stages, cycle_lo | 0.373 | 0.034, 0.028 | 0.021 | 0.027 |
| two stages, cycle_lo, C1 lure | 0.698 | 0.034, 0.028 | 0.087 | 0.082 |

The map uses only the pair overlap and the share. It tracks the simulations closely enough to rank the causes below.

## 4. One row per candidate cause

| Candidate | What it would need | Value in the model | Recorded range |
|---|---|---|---|
| The vision code's own lure overlap (both stages kept) | C1 lure overlap 0.971 in the vision code | 0.698 | see `e12_sources.json` addendum (similarity preservation) |
| No perirhinal stage (one stage from the vision code) | lure overlap 0.64 | one stage at share 0.075 gives unrelated 0.155 and C1 lure 0.387 (arithmetic) | TE projects to entorhinal cortex mainly through perirhinal cortex (Suzuki and Amaral 1994b) |
| In-degree of a random stage | lure overlap 0.64 at unrelated 0.155 | C1 lure 0.32 (k 10), 0.34 (k 25), 0.33 (k 50), 0.34 (k 100), 0.35 (k 200), 0.36 (k 400), 0.35 (k 800), 0.35 (k 1600) across 10 to 1,600 inputs (one stage, simulated) | no recorded in-degree (`e12_sources.json`, not found) |
| Random wiring itself: a stage that keeps more of a pair's drive correlation | drive correlation 0.846 between a lure and its source entering layer II | the perirhinal stage passes on 0.490 (arithmetic) | see addendum |

Reading the rows: in-degree barely moves the lure overlap, and dropping the perirhinal stage, which anatomy does not allow, would not reach the need either. What would reach it is a vision code whose lures overlap their sources far more than 0.70, or relay stages whose wiring keeps similar inputs on the same cells instead of drawing inputs at random. The next step is the recorded similarity preservation in perirhinal cortex, TE and LEC (source search running), not a run.
