"""E43 probe (not a protocol run): CA3 recall when feedback inhibition is fast and strong enough that
only the k most driven cells fire at each step (the model's own k-winners rule, foundations.Fire with
k), in the model's dynamics. Basis: one CA3 pyramidal spike fires an interneuron at rest (Miles 1990),
inhibition in CA3 and the dentate gyrus is mostly lateral and not selective (docs/sources/
ca3_inhibition_circuit.md), and about 1% of CA3 cells fire per event (docs/sources/ca3_event_sparsity.md).

E38's model, overlap 0.07, lure keep 0.68, intact and no-DG arms, k = 68 (the stored-pattern size)
and 34 (1%), potentiated share as the model (q None) or 0.65. Levels on B from the intact arm of the
same setting: "old" where 0.812 of repeats reach, "new" where 0.820 of foils fall below.

    python -I scripts/e43_kwta.py --k 68 34 --q 0 0.65 --lists 2

Writes results/e43_kwta.json.
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e37_run as r37  # noqa: E402
import e41_probe as p41  # noqa: E402

inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
RES = r37.RESULTS
COND = "u0.07_T0.68"
K = {"k": None}


def install():
    rf0 = fd.recall_fire

    def recall_fire(condition, study):
        f = rf0(condition, study)
        if K["k"]:
            f.k = K["k"]
        return f

    fd.recall_fire = recall_fire
    p41.install()           # potentiated share at recall, as e41_probe, in both arms
    p41.Q["arms"] = ("intact", "no_dg")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, nargs="+", required=True)
    ap.add_argument("--q", type=float, nargs="+", default=[0.0])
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
        for kk in a.k:
            for q in a.q:
                K["k"], p41.Q["q"], p41.Q["log"], p41.Q["pp"] = kk, q, [], 1.0
                ls = [pr.e34.one_list(COND, "evaluation", 300, i, cfg, g, name, pairs) for i in range(a.lists)]
                cat = lambda f: np.array(sum([list(f(x)) for x in ls], []), dtype=float)
                ty = cat(lambda x: x["types"])
                B = {arm: cat(lambda x: [0.0 if v != v else v for v in x["ca3"][arm]["best_overlap"]]) for arm in pr.e34.ARMS}
                old = float(np.quantile(B["intact"][ty == 0], 0.188))
                new = float(np.quantile(B["intact"][ty == 2], 0.820))
                row = {"k": kk, "q": q, "levels": {"old": old, "new": new}, "arms": {}}
                for arm in pr.e34.ARMS:
                    fc = cat(lambda x: x["ca3"][arm]["final_cells"])
                    ph = cat(lambda x: [np.nan if v != v else v for v in x["ca3"][arm]["phi_paired"]])
                    r = {"final_cells": [float(np.median(fc[ty == t])) for t in (0, 1, 2)],
                         "B_median": [float(np.median(B[arm][ty == t])) for t in (0, 1, 2)],
                         "at_old": [float(np.mean(B[arm][ty == t] >= old)) for t in (0, 1, 2)],
                         "above_new": [float(np.mean(B[arm][ty == t] > new)) for t in (0, 1, 2)],
                         "own_phi": [float(np.nanmean(ph[ty == t])) for t in (0, 1)]}
                    row["arms"][arm] = r
                    print("k {} q {} {:7s} cells {} | B {} | at 'old' {} | above 'new' {} | own phi {}".format(
                        kk, q, arm, r["final_cells"], [round(v, 2) for v in r["B_median"]], [round(v, 2) for v in r["at_old"]],
                        [round(v, 2) for v in r["above_new"]], [round(v, 2) for v in r["own_phi"]]), flush=True)
                res["rows"].append(row)
                (RES / "e43_kwta.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
