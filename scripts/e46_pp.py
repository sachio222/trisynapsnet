"""E46 probe (not a protocol run): CA3 with the rat's count of perforant synapses per cell (3,750;
results/e46.md) in place of the rat's share of entorhinal cells (710 of the model's 20,449 units).

E38's model, overlap 0.07, lure keep 0.68. CA3 study and recall gains are set again to the model's
activity targets, as scripts/e41_scale.py. Arms intact and no DG. Recall under the model's pooled
inhibition (k 0) and under k-winners at k cells. Reported: the perforant advantage of a repeat's and
a lure's (source's) stored cells at recall, the overlap of intact stored patterns with the patterns the
perforant input alone stores (the no-DG memory), cells firing, B, own-pattern overlap, and shares at
the intact "old" and "new" levels of each setting.

    python -I scripts/e46_pp.py --pp-degree 3750 --k 0 68 --lists 2

Writes results/e46_pp_n<degree>.json.
"""

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e37_run as r37  # noqa: E402
import e42_trace as tr  # noqa: E402

inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
rc = inp.rc
RES = r37.RESULTS
COND = "u0.07_T0.68"
K = {"k": 0}
CAP = {}


def install(degree):
    wire0 = rc.wire_perforant

    def wire(n, ec_dim, seed, share=None, block=256):
        return wire0(n, ec_dim, seed, share=degree / ec_dim, block=block)

    rc.wire_perforant = wire
    rf0 = fd.recall_fire

    def recall_fire(condition, study):
        f = rf0(condition, study)
        if K["k"]:
            f.k = K["k"]
        return f

    fd.recall_fire = recall_fire
    rec0 = pr.ci._recall

    def recall(mem, codes, condition, study, arm, W, block=128, pp_codes=None):
        if arm in ("intact", "no_dg") and arm not in CAP:
            s = fd.SETTINGS[condition]
            f = fd.ach_at(s, "recall")
            pp = fd.perforant_input(mem.pp, codes if pp_codes is None else pp_codes, s["naive"], s["pp_ltp"]) * f["pp"]
            CAP[arm] = {"pp": pp[:block].float(), "stored": (mem.stored > 0).float().clone(),
                        "in_degree": int(mem.pp.C[0].sum().item()) if hasattr(mem.pp, "C") else None}
        return rec0(mem, codes, condition, study, arm, W, block=block, pp_codes=pp_codes)

    pr.ci._recall = recall


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pp-degree", type=int, required=True)
    ap.add_argument("--k", type=int, nargs="+", default=[0])
    ap.add_argument("--lists", type=int, default=2)
    ap.add_argument("--threads", type=int, default=3)
    ap.add_argument("--pp-ltp", type=float, default=None)
    a = ap.parse_args()
    over = dict(r37.OVER)
    if a.pp_ltp:
        over["pp_ltp"] = a.pp_ltp
    inp.keep_fractions = qk.keep_recorded
    install(a.pp_degree)
    cfg, base = pr.e34.setup(a.threads)
    pr.e34.ARMS[:] = ["intact", "no_dg"]
    cd = sc.cd
    t0 = time.time()
    e34g = json.loads((RES / "e34_gains_u0.07.json").read_text())
    base2 = json.loads(json.dumps(base))
    base2["dg"]["gain"] = e34g["dg"]["gain"]          # DG does not use CA3's perforant wiring
    gin = cd.sw.list_inputs([(sd, inp.ListInputs("u0.07_T0.29", "background", sd, 0).study) for sd in range(4)], cfg)
    with pr.patched(r37.V), cd.candidate(0.30) as s:
        s.update(over)
        gs = cd.sw.set_gain(s, cfg, gin, base2)
        ci.STATE["phase"] = "recall"
        sr = dict(s, ach=None, ach_recall=False)
        sr.update(mossy=s["mossy"] * r37.M_RECALL, ffi=None if s["ffi"] is None else s["ffi"] * r37.M_RECALL)
        gr = cd.sw.set_gain(sr, cfg, gin, base2)
        ci.STATE["phase"] = "study"
    out = {"pp_degree": a.pp_degree, "pp_ltp": over["pp_ltp"], "cond": COND, "study": gs, "recall": gr, "rows": []}
    print("gains", json.dumps({"study": gs, "recall": gr}, default=str), "({:.0f} s)".format(time.time() - t0), flush=True)
    pairs = inp.mst_pairs()
    with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(over)
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = e34g["dg"]["gain"]
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": gs["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": gr["gain"]}
        for kk in a.k:
            K["k"] = kk
            ls = []
            for i in range(a.lists):
                ls.append(pr.e34.one_list(COND, "evaluation", 300, i, cfg, g, name, pairs))
                print("k", kk, "list", i, "{:.0f} s".format(ls[-1]["seconds"]), flush=True)
            if "inputs" not in out:
                x = ls[0]
                ty, src = torch.tensor(x["types"])[:128], torch.tensor(x["paired"])[:128]
                M = CAP["intact"]["stored"][src.clamp_min(0)]
                T = torch.ones_like(M)
                out["inputs"] = {"in_degree": CAP["intact"]["in_degree"]}
                for t, nm in ((0, "repeat"), (1, "lure")):
                    ad, mi, mo, sd = tr.adv(CAP["intact"]["pp"][ty == t], M[ty == t], T[ty == t])
                    out["inputs"][nm] = {"advantage_sd": ad.mean().item(), "in": mi.mean().item(), "out": mo.mean().item(), "sd": sd.mean().item()}
                Si, Sn = CAP["intact"]["stored"], CAP["no_dg"]["stored"]
                same = ((Si * Sn).sum(1) / torch.maximum(Si.sum(1), Sn.sum(1)).clamp_min(1)).mean().item()
                out["storage"] = {"intact_vs_perforant_only_overlap": same, "pattern_cells_intact": Si.sum(1).mean().item(),
                                  "pattern_cells_no_dg": Sn.sum(1).mean().item(),
                                  "patterns_per_cell_no_dg_max": int(Sn.sum(0).max().item()),
                                  "patterns_per_cell_intact_max": int(Si.sum(0).max().item())}
                print("in-degree", out["inputs"]["in_degree"], "perforant advantage repeat {:.2f} sd (in {:.1f}, out {:.1f}, sd {:.1f}), lure {:.2f} sd".format(
                    out["inputs"]["repeat"]["advantage_sd"], out["inputs"]["repeat"]["in"], out["inputs"]["repeat"]["out"],
                    out["inputs"]["repeat"]["sd"], out["inputs"]["lure"]["advantage_sd"]), flush=True)
                print("storage", json.dumps(out["storage"]), flush=True)
            cat = lambda f: np.array(sum([list(f(x)) for x in ls], []), dtype=float)
            ty = cat(lambda x: x["types"])
            B = {arm: cat(lambda x: [0.0 if v != v else v for v in x["ca3"][arm]["best_overlap"]]) for arm in pr.e34.ARMS}
            old = float(np.quantile(B["intact"][ty == 0], 0.188))
            new = float(np.quantile(B["intact"][ty == 2], 0.820))
            row = {"k": kk, "levels": {"old": old, "new": new}, "arms": {}}
            for arm in pr.e34.ARMS:
                fc = cat(lambda x: x["ca3"][arm]["final_cells"])
                po = cat(lambda x: [np.nan if v != v else v for v in x["ca3"][arm]["paired_overlap"]])
                r = {"final_cells": [float(np.median(fc[ty == t])) for t in (0, 1, 2)],
                     "B_median": [float(np.median(B[arm][ty == t])) for t in (0, 1, 2)],
                     "at_old": [float(np.mean(B[arm][ty == t] >= old)) for t in (0, 1, 2)],
                     "above_new": [float(np.mean(B[arm][ty == t] > new)) for t in (0, 1, 2)],
                     "own_overlap": [float(np.nanmean(po[ty == t])) for t in (0, 1)]}
                row["arms"][arm] = r
                print("k {} {:7s} cells {} | B {} | at 'old' {} | above 'new' {} | own-pattern overlap rep/lure {}".format(
                    kk, arm, r["final_cells"], [round(v, 2) for v in r["B_median"]], [round(v, 2) for v in r["at_old"]],
                    [round(v, 2) for v in r["above_new"]], [round(v, 2) for v in r["own_overlap"]]), flush=True)
            out["rows"].append(row)
            (RES / "e46_pp_n{}{}.json".format(a.pp_degree, "_L{:g}".format(a.pp_ltp) if a.pp_ltp else "")).write_text(json.dumps(out, indent=1, default=str))
    out["seconds"] = time.time() - t0


if __name__ == "__main__":
    main()
