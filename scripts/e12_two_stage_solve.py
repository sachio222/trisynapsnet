"""E12 backward solve, part 2: the overlap after a perirhinal stage and then a
lateral entorhinal layer II stage, each holding every event at its share.

In monkeys area TE does not project to entorhinal cortex directly; its
object information reaches it through perirhinal cortex (Suzuki and Amaral
1994), so the vision code (the stand-in for TE) feeds a perirhinal stage,
which feeds layer II. Background seed 410, lists 0 and 1, closer lures of
list 0, as in part 1 (scripts/e12_backward_solve.py).

Per-event shares from median rates (Deshmukh, Johnson and Knierim 2012) in
two windows, one 125 ms theta cycle and one 2 s picture (WINDOWS); the
perirhinal stage takes the same window as layer II. Layer II also on a grid. In-degree 710 inputs per cell in both stages
(E10's perforant share, 3.47% of 20,449 units, as E11 used for its
perirhinal cells), with 25 and 1,600 for the layer II stage as a sensitivity
check. Stage sizes 20,449 cells (E10's entorhinal unit count).

Writes results/e12_two_stage_solve.json.
"""

import importlib.util
import json
import math
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.eval import recognition as rc  # noqa: E402
from trisynapsnet.model import entorhinal as ec  # noqa: E402
from trisynapsnet.model import modules  # noqa: E402

spec = importlib.util.spec_from_file_location("e12bs", REPO / "scripts" / "e12_backward_solve.py")
bs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bs)

def per_picture(rate, seconds=2.0):
    """Share of cells with at least one spike in a 2 s picture, Poisson at the rate."""
    return 1.0 - math.exp(-rate * seconds)


# per-event shares from median rates (Deshmukh, Johnson and Knierim 2012), in two
# windows: one 125 ms theta cycle, and one 2 s picture
WINDOWS = {"cycle": {"prh": 0.27 * 0.125, "lec": (0.22 * 0.125, 0.6 * 0.125)},
           "picture": {"prh": per_picture(0.27), "lec": (per_picture(0.22), per_picture(0.6))}}
LEC_SHARES = (0.7, 0.5, 0.36, 0.2, 0.1, 0.075, 0.05, 0.0275, 0.01)
N = 20449
K = ec.half_up(modules.PP_SHARE * N)
K_LEC = (25, K, 1600)
OUT = REPO / "results" / "e12_two_stage_solve.json"


def main():
    torch.set_num_threads(2)
    data = bs.lists()
    study0, (lcodes, level, paired) = data[0][0], data[0][1]
    res = {"k_in": K, "cells": N, "windows": WINDOWS, "prh": {}, "lec": {}}
    for wname, w in WINDOWS.items():
        prh = ec.Stage(study0.shape[1], N, K, w["prh"], seed=rc.derive("e12 solve prh", 0))
        P = [prh(d[0]) for d in data]
        Pl = prh(lcodes)
        res["prh"][wname] = {"share": w["prh"], "score": ec.score(torch.cat(P)),
                             "lure": bs.lure_scores(P[0], Pl, level, paired)}
        print("prh", wname, json.dumps(res["prh"][wname]), flush=True)
        for k in K_LEC:
            for p in sorted(set(LEC_SHARES) | set(w["lec"]), reverse=True):
                if k != K and p not in w["lec"]:
                    continue
                t0 = time.time()
                lec = ec.Stage(N, N, k, p, seed=rc.derive("e12 solve lec", k))
                L = [lec(x) for x in P]
                Ll = lec(Pl)
                key = "{}|{}|{}".format(wname, k, p)
                res["lec"][key] = {"score": ec.score(torch.cat(L)), "lure": bs.lure_scores(L[0], Ll, level, paired),
                                   "recorded_end": p in w["lec"]}
                print(key, json.dumps(res["lec"][key]), "({:.0f} s)".format(time.time() - t0), flush=True)
                OUT.write_text(json.dumps(res, indent=1))
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
