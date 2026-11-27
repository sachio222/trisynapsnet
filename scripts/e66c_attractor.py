"""E66c: are the stored CA3 patterns fixed points of the model's own recurrent weights?

One intact list per overlap level. Start from a stored pattern M itself and let
the 68 cells with the most recurrent input fire, 8 rounds, no feedforward input:
(1) learned part only (W - W0), (2) full weights W, (3) full weights with each
cell's in-degree removed. Also the signal: with M active, learned input into
M's cells against other thorny cells, in sd of the latter; and how much of it
comes from M's own pairs against pairs of other stored patterns.

    python -I scripts/e66c_attractor.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e66_completion as e66  # noqa: E402

torch, fd, pr, sc, ci, inp, qk, r47, r37 = e66.torch, e66.fd, e66.pr, e66.sc, e66.ci, e66.inp, e66.qk, e66.r47, e66.r37
CAP, top = e66.CAP, e66.top


def main():
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e66.install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    res = {}
    for cond in ("u0.07_T0.68", "u0.19_T0.68"):
        CAP.clear()
        gz = json.loads(r47.gpath(cond.split("_")[0][1:]).read_text())
        with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
            s.update(r47.OVER)
            g = sc.gains_for(name, base)
            g["dg"]["gain"] = gz["dg"]["gain"]
            for key in (name, ci.NAME, fd.gain_name(name)):
                g["ca3"][key] = {"gain": gz["study"]["gain"]}
            for key in (name, ci.NAME, fd.recall_name(name)):
                g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
            pr.e34.one_list(cond, "background", 0, 0, cfg, g, name, inp.mst_pairs())
        W, W0 = CAP["W"].float(), CAP["W0"].float()
        L = W - W0
        M = (CAP["mem"].stored > 0).float()
        thorny = CAP["study"].thorny.bool()
        indeg = W0.sum(0) / W0.shape[0]
        k = int(round(M.sum(1).mean().item()))
        out = {"patterns": int(M.shape[0]), "k": k, "patterns_per_cell": round(M.sum(0)[thorny].mean().item(), 2),
               "learned_pairs_share": round(((L > 0).float().sum() / (W0 > 0).float().sum()).item(), 4)}
        for label, Wx, dm in (("learned_only", L, False), ("full", W, False), ("full_in_degree_removed", W, True)):
            a = M.clone()
            for _ in range(8):
                r = a @ Wx
                if dm:
                    r = r - a.sum(1, keepdim=True) * indeg[None, :]
                r[:, ~thorny] = -1e9 if label != "full" else r[:, ~thorny]
                a = top(r, k)
            out["kept_after_8_rounds_" + label] = round(((a * M).sum(1) / M.sum(1)).mean().item(), 3)
        r = M @ L
        inM = (r * M).sum(1) / M.sum(1)
        outside = (1 - M) * thorny.float()[None, :]
        mo = (r * outside).sum(1) / outside.sum(1)
        sdo = (((r - mo[:, None]) ** 2) * outside).sum(1).div(outside.sum(1)).sqrt()
        out["learned_signal_sd"] = round(((inM - mo) / sdo).mean().item(), 2)
        Mb = (M > 0)
        own = torch.stack([(M[j] @ (L * (M[j][:, None] * M[j][None, :]))) for j in range(M.shape[0])])
        out["learned_input_to_M_from_own_pairs"] = round(((own * M).sum(1) / M.sum(1)).mean().item(), 3)
        out["learned_input_to_M_total"] = round(inM.mean().item(), 3)
        out["learned_input_outside_mean"] = round(mo.mean().item(), 3)
        out["learned_input_outside_sd"] = round(sdo.mean().item(), 3)
        out["unpotentiated_input_outside_sd"] = round(((M @ W0) * outside).std().item(), 3)
        res[cond] = out
        print(cond, json.dumps(out), flush=True)
    (r37.RESULTS / "e66c_attractor.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
