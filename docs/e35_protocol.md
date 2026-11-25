# E35 protocol: which measured part, at its recorded ends, lets the model's DG and CA3 keep as much of a lure's similarity as recorded hippocampal neurons

Written 2026-11-25, after the arithmetic in `scripts/e35_arithmetic.py` (`results/e35_arithmetic.json`) and before any model run.

## Question

E34 fed E10's hippocampus (`cand_p0.30`) synthetic entorhinal codes with recorded statistics. Its dentate gyrus (DG) kept 0.39 to 0.66 of the input's lure keep fraction and its CA3 0.21 to 0.48. In Jannuzi and colleagues' 2026 monkeys, on one measure (binary transfer over a Poisson repeat, 150 to 500 ms), hippocampal units (CA3 and DG together) keep 0.72 to 1.23 of what IT units keep on the same images: monkey 1 0.85 (all pairs) and 0.72 (most similar third), monkey 2 1.23 and 0.95. Which measured part, set at the ends a source gives, brings the model's ratio into 0.72 to 1.23?

## Target and its measure

- Target: stage keep / input keep between 0.72 and 1.23, for DG and for CA3, where keep is E34's (lure phi − unrelated phi) / (repeat phi − unrelated phi).
- Not independent of E34's input: the input keep ends 0.29 and 0.41 were taken from the same IT recordings, so the ratio is the comparison, not the absolute keep.
- Measure difference, declared now: recorded units are called active above half their peak count, so 14% (monkey 1) to 19% (monkey 2) of hippocampal units are active on an image (a_u in E25); the model's DG and CA3 are read at their firing share, 2%. A threshold stage read at a sparser share keeps less similarity, so part of the gap may be the reading, not a part.

## Arithmetic (done)

Each stage was treated as one threshold on a Gaussian drive. The correlation between lure and source drives, and between unrelated drives, was solved from the model's own phi at its own share, then held while the share changed. At the model's share this reproduces E34's ratios exactly (by construction).

| Stage, needed share for ratio 0.72 | u 0.07, T 0.29 | u 0.07, T 0.41 | u 0.19, T 0.29 | u 0.19, T 0.41 | Recorded range |
|---|---|---|---|---|---|
| DG | 13.4% | 4.6% | 9.5% | 3.3% | 2% to 4% |
| CA3 | not reached below 49% | 18.9% | not reached | 14.0% | 2% per event; 14% to 18% over minutes, an upper bound |

Ratio at the recorded upper end of activity: DG at 4% 0.50, 0.70, 0.58, 0.75; CA3 at 14% 0.41, 0.69, 0.48, 0.72. Ratio at the recordings' own read share (14%): DG 0.73, 0.90, 0.79, 0.92; CA3 0.41, 0.69, 0.48, 0.72.

Verdicts by step 5 of the method:

- **DG activity**: the need lies inside 2% to 4% only at T 0.41 with u 0.19, at the edge at T 0.41 with u 0.07, and outside at T 0.29. Run at its upper end.
- **CA3 activity**: the need lies at or above the 14% to 18% bound, which counts cells over minutes and so bounds one event from above. Ruled out as the fix; not run.
- **Reading**: read at the recordings' share, the model's DG would sit inside the recorded ratio in every condition, and CA3 in the T 0.41 conditions. This is checked on the probe by reading DG's drive at 14% and 19%.

## Parts probed, each at the ends a source gives

1. **DG activity 4%** (`dg4`). Basis: Braganza and colleagues 2020, Results: feedback inhibition in DG "saturating when approximately 4% of GC are active", the share above which inhibition holds activity no further; E10's 2% is the Arc share after exploring (Ramirez-Amaya and colleagues 2013, abstract). The DG gain is set again to 4% of granule cells on background lists as E34's gains command does, and CA3 study and recall gains are set again to 68 cells.
2. **Dentate drive at recall cut to 40% and 20%** (`mr0.4`, `mr0.2`). Basis: Madroñal and colleagues 2016, as E13 used it (E13 protocol item 23): silencing granule cells cut the mossy-relayed CA3 field potential by about 80% or 60% with the direct entorhinal component unchanged, and trace fear recall stayed intact. Mossy excitation and its feedforward inhibition at recall are multiplied by the factor, and the recall gain is set again with that drive, as E13's probe does. Expected effect: CA3 follows its perforant input more, so its ratio rises toward or above DG's; DG itself does not change.
3. **Baseline** (`base`): E34's gains, for comparison on the same list.

No combinations, no interior values.

## Probe

One probe list per condition (split `probe`, seed 0, list 0; never used by any gain or score), intact arm only, for each of the four conditions (u 0.07 and 0.19, T 0.29 and 0.41). Logged: DG and CA3 keep as in E34; DG's drive read at the top 14% and 19% of granule cells by drive, phi against the source's top share by drive (the reading check, labelled a proxy for spike counts above half peak); REC and LDI with thresholds from that variant's own background list 0 (labelled one-list values).

## Predictions

1. `base` reproduces E34's DG and CA3 keep within 0.05 on the probe list.
2. `dg4`: DG ratio between 0.45 and 0.80 (arithmetic 0.50 to 0.75), inside 0.72 to 1.23 in at most the two T 0.41 conditions. CA3 ratio rises but stays below DG's.
3. `mr0.4` and `mr0.2`: DG unchanged; CA3 ratio rises with the cut, more at 0.2; CA3 stays below 0.72 at T 0.29.
4. Reading check: DG drive read at 14% gives a ratio within 0.10 of the arithmetic (0.73 to 0.92).

## Stop rules

- S1: if `base` misses prediction 1, stop and find why before any other variant is read.
- S2: if no variant brings both DG and CA3 ratios to 0.72 or more in at least one condition, no evaluation lists are run. The result is then that no measured DG or CA3 part at its recorded ends closes the gap, and the gap is reported against the reading check.
- S3: a variant that brings both into range in some condition is run on evaluation seeds 300 to 309 (80 lists per condition), with all E34 arms and scores, only after a dated addition naming it.
- S4: a variant that drops REC or LDI by more than 0.15 against `base` on the probe list is reported and not carried forward, even if its ratio is in range.

## Limits declared now

- The arithmetic is a one-threshold Gaussian approximation; the probe checks it.
- 4% is the share at which recorded feedback inhibition saturates, not a recorded activity; it is the upper end because no recording read here reports more granule cells active per event.
- Recorded hippocampal units pool CA3 and DG and cannot be told apart; the target applies to each stage alone.
- One probe list per condition.
