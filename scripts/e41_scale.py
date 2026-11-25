"""E41 probe (not a protocol run): does CA3 complete, and does removing the dentate gyrus let lures
pass as their sources, when the network is larger?

E38's model at 1/<denominator> of human cell counts (the model runs at 1/500). At each size the
gains are set again to the model's own activity targets (DG 2% of granule cells per item, CA3
stored patterns 2% of cells), exactly as E34 and E37 set them; nothing is set from behaviour. Then
evaluation lists at overlap 0.07, lure keep 0.68, arms intact and no DG. Read: CA3 cells firing at
recall, B (largest overlap of CA3's final state with any stored pattern), and the share of lures
whose B reaches the level 0.812 of the intact model's repeats reach, in each arm.

    python -I scripts/e41_scale.py --denominator 250 --lists 2

Writes results/e41_scale_d<denominator>.json.
"""

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e37_run as r37  # noqa: E402

inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
rc = inp.rc
RES = r37.RESULTS
COND = "u0.07_T0.68"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--denominator", type=int, required=True)
    ap.add_argument("--lists", type=int, default=2)
    ap.add_argument("--threads", type=int, default=3)
    ap.add_argument("--window", type=float, default=None)
    ap.add_argument("--target", type=float, default=None)
    a = ap.parse_args()
    rc.DENOMINATOR = a.denominator
    if a.window:
        fd.RECALL_WINDOW_MS = a.window
    inp.keep_fractions = qk.keep_recorded
    cfg, base = pr.e34.setup(a.threads)
    pr.e34.ARMS[:] = ["intact", "no_dg"]
    cd = sc.cd
    t0 = time.time()
    out = {"denominator": a.denominator, "recall_window_ms": fd.RECALL_WINDOW_MS, "ca3_target": a.target, "cond": COND, "cells": {k: cfg[k] for k in ("dg_units", "ca3_units", "ca1_units")}}
    # DG gain, as e34_run cmd_gains
    n_dg = cfg["dg_units"]
    dg_k = fd.target_count(fd.DG_TARGET, n_dg)
    tops = []
    for seed in range(5):
        for i in range(inp.LISTS_PER_SEED):
            gi = inp.ListInputs("u0.07_T0.29", "background", seed, i)
            dg = rc.StreamDG(gi.study.shape[1], n_dg, cfg["dg_k"], cfg["dg_gamma"], cfg["dg_knockout"], seed=seed * 1000 + i)
            tops.append(dg.drive(gi.study).float().topk(min(n_dg, 10 * dg_k), dim=1).values)
    g_dg, act_dg, ok_dg = fd.calibrate_gain(torch.cat(tops), dg_k, fd.DG_THETA, cap=fd.dg_cap(n_dg))
    del tops
    base2 = json.loads(json.dumps(base))
    base2["dg"]["gain"] = g_dg
    print("cells", out["cells"], "DG gain {:.4g} cells {:.1f} reached {} ({:.0f} s)".format(g_dg, act_dg, ok_dg, time.time() - t0), flush=True)
    # CA3 study and recall gains for the variant, as e37_run cmd_gains
    gin = cd.sw.list_inputs([(sd, inp.ListInputs("u0.07_T0.29", "background", sd, 0).study) for sd in range(4)], cfg)
    with pr.patched(r37.V), cd.candidate(0.30) as s:
        s.update(r37.OVER)
        if a.target:
            s["target"] = a.target
        gs = cd.sw.set_gain(s, cfg, gin, base2)
        ci.STATE["phase"] = "recall"
        sr = dict(s, ach=None, ach_recall=False)
        sr.update(mossy=s["mossy"] * r37.M_RECALL, ffi=None if s["ffi"] is None else s["ffi"] * r37.M_RECALL)
        gr = cd.sw.set_gain(sr, cfg, gin, base2)
        ci.STATE["phase"] = "study"
    out.update(dg={"gain": g_dg, "cells": act_dg, "reached": ok_dg}, study=gs, recall=gr)
    print("gains", json.dumps({"study": gs, "recall": gr}, default=str), "({:.0f} s)".format(time.time() - t0), flush=True)
    pairs = inp.mst_pairs()
    with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(r37.OVER)
        if a.target:
            s["target"] = a.target
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = g_dg
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": gs["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": gr["gain"]}
        ls = []
        for i in range(a.lists):
            ls.append(pr.e34.one_list(COND, "evaluation", 300, i, cfg, g, name, pairs))
            print("list", i, "{:.0f} s".format(ls[-1]["seconds"]), flush=True)
    cat = lambda f: np.array(sum([list(f(x)) for x in ls], []), dtype=float)
    ty = cat(lambda x: x["types"])
    B = {arm: cat(lambda x: [0.0 if v != v else v for v in x["ca3"][arm]["best_overlap"]]) for arm in pr.e34.ARMS}
    lvl = float(np.quantile(B["intact"][ty == 0], 0.188))
    newl = float(np.quantile(B["intact"][ty == 2], 0.820))
    out["levels"] = {"old": lvl, "new": newl}
    out["arms"] = {}
    for arm in pr.e34.ARMS:
        fc = cat(lambda x: x["ca3"][arm]["final_cells"])
        ph = cat(lambda x: [np.nan if v != v else v for v in x["ca3"][arm]["phi_paired"]])
        r = {"final_cells": [float(np.median(fc[ty == t])) for t in (0, 1, 2)],
             "B_median": [float(np.median(B[arm][ty == t])) for t in (0, 1, 2)],
             "above_old": [float(np.mean(B[arm][ty == t] >= lvl)) for t in (0, 1, 2)],
             "above_new": [float(np.mean(B[arm][ty == t] > newl)) for t in (0, 1, 2)],
             "own_phi": [float(np.nanmean(ph[ty == t])) for t in (0, 1)]}
        out["arms"][arm] = r
        print("{:7s} cells rep/lure/foil {} | B {} | at the intact repeat level {} | above 'new' {} | own phi rep/lure {}".format(
            arm, r["final_cells"], [round(v, 2) for v in r["B_median"]], [round(v, 2) for v in r["above_old"]],
            [round(v, 2) for v in r["above_new"]], [round(v, 2) for v in r["own_phi"]]), flush=True)
    out["seconds"] = time.time() - t0
    (RES / ("e41_scale_d{}{}{}.json".format(a.denominator, "_w{:g}".format(a.window) if a.window else "", "_t{:g}".format(a.target) if a.target else ""))).write_text(json.dumps(out, indent=1, default=str))


if __name__ == "__main__":
    main()
