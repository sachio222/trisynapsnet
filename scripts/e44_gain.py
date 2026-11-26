"""E44 probe (not a protocol run): recall with the CA3 feedback-inhibition gain multiplied by m (results/e44.md).
Intact and no-DG arms, E38's model, overlap 0.07, lure keep 0.68. Levels from the intact arm of each m.

    python -I scripts/e44_gain.py --m 1 3 10 --lists 2

Writes results/e44_gain.json.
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
M = {"m": 1.0}


def install():
    rf0 = fd.recall_fire

    def recall_fire(condition, study):
        f = rf0(condition, study)
        if f.gain is not None:
            f.gain = f.gain * M["m"]
        return f

    fd.recall_fire = recall_fire


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=float, nargs="+", required=True)
    ap.add_argument("--lists", type=int, default=2)
    a = ap.parse_args()
    inp.keep_fractions = qk.keep_recorded
    install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact", "no_dg"]
    gz = json.loads(r37.gpath("0.07").read_text())
    res = {"cond": COND, "rows": []}
    with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(r37.OVER)
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = gz["dg"]["gain"]
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": gz["study"]["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
        pairs = inp.mst_pairs()
        for m in a.m:
            M["m"] = m
            ls = [pr.e34.one_list(COND, "evaluation", 300, i, cfg, g, name, pairs) for i in range(a.lists)]
            cat = lambda f: np.array(sum([list(f(x)) for x in ls], []), dtype=float)
            ty = cat(lambda x: x["types"])
            B = {arm: cat(lambda x: [0.0 if v != v else v for v in x["ca3"][arm]["best_overlap"]]) for arm in pr.e34.ARMS}
            old = float(np.quantile(B["intact"][ty == 0], 0.188))
            new = float(np.quantile(B["intact"][ty == 2], 0.820))
            row = {"m": m, "levels": {"old": old, "new": new}, "arms": {}}
            for arm in pr.e34.ARMS:
                fc = cat(lambda x: x["ca3"][arm]["final_cells"])
                ph = cat(lambda x: [np.nan if v != v else v for v in x["ca3"][arm]["phi_paired"]])
                r = {"final_cells": [float(np.median(fc[ty == t])) for t in (0, 1, 2)],
                     "B_median": [float(np.median(B[arm][ty == t])) for t in (0, 1, 2)],
                     "at_old": [float(np.mean(B[arm][ty == t] >= old)) for t in (0, 1, 2)],
                     "above_new": [float(np.mean(B[arm][ty == t] > new)) for t in (0, 1, 2)],
                     "own_phi": [float(np.nanmean(ph[ty == t])) for t in (0, 1)]}
                row["arms"][arm] = r
                print("m {} {:7s} cells {} | B {} | at 'old' {} | above 'new' {} | own phi {}".format(
                    m, arm, r["final_cells"], [round(v, 2) for v in r["B_median"]], [round(v, 2) for v in r["at_old"]],
                    [round(v, 2) for v in r["above_new"]], [round(v, 2) for v in r["own_phi"]]), flush=True)
            res["rows"].append(row)
            (RES / "e44_gain.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
