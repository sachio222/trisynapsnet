"""E56 chain arithmetic: how many granule cells must fire per item for a lure to select its source's CA3 cells.

One intact list per overlap level supplies each granule cell's drive at study
and test and the mossy wiring. For an active count A the DG pattern is the A
most driven cells (the feedback-inhibition rule's active set), among all cells
or among the half E54 left. The CA3 cells an item selects are the k thorny
cells with the most mossy drive. Reported: a lure's DG overlap with its source,
and g, the share of the lure's selected CA3 cells that its source's study
pattern also selects (1 for a repeat by construction). No CA3 dynamics.

The saved lists give f = 0.62 for repeats and 0.17 to 0.19 for lures, and the
rule's criterion needs f above about 0.63; f is taken as 0.62 g.

    python -I scripts/e56_sparsity.py
"""

import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e49_support as e49  # noqa: E402

r47, r37 = e49.r47, e49.r37
inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
RES = r37.RESULTS
GOT = {}
Q, FLOOR, F_REPEAT = 0.37, 0.018, 0.62


def install():
    dg0, rec0 = fd.dg_responses, pr.ci._recall

    def dg_responses(s, drive_study, drive_test, gains, cfg):
        GOT["drive_study"], GOT["drive_test"] = drive_study.float(), drive_test.float()
        return dg0(s, drive_study, drive_test, gains, cfg)

    def recall(mem, codes, condition, study, a_, W, block=128, pp_codes=None):
        GOT["mossy"], GOT["thorny"], GOT["k"] = study.mossy_fibres, study.thorny.float(), study.k
        GOT["active"] = (study.dg_test > 0).float().sum(1).mean().item()
        return rec0(mem, codes, condition, study, a_, W, block=block, pp_codes=pp_codes)

    fd.dg_responses, pr.ci._recall = dg_responses, recall


def top(x, k):
    return torch.zeros_like(x).scatter_(1, x.topk(k, dim=1).indices, 1.0)


def main():
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    scores = json.loads((RES / "e52_scores.json").read_text())
    res = {}
    for cond in ("u0.07_T0.68", "u0.19_T0.68"):
        GOT.clear()
        gz = json.loads(r47.gpath(cond.split("_")[0][1:]).read_text())
        with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
            s.update(r47.OVER)
            g = sc.gains_for(name, base)
            g["dg"]["gain"] = gz["dg"]["gain"]
            for key in (name, ci.NAME, fd.gain_name(name)):
                g["ca3"][key] = {"gain": gz["study"]["gain"]}
            for key in (name, ci.NAME, fd.recall_name(name)):
                g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
            out = pr.e34.one_list(cond, "background", 0, 0, cfg, g, name, inp.mst_pairs())
        ty, src = torch.tensor(out["types"]), torch.tensor(out["paired"])
        lure = (ty == 1) & (src >= 0)
        n = GOT["drive_study"].shape[1]
        alive = (torch.rand(n, generator=torch.Generator().manual_seed(5400 + n)) >= 0.5).float()
        f_crit = math.sqrt((scores[cond]["criteria"]["s"] - FLOOR) / Q)
        rows = []
        for label, mask in (("all", torch.ones(n)), ("half", alive)):
            ds = GOT["drive_study"] * mask - (1 - mask) * 1e9
            dt = GOT["drive_test"] * mask - (1 - mask) * 1e9
            for A in (300, 600, 1200, 2400, 4800, 9600):
                if A > mask.sum().item() * 0.9:
                    continue
                S, T = top(ds, A), top(dt, A)
                dg_ov = ((T[lure] * S[src[lure]]).sum(1) / A)
                cs = top(GOT["mossy"].drive(S) * GOT["thorny"][None], GOT["k"])
                ct = top(GOT["mossy"].drive(T) * GOT["thorny"][None], GOT["k"])
                gl = (ct[lure] * cs[src[lure]]).sum(1) / GOT["k"]
                foil = ty == 2
                gf = ((ct[foil] @ cs.T) / GOT["k"]).max(1).values
                row = {"cells": label, "active": A, "active_share_of_left": round(A / mask.sum().item(), 4),
                       "lure_dg_overlap": round(dg_ov.mean().item(), 3), "lure_g": round(gl.mean().item(), 3),
                       "lures_above_criterion": round((F_REPEAT * gl > f_crit).float().mean().item(), 3),
                       "foil_best_g": round(gf.mean().item(), 3)}
                rows.append(row)
                print(cond, row, flush=True)
        res[cond] = {"active_intact": GOT["active"], "f_criterion": f_crit, "g_needed": f_crit / F_REPEAT, "rows": rows}
        print(cond, "intact active", GOT["active"], "f criterion {:.3f} g needed {:.3f}".format(f_crit, f_crit / F_REPEAT), flush=True)
    (RES / "e56_sparsity.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
