# E38 arithmetic: what repeats and lure bins would have to be for people's answers, set beside recordings

No model was run. `scripts/e38_solve.py` works on E37's saved lists (`results/e38_solve.json`). Terms: a lure's keep is the share of its source's entorhinal code it keeps beyond an unrelated picture; the hippocampal signal is the cosine of the entorhinal code with the code CA1 returns.

## 1. Repeats: the criterion was set in the wrong place, and repeat noise is not needed

E37 set the "old" threshold so that the hippocampus alone calls 0.812 of repeats old, and then let familiarity add more old answers, which gave REC 0.905. Setting the threshold so that the whole rule calls 0.812 of background repeats old gives, on the evaluation lists:

| Condition | REC | LDI | Lures old / similar / new | Foils old |
|---|---|---|---|---|
| People | 0.786 | 0.360 | 0.40 / 0.48 / 0.08 | 0.026 |
| overlap 0.07, keep 0.41 | 0.793 | 0.427 | 0.32 / 0.58 / 0.10 | 0.026 |
| overlap 0.07, keep 0.29 | 0.793 | 0.269 | 0.24 / 0.42 / 0.34 | 0.026 |
| overlap 0.19, keep 0.41 | 0.789 | 0.167 | 0.19 / 0.31 / 0.50 | 0.025 |
| overlap 0.19, keep 0.29 | 0.789 | 0.040 | 0.11 / 0.19 / 0.71 | 0.025 |

The hippocampus alone then calls 0.48 of repeats old and familiarity supplies the rest. Lure answers do not change, because no lure's signal comes near the threshold (highest lure signal 0.82, threshold 0.98). This is a scoring choice set by repeats and foils only; it is a change from E37's protocol and belongs to a new one.

## 2. The signal follows a lure's keep

At overlap 0.07, pooled over both keep conditions:

| Keep | Passes the "new" threshold | Signal, median |
|---|---|---|
| 0.15 to 0.20 | 0.35 | 0.19 |
| 0.25 to 0.30 | 0.63 | 0.21 |
| 0.35 to 0.40 | 0.89 | 0.27 |
| 0.45 to 0.50 | 0.99 | 0.40 |
| 0.55 to 0.60 | 0.99 | 0.55 |
| 0.60 to 0.70 | 1.00 | 0.66 |

So the model would grade lures if the bins differed in keep.

## 3. Needed keep by bin (solved from people's answers; not a test)

With familiarity as in E37 (mean 1.65 × keep, criterion 1.08) and no hippocampal "old" to lures, people's p(old) in each bin fixes the bin's keep:

| Bin | People old | Needed keep | Called new at that keep |
|---|---|---|---|
| 1 (most similar) | 0.66 | 0.90 | 0.00 |
| 2 | 0.52 | 0.68 | 0.00 |
| 3 | 0.38 | 0.47 | 0.01 |
| 4 | 0.30 | 0.39 | 0.09 |
| 5 | 0.18 | 0.29 | 0.34 |

Mean needed keep 0.55; bin 1 over bin 5, × 3.1. One number is left free by this solve and comes out right: lures called new, 0.09 against people's 0.083.

## 4. Beside the recordings

| Quantity | Needed | Recorded | Verdict |
|---|---|---|---|
| Mean lure keep | 0.55 | IT units, binary measure over a Poisson repeat: 0.29 to 0.32 all pairs, 0.34 to 0.41 most similar third. Same units, graded measure: 0.59 to 0.68 all pairs, 0.77 to 1.00 most similar third (Jannuzi and colleagues 2026, `results/e25.md`). The binary values are underestimates if counts are noisier than Poisson | Above the binary ends E34 to E37 ran (0.29, 0.41), below the graded end. Inside the range the two measures span |
| Spread across bins | × 3.1 from bin 5 to bin 1 | IT thirds sorted by a network's similarity: × 1.3 to × 1.6. ResNet-50 on the MST's own pairs by MST bin: × 1.26 (layer4 0.61 to 0.48; correlation with bin −0.20 to −0.34) | Outside. But MST bins are sorted by people's false "old" answers, and no recording gives neural similarity by MST bin, so the sortings are not the same |
| Repeat keep below 1 | not needed | CA3 0.81, CA1 0.76 for the same box twice (Vazdarjanova and Guzowski 2004); none for entorhinal cells | Not a fix for REC. Still unmodelled |

## What follows

- The criterion change in section 1 removes the REC misfit with nothing fitted.
- The declared range for mean keep was too narrow: the graded IT measure (0.59 to 0.68) is a recorded end that was never run. By the table in section 2, lures at keep 0.6 nearly all pass the "new" threshold, so lures called new would fall to about 0.01 and lures old rise to about 0.48: a miss on the other side of people's 0.40 and 0.08. People's rates lie between the two recorded ends.
- The bin curve cannot be tested from vision alone: a vision network orders the MST bins only weakly. What sorts the bins in people, beyond visual similarity, has no recording in hand.
- All of this is at overlap 0.07. At 0.19 half of lures are still called new.
