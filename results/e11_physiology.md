# E11 physiology checks: the perirhinal module against recorded repetition suppression

Built by `scripts/make_e11_table.py --physiology` from `results/e11_physiology.json`. Background lists of seeds 400 to 409 (8 per seed, 80 lists), no hippocampus; η set on the study drawings of list 0 of each seed. C1: share of cells that respond to at least one studied drawing whose rate at test falls below their rate at study over the list's repeats (one-sided sign test, p < 0.05); pass 9.7% to 25%. C2: grand mean drop of the repeats' rates from study to test; pass if positive in every seed and no larger than the immediate-repeat grand mean drop.

| Setting | cells | familiarity share | δ_cell | grand mean drop at an immediate repeat | C1 suppressed | C1 | C2 drop at test (seeds > 0) | C2 |
|---|---|---|---|---|---|---|---|---|
| anchor | 33,945 | 25.0% | 44% | 10.98% | 23.7% | pass | 6.31% (10/10) | pass |
| rat | 9,611 | 25.0% | 44% | 10.98% | 23.7% | pass | 6.30% (10/10) | pass |
| f9.7 | 33,945 | 9.7% | 44% | 4.25% | 9.2% | fail | 2.14% (10/10) | pass |
| d22 | 33,945 | 25.0% | 22% | 5.49% | 24.4% | pass | 7.70% (10/10) | fail |

Reported without a pass rule:

| Setting | η | responsive cells | active per drawing | increases | pairwise correlation (sd) | largest one-viewing synaptic depression | mean plastic weight after study | drop at test by study quartile (first to last) |
|---|---|---|---|---|---|---|---|---|
| anchor | 2.329 | 100.0% | 39.9% | 0.00% | 0.035 (0.132) | 54.0% | 0.9798 | 13.81%, 5.45%, 3.00%, 1.66% |
| rat | 2.328 | 100.0% | 40.0% | 0.00% | 0.035 (0.132) | 54.0% | 0.9798 | 13.78%, 5.45%, 3.00%, 1.66% |
| f9.7 | 2.33 | 100.0% | 44.4% | 0.00% | 0.033 (0.134) | 54.0% | 0.9798 | 4.94%, 1.84%, 0.99%, 0.55% |
| d22 | 0.9987 | 100.0% | 42.1% | 0.00% | 0.035 (0.132) | 54.0% | 0.9855 | 15.51%, 7.67%, 4.17%, 2.00% |

Recorded values for comparison: changing cells after one viewing 9.7% (Fahy, Riches and Brown 1993, of responsive cells) to 25% (Bogacz and Brown 2003); increases under 1% (Xiang and Brown 1998); pairwise correlation between distant perirhinal cells 0.05, sd 0.313 (Erickson and colleagues 2000, as Bogacz and Brown 2003 report it); grand mean drop in TE at an immediate repeat 11% (Meyer and Rust 2018).
