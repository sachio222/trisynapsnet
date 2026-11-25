# No decision rule over the model's hippocampal signal and measured familiarity gives young adults' lure answers; the binding constraint is that people almost never call a lure "new"

Arithmetic only (`scripts/e36_solve.py`, `results/e36_solve.json`), on E34's logged hippocampal signal R1 (80 evaluation lists per condition) with a familiarity value per item drawn at each strength a source gives: recorded-IT module with trial noise (repeats 0.67 foil sd), without it (1.50), and hippocampal patients' own (repeats 1.42, lures 0.68; Kirwan and colleagues 2012). Three rules were solved for their one unmeasured value so that lures are called "old" 40.3% of the time, as young adults do (Stark and colleagues 2013):

- **Weighted sum** (weight w): reaches 0.403 in 4 of 12 cases, only at w 13 to 40, where LDI falls to 0 to 0.006 and REC to 0.51 to 0.68.
- **Either route calls old** (familiarity criterion c): always reaches 0.403, but 16% to 33% of foils are then called old (people 2.6%), and LDI falls to 0.03 to 0.19.
- **Hippocampal veto** (familiarity counts only where the hippocampus does not reject; criterion and veto with foils held at 2.6% old): reaches at most 0.20 to 0.46 lure "old", and there LDI is about 0.

People's three lure answers set the need on any single decision axis: lures must sit about 1.8 foil sd above foils with a spread about 0.6 of the foils' (from p(old | foil) 0.026, p(new | foil) 0.820, p(old | lure) 0.403, p(new | lure) 0.083). Measured familiarity separates lures from foils by 0.27 to 0.68 foil sd. The model's hippocampus calls 41% to 62% of lures "new" against people's 8.3%, and familiarity at measured strength cannot lift those lures without lifting foils with them.

## Step 2: how much less must the hippocampus separate lures (`scripts/e36_keep_need.py`, `scripts/e36_spread.py`, `scripts/e36_combined.py`)

- R1 follows each item's CA3 overlap with its source almost exactly (line fit r 0.97 to 0.98).
- **The input made a quarter of lures unrelated.** E34 gave each lure the keep of one MST pair in ResNet-50 layer4, floored at 0: 27% to 30% of lures arrive with keep below 0.10, and 84% of those are called "new". Recorded IT lures keep 0.24 to 0.27 even in the least similar third (sd across pairs 0.16 to 0.20 of the mean, a lower bound).
- **Recorded spread alone is not enough.** Lures with keep 0.3 to 0.4 are still called "new" 45% to 70% of the time; with the recorded spread, p(new | lure) is 0.35 to 0.73.
- **Recorded spread and a CA3 that separates less.** With CA3 read at a looser share (one-threshold approximation), p(new | lure) reaches people's 0.083 only at u 0.07, T 0.41, from a 25% share, where CA3 keeps 0.42 to 0.46 of the input's lure keep; elsewhere it levels off at 0.11 to 0.27. The CA3 keep needed there lies below the recorded hippocampal 0.72 to 1.23, so recorded-level CA3 would be enough in that condition.
- **The hippocampus still never says "old" to a lure** (p(old | lure) 0 to 0.05 in every case), and the lures it no longer calls "new" become "similar": LDI rises to 0.56 to 0.74, above people's 0.36.
- **Implied decision rule (hand arithmetic, to be solved).** If about 92% of lures pass the hippocampal "new" threshold and 18% of foils do, a familiarity route that counts only for items the hippocampus does not reject needs a criterion passed by 14% of foils to keep foils at 2.6% "old" (c = 1.06 foil sd). Patients' lure familiarity (0.68 foil sd) passes it for 35% of lures, giving about 0.32 lures "old" against people's 0.403, and about 0.60 "similar".
