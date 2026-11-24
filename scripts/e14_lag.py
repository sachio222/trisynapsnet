"""E14 repeat spread and study-test lag (protocol addition 2), arithmetic on
E10's scored evaluation file (cand_p0.30, seeds 300 to 309), no model run.

E10 stores a list's 128 drawings in order, 2.5 s apart (DRAWING_SPACING_S),
then answers every test item from the state left at the end of the list:
the test is one block with no time and no learning between items, so an
item's lag is set by its study position alone, (128 - position) x 2.5 s,
2.5 s to 320 s. CA3's potentiation never decays or reverses
(potentiated_set: a synapse once switched stays switched); CA1's rule
(Wu and Maass's Eq. 1) flips an eligible synapse, so a later plateau at a
synapse an earlier drawing potentiated depresses it. This file measures,
over repeats, how CA3 completion and R1 depend on study position: means by
position quarter, the correlation, and the share of repeat variance that
position explains. Writes results/e14_lag.json.
"""
import json
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[1]
RES = REPO / "results"
N_STUDY, SPACING_S = 128, 2.5


def main():
    rec = json.loads((RES / "e10_evaluation_n128_d1_cand_p0.30.json").read_text())
    pos, comp, r1, r1_no_ca3 = [], [], [], []
    for seed, it in sorted(rec["per_seed"].items()):
        t = torch.tensor(it["types"])
        rep = t == 0
        pos.append(torch.tensor(it["paired"], dtype=torch.float64)[rep])
        comp.append(torch.tensor(it["ca3"]["intact"]["paired_overlap"], dtype=torch.float64)[rep])
        r1.append(torch.tensor(it["signal"]["r1"]["intact"], dtype=torch.float64)[rep])
        r1_no_ca3.append(torch.tensor(it["signal"]["r1"]["no_ca3"], dtype=torch.float64)[rep])
    pos, comp, r1, r1n = (torch.cat(x) for x in (pos, comp, r1, r1_no_ca3))
    lag = (N_STUDY - pos) * SPACING_S
    out = {"lag_s_range": [lag.min().item(), lag.max().item()], "n_repeats": len(pos),
           "by_quarter": []}
    for q in range(4):
        sel = (pos >= 32 * q) & (pos < 32 * (q + 1))
        out["by_quarter"].append({"positions": [32 * q, 32 * q + 31],
                                  "lag_s": [(N_STUDY - 32 * q - 31) * SPACING_S,
                                            (N_STUDY - 32 * q) * SPACING_S],
                                  "completion": comp[sel].mean().item(),
                                  "r1": r1[sel].mean().item(), "r1_no_ca3": r1n[sel].mean().item()})
    for name, v in (("completion", comp), ("r1", r1), ("r1_no_ca3", r1n)):
        c = torch.corrcoef(torch.stack([lag, v]))[0, 1].item()
        out["corr_with_lag_" + name] = c
        out["variance_share_from_lag_" + name] = c * c
    (RES / "e14_lag.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
