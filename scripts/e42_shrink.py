"""E42 probe (not a protocol run): CA3's unpotentiated recurrent wiring with the cell-to-cell spread of
a human-size network (results/e42.md). At recall, intact and no-DG arms:

    W' = w (p + s (C - p)) + C P (L - 1) w

w and p the model's weight and connection probability for each type pair (foundations.sparse_pairs),
C the model's wiring, P its potentiated pairs, L the potentiation factor; s scales the sd of the random
wiring and keeps every mean. Levels on B from E40 (old 0.360, new 0.103). Overlap 0.07, keep 0.68.

    python -I scripts/e42_shrink.py --s 1 0.5 0.28 --lists 2

Writes results/e42_shrink.json.
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e37_run as r37  # noqa: E402

inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
RES = r37.RESULTS
COND = "u0.07_T0.68"
OLD, NEW = 0.360, 0.103
S = {"s": 1.0}


def install():
    rec0 = pr.ci._recall

    def recall(mem, codes, condition, study, arm, W, block=128, pp_codes=None):
        if S["s"] != 1.0 and arm in ("intact", "no_dg"):
            st = fd.SETTINGS[condition]
            n = W.shape[0]
            th = study.thorny if (st["athorny"] and getattr(study, "has_types", False)) else None
            p, w = fd.sparse_pairs(fd.pair_scales(th, st["rates"]))
            t = fd._types(n, th)
            Pm, Wb = p[t[:, None], t[None, :]].float(), w[t[:, None], t[None, :]].float()
            C = (W > 0).float()
            pot = ((W > Wb + 1e-3) & (W > 0)).float()
            W2 = Wb * (Pm + S["s"] * (C - Pm)) + pot * (st["rec_ltp"] - 1.0) * Wb
            W = W2.fill_diagonal_(0.0)
        return rec0(mem, codes, condition, study, arm, W, block=block, pp_codes=pp_codes)

    pr.ci._recall = recall


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--s", type=float, nargs="+", required=True)
    ap.add_argument("--lists", type=int, default=2)
    a = ap.parse_args()
    inp.keep_fractions = qk.keep_recorded
    install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact", "no_dg"]
    gz = json.loads(r37.gpath("0.07").read_text())
    res = {"cond": COND, "levels": {"old": OLD, "new": NEW}, "rows": []}
    with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(r37.OVER)
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = gz["dg"]["gain"]
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": gz["study"]["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
        pairs = inp.mst_pairs()
        for sv in a.s:
            S["s"] = sv
            ls = [pr.e34.one_list(COND, "evaluation", 300, i, cfg, g, name, pairs) for i in range(a.lists)]
            cat = lambda f: np.array(sum([list(f(x)) for x in ls], []), dtype=float)
            ty = cat(lambda x: x["types"])
            row = {"s": sv, "arms": {}}
            for arm in pr.e34.ARMS:
                B = cat(lambda x: [0.0 if v != v else v for v in x["ca3"][arm]["best_overlap"]])
                fc = cat(lambda x: x["ca3"][arm]["final_cells"])
                r = {"final_cells": [float(np.median(fc[ty == t])) for t in (0, 1, 2)],
                     "B_median": [float(np.median(B[ty == t])) for t in (0, 1, 2)],
                     "above_old": [float(np.mean(B[ty == t] > OLD)) for t in (0, 1, 2)],
                     "above_new": [float(np.mean(B[ty == t] > NEW)) for t in (0, 1, 2)]}
                row["arms"][arm] = r
                print("s {:<5} {:7s} cells rep/lure/foil {} | B {} | above 'old' {} | above 'new' {}".format(
                    sv, arm, r["final_cells"], [round(v, 2) for v in r["B_median"]], [round(v, 2) for v in r["above_old"]],
                    [round(v, 2) for v in r["above_new"]]), flush=True)
            res["rows"].append(row)
            (RES / "e42_shrink.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
