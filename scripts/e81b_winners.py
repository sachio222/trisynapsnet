"""E81 addition (docs/e81_protocol.md): which cells join at recall, at 3,400 and 21,500 cells, control arm.

    python -I scripts/e81b_winners.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e81_dynamics as e81  # noqa: E402

torch, fd, pr, sc, ci, inp, qk, r47, r37, e78 = e81.torch, e81.fd, e81.pr, e81.sc, e81.ci, e81.inp, e81.qk, e81.r47, e81.r37, e81.e78
CAP, KEEP = e81.CAP, e81.KEEP
OUT = r37.RESULTS / "e81b_winners.json"


def main():
    cond = "u0.07_T0.68"
    fitted = json.loads(e81.OUT.read_text())[cond]
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e78.install()
    cfg, base = pr.e34.setup(3)
    torch.set_num_threads(8)
    pr.e34.ARMS[:] = ["intact"]
    gz = json.loads(r47.gpath("0.07").read_text())
    with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(r47.OVER)
        rates, ltp = s["rates"], s["rec_ltp"]
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = gz["dg"]["gain"]
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": gz["study"]["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
        pr.e34.one_list(cond, "background", 0, 0, cfg, g, name, inp.mst_pairs())
    mem = CAP["mem"]
    S0, stored0 = mem.S.float(), (mem.stored > 0).float()
    thorny0 = CAP["study"].thorny.bool().reshape(-1)
    n0 = S0.shape[0]
    res = {}
    for N in (3400, 21500):
        gen = torch.Generator().manual_seed(81)
        if N == n0:
            idx, S, thorny = torch.arange(n0), S0, thorny0
        else:
            reps = N // n0
            idx = torch.cat([torch.randperm(n0, generator=gen) for _ in range(reps)] +
                            [torch.randperm(n0, generator=gen)[:N - reps * n0]])
            thorny = thorny0[idx]
            S = fd.recurrent_scale(N, thorny, rates, 81).float()
        stored = stored0[:, idx]
        W = e81.weights("control", S, stored, gen, ltp)
        calls = e81.scaled_calls(idx, n0, W, 1.0)
        J = e81.window(calls, fitted["{}_control".format(N)]["m"]).bool()
        any_j = J.any(0)
        inter = (J.float() @ J.float().T)
        size = J.sum(1).float()
        jac = inter / (size[:, None] + size[None, :] - inter).clamp_min(1)
        off = ~torch.eye(J.shape[0], dtype=torch.bool)
        theta = calls[0][2].cells.theta
        theta = theta.float() if torch.is_tensor(theta) else torch.full((N,), float(theta))
        indeg = S.sum(0)
        r = {"N": N, "athorny_share_of_cells": round((~thorny).float().mean().item(), 3),
             "athorny_share_of_joined": round(((J & ~thorny[None, :]).sum() / J.sum()).item(), 3),
             "cells_ever_joining": int(any_j.sum()), "mean_pairwise_overlap_between_items": round(jac[off].mean().item(), 3),
             "rheobase_joined": round(theta.reshape(-1)[-N:][any_j].mean().item(), 3) if theta.numel() >= N else None,
             "rheobase_all": round(theta.reshape(-1)[-N:].mean().item(), 3) if theta.numel() >= N else None,
             "recurrent_indegree_joined": round(indeg[any_j].mean().item(), 1), "recurrent_indegree_all": round(indeg.mean().item(), 1)}
        res[str(N)] = r
        print(json.dumps(r), flush=True)
        del W, calls
    OUT.write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
