# E54 protocol: half the dentate gyrus removed, set beside the DG patient

Written 2026-11-27, before the run. Method: backward chain (`find-the-wrong-part-via-backward-chain`).

## Held

E47's model and the two-question rule of E52, unchanged. The patient (Baker and colleagues 2016, `docs/sources/dg_loss_ca3.md`): dentate gyrus (DG) and CA3 measured together nearly 50% smaller, about 30 years after injury; lures old about 0.75, similar about 0.15, new about 0.10 (read by eye from their Figure 1); repeats and foils not different from controls.

## Wrong outcome

With the whole DG removed the model calls lures similar 0.00 to 0.01; the patient says about 0.15, and he kept about half his DG.

## Chain, arithmetic on saved lists (`scripts/e54_chain.py`, `results/e54_chain.json`)

1. **Last stage.** "Similar" needs a recalled item whose support signal is below the criterion. With the DG the signal is low for 98% of lures; without it, for about 10%.
2. **One stage back.** The signal is read among the 68 CA3 cells a test item selects. If the DG chooses a share m of them and perforant input the rest, support is m² s_i + (1 − m)² s_n + 2m(1 − m) s_x (s_i, s_n: the item's saved support with and without the DG; s_x: cross pairs, bounded by the intact foil mean and by the geometric mean of s_i and s_n).
3. **Needed m.** Lures reach 0.15 similar at m = 0.15 to 0.20 at overlap 0.07 (lures then 0.78 / 0.16 / 0.06) and at m = 0.40 to 0.55 at overlap 0.19. Above m of about 0.3 (overlap 0.07) or 0.6 (overlap 0.19) lures answer as with the whole DG. The change is steep.
4. **What the model's wiring supplies.** Each CA3 cell samples 280 of 30,000 granule cells (ledger 4.1, a scaling choice: about 500 times the human connection probability) and each active input gives 9.6 mV (ledger 4.3, a slice value). With up to 4% of granule cells active a CA3 cell has several active mossy inputs, and still several with half the granule cells gone. Perforant input differs between cells by a few mV. So with half the DG removed at random, the model's DG should still choose nearly every selected cell: m near 1.
5. **First link that fails.** The patient needs m of 0.15 to 0.55; the model as built gives m near 1 at half loss. The link rests on ledger 4.1 and 4.3, both already marked as mismatches.

## The run and what it checks

Link 4 is not in any saved file. One run checks it: a random half of the granule cells is silenced at study and at test (same cells), inhibition gains unchanged (interneurons taken as spared: assumed). Conditions u0.07_T0.68 and u0.19_T0.68; 8 background lists (seed 0) and 8 evaluation lists (seed 400) each; about 13 minutes on one process. One list first. Scored twice: with the intact model's criteria (`results/e52_scores.json`) and with criteria from the lesioned model's own background lists.

## Predictions

1. The share f of a lure's selected cells that lie in its source's stored pattern stays at most 0.30 on average (intact 0.17 to 0.19; no-DG selection would give 0.34 to 0.36).
2. With either set of criteria, lures are called similar at least 0.40 and old at most 0.55 at both overlaps: the half lesion as built does not give the patient's 0.15 similar.
3. Repeats old at least 0.70; foils new at least 0.75.

If 1 and 2 hold, the model's mossy pathway is too strong and too dense for partial DG loss to matter, and ledger 4.1 and 4.3 are the parts to change. If 2 fails (lures move to old), half loss already matches the patient in direction and the size is compared directly.

Not predicted: how many surviving granule cells fire (weaker pooled inhibition should raise their active share), and whether repeats keep their support.
