"""E12 backward solve: the active share of a layer II stage at which the
overlap between drawings falls in the recorded 0.07 to 0.19, at each in-degree.

Background seed 410, lists 0 and 1 (study drawings; closer lures C1 to C5 of
list 0). A stage of N cells, each with k_in distinct inputs drawn at random
from the vision code's 20,449 units; a unit is active when its code is
positive (as the perforant path counts it). A cell's excitation is its count
of active inputs. Two firing rules bound the inhibition:

    per drawing   the share p most excited cells of each drawing fire
                  (feedback inhibition that holds each event's activity);
    one level     one count threshold for every drawing, set so the mean
                  share is p (a fixed threshold with no feedback).

Overlap: E10's Arc similarity score over pairs of study drawings (different
characters). Lure overlap: the score of each closer lure with its studied
drawing, by level. Repeats are the same drawing, score 1.

The shares and in-degrees run are a grid, not settings; the result says
which shares put the overlap inside the recorded range, to be set beside
the recorded shares (results/e12_backward_solve.md).

Writes results/e12_backward_solve.json.
"""

import json
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca3space  # noqa: E402
from trisynapsnet.eval import familiarity as fm  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402
from trisynapsnet.model import entorhinal as ec  # noqa: E402

SEED, LISTS, N = 410, 2, 4000
K_IN = (10, 25, 50, 100, 200, 400, 800, 1600)
SHARES = (0.5, 0.3, 0.2, 0.1, 0.075, 0.05, 0.0275, 0.02, 0.01, 0.005)
RANGE = (0.07, 0.19)
OUT = REPO / "results" / "e12_backward_solve.json"


def lists():
    codes = bh.Codes(bh.encode_split("background"))
    enc = rc.Encoder("background")
    lv = json.loads((REPO / "results" / "e8b_lure_levels.json").read_text())
    mags = [x["magnitude"] for x in lv["levels"]]
    out = []
    for i in range(LISTS):
        lst, study, _ = fm.build("background", SEED, i, codes)
        close = None
        if i == 0:
            close = rc.closer_lures(enc, codes, lst, mags, ca3space.generator(
                "e8b distort", "background", fm.LOAD, fm.PER_CHAR, SEED, i))
        out.append((study, close))
    return out


def lure_scores(A_study, A_lure, level, paired):
    out = {}
    for lv in sorted(set(level.tolist())):
        rows = (level == lv).nonzero().flatten()
        s = [ec.pair_score(A_lure[r], A_study[paired[r]]) for r in rows.tolist()]
        s = [x for x in s if x == x]
        out[str(lv)] = sum(s) / len(s) if s else float("nan")
    return out


def main():
    torch.set_num_threads(2)
    data = lists()
    study0, (lcodes, level, paired) = data[0][0], data[0][1]
    res = {"input": {"score": ec.score(torch.cat([d[0] for d in data]) > 0),
                     "active_share": (torch.cat([d[0] for d in data]) > 0).float().mean().item(),
                     "lure": lure_scores(study0 > 0, lcodes > 0, level, paired)},
           "points": {}, "range": RANGE, "cells": N, "seed": SEED, "lists": LISTS}
    print("input", json.dumps(res["input"]), flush=True)
    for k in K_IN:
        t0 = time.time()
        idx = ec.wire(N, study0.shape[1], k, seed=rc.derive("e12 solve", k))
        n_st = [ec.active_counts(idx, d[0] > 0) for d in data]
        n_lu = ec.active_counts(idx, lcodes > 0)
        allst = torch.cat(n_st)
        for p in SHARES:
            row = {}
            # per drawing: each drawing's own top share
            A = torch.cat([ec.top_share(x, p) for x in n_st])
            row["per_drawing"] = {"score": ec.score(A),
                                  "lure": lure_scores(ec.top_share(n_st[0], p), ec.top_share(n_lu, p),
                                                      level, paired)}
            # one level: the threshold count that gives a mean share p over study drawings
            thr = allst.flatten().kthvalue(max(1, int(round((1 - p) * allst.numel())))).values.item()
            G = allst > thr
            Gl = n_lu > thr
            row["one_level"] = {"threshold_count": thr, "share": G.float().mean().item(),
                                "share_sd_over_drawings": G.float().mean(dim=1).std().item(),
                                "score": ec.score(G),
                                "lure": lure_scores(n_st[0] > thr, Gl, level, paired)}
            res["points"]["{}|{}".format(k, p)] = row
        print("k_in {}: {} ({:.0f} s)".format(k, " ".join(
            "{}:{:.3f}/{:.3f}".format(p, res["points"]["{}|{}".format(k, p)]["per_drawing"]["score"],
                                       res["points"]["{}|{}".format(k, p)]["one_level"]["score"])
            for p in SHARES), time.time() - t0), flush=True)
        OUT.write_text(json.dumps(res, indent=1))
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
