"""E18 step 1: arithmetic on synthetic layer II codes (docs/e18_protocol.md).

No model run. Synthetic binary codes with E12's picture_lo layer II share
a = 1 - exp(-0.44), unrelated overlap score u and closer-lure overlap scores
C1 to C5 (results/e12_two_stage_solve.json). A picture copies a shared
template unit with probability sqrt(u) and otherwise draws its own, so any
two pictures overlap by score u. A lure copies its source's unit with
probability (o - u) / (1 - u) and otherwise draws as a new picture, so it
overlaps its source by o.

The module is E12's s20 module (trisynapsnet.model.perirhinal.FixedLTD) with
6,000 cells instead of 33,945 (cells are independent given the input),
K = 710, 25% plastic. For d = 0.13 and 0.21 (Massey and colleagues 2008,
17 +- 4%) it reports delta_cell, single-adapter T for C1 to C5 and foils,
the share of response kept after a 128-drawing list, and the lure excess
over foils at the foil anchor (2.6% of 512 separate foils) for P2 and P3.
It also solves for the d that gives delta_cell 0.44 (reported, not run).

Writes results/e18_arithmetic.json.
"""

import json
import math
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.model import perirhinal as pr  # noqa: E402

RESULTS = REPO / "results"
N, K, CELLS, SHARE, RESP = 20449, 710, 6000, 0.25, 0.20
A = 1 - math.exp(-0.22 * 2)
ENDS = (0.13, 0.21)
P_FOIL = 0.026
STUDY, HALF, CRIT_FOILS = 128, 64, 512


def overlaps():
    ts = json.loads((RESULTS / "e12_two_stage_solve.json").read_text())
    r = ts["lec"]["picture|710|0.3559635789168586"]
    return r["score"], [r["lure"][str(j)] for j in range(1, 6)]


class Codes():
    def __init__(self, u, g):
        self.c, self.g = math.sqrt(u), g
        self.template = torch.rand(N, generator=g) < A

    def picture(self):
        own = torch.rand(N, generator=self.g) < A
        keep = torch.rand(N, generator=self.g) < self.c
        return torch.where(keep, self.template, own).float()

    def lure(self, src, o, u):
        lam = (o - u) / (1 - u)
        new = self.picture()
        keep = torch.rand(N, generator=self.g) < lam
        return torch.where(keep, src, new)


def score(X):
    P = (X > 0).float()
    k = P.sum(1)
    S = P @ P.T
    up = torch.triu(torch.ones(len(P), len(P), dtype=torch.bool), 1)
    exp = (k[:, None] * k[None, :])[up].double().mean().item() / N
    p = k.double().mean().item() / N
    return (S[up].double().mean().item() / exp - 1) / (1 / p - 1)


def threshold_for(foils, p):
    """theta so that a share p of foil signals lies above it (ties ignored)."""
    s = torch.sort(foils, descending=True).values
    k = max(1, int(round(p * len(s))))
    return s[k - 1].item()


def run_end(d, u, los, seed):
    g = torch.Generator().manual_seed(seed)
    codes = Codes(u, g)
    m = pr.FixedLTD(N, CELLS, SHARE, K, seed=seed + 1, response_share=RESP)
    study = torch.stack([codes.picture() for _ in range(STUDY)])
    lures = [[codes.lure(study[HALF + i], o, u) for o in los] for i in range(HALF)]
    foils = torch.stack([codes.picture() for _ in range(HALF)])
    crit = torch.stack([codes.picture() for _ in range(CRIT_FOILS)])
    out = {"d": d, "check_unrelated_score": score(study[:32]),
           "check_C1_score_pairs": None}
    # delta_cell, T on initial weights
    out["delta_cell"] = pr.fixed_drop(m, list(study[:32]), d)
    pairs = [(study[HALF + i], lures[i] + [foils[i]]) for i in range(32)]
    same, cross = pr.fixed_transfer(m, pairs, d)
    out["T"] = {"C{}".format(j + 1): cross[j] / same for j in range(5)}
    out["T"]["foil"] = cross[5] / same
    naive = {"repeat": [m.respond(x, naive=True)[m.plastic].sum().item() for x in study[:HALF]],
             "C1": [m.respond(l[0], naive=True)[m.plastic].sum().item() for l in lures],
             "foil": [m.respond(x, naive=True)[m.plastic].sum().item() for x in foils]}
    for x in study:
        m.view(x, d)
    sig = {}
    for name, xs in (("repeat", list(study[:HALF])), ("foil", list(foils)), ("crit", list(crit))):
        sig[name] = [pr.readouts(m.respond(x), m.plastic) for x in xs]
    for j in range(5):
        sig["C{}".format(j + 1)] = [pr.readouts(m.respond(l[j]), m.plastic) for l in lures]
    after = {"repeat": [m.respond(x)[m.plastic].sum().item() for x in study[:HALF]],
             "C1": [m.respond(l[0])[m.plastic].sum().item() for l in lures],
             "foil": [m.respond(x)[m.plastic].sum().item() for x in foils]}
    out["kept_after_list"] = {k: sum(after[k]) / sum(naive[k]) for k in after}
    out["silent_familiarity_cells_for_foils"] = sum(
        (m.respond(x)[m.plastic] == 0).float().mean().item() for x in foils) / HALF
    out["mean_plastic_weight"] = m.w[m.plastic].mean().item()
    out["excess"] = {}
    for k in ("p2", "p3"):
        f = lambda name: torch.tensor([s[k] for s in sig[name]])  # noqa: E731
        th = threshold_for(f("crit"), P_FOIL)
        po = {name: (f(name) > th).double().mean().item() for name in ("repeat", "foil", "C1", "C2", "C3", "C4", "C5")}
        lure = sum(po["C{}".format(j)] for j in range(1, 6)) / 5
        out["excess"][k] = {"p_old": po, "p_old_lure": lure, "lure_minus_foil": lure - po["foil"],
                            "ties_at_theta": int((f("crit") == th).sum())}
    return out


def solve_d(u, seed):
    g = torch.Generator().manual_seed(seed)
    codes = Codes(u, g)
    m = pr.FixedLTD(N, CELLS, SHARE, K, seed=seed + 1, response_share=RESP)
    xs = [codes.picture() for _ in range(32)]
    lo, hi = 0.0, 0.13
    for _ in range(30):
        mid = 0.5 * (lo + hi)
        if pr.fixed_drop(m, xs, mid) < 0.44:
            lo = mid
        else:
            hi = mid
    return {"d_for_delta_cell_0.44": 0.5 * (lo + hi), "delta_cell": pr.fixed_drop(m, xs, 0.5 * (lo + hi))}


def main():
    torch.set_num_threads(2)
    u, los = overlaps()
    res = {"layer2_share": A, "unrelated_score": u, "lure_scores": los, "ends": {}}
    for d in ENDS:
        res["ends"][str(d)] = run_end(d, u, los, 18000)
        print(json.dumps(res["ends"][str(d)]), flush=True)
    res["solve"] = solve_d(u, 18000)
    print(json.dumps(res["solve"]), flush=True)
    (RESULTS / "e18_arithmetic.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
