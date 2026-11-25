"""E39 arithmetic: CA3 recall if more of a stored pattern's own recurrent synapses were
potentiated at study.

Same list and captured inputs as e39_ca3.py. In the model 0.37 of a stored pattern's
connected pairs are potentiated (x1.78). Here further within-pattern connected
thorny-to-thorny pairs are potentiated at random to reach a share q, and the static recall
of e39_ca3.py (k most driven cells fire, 5 rounds, model's perforant, mossy and recurrent
values) gives the share of the stored pattern recalled: for exact repeats, and for lures by
their keep (a lure that keeps 0.6 stands in for a repeat that keeps 0.6).

    python -I scripts/e39_ca3_q.py

Writes results/e39_ca3_q.json.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e36_drive as dv  # noqa: E402
import e37_run as r37  # noqa: E402
import e39_ca3 as c3  # noqa: E402

inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
RES = r37.RESULTS
QS = [None, 0.5, 0.65, 0.8, 1.0]
EDGES = [0.0, 0.3, 0.4, 0.5, 0.7]


def main():
    inp.keep_fractions = qk.keep_recorded
    dv.install()
    c3.install_w()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    gz = json.loads(r37.gpath("0.07").read_text())
    with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(r37.OVER)
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = gz["dg"]["gain"]
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": gz["study"]["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
        out = pr.e34.one_list(c3.COND, "evaluation", 300, 0, cfg, g, name, inp.mst_pairs())
    CAP, W0 = dv.CAP, c3.W_CAP["W"]
    S = (CAP["stored"] > 0).float()
    n = W0.shape[0]
    k = int(round(S.sum(1).mean().item()))
    ty, src, T = torch.tensor(out["types"]), torch.tensor(out["paired"]), torch.tensor(out["T"])
    within = torch.zeros(n, n, dtype=torch.bool)
    for pt in S:
        idx = pt.nonzero().flatten()
        within[idx[:, None], idx[None, :]] = True
    within.fill_diagonal_(False)
    cand = within & (W0 == 2.0)
    pot0 = within & (W0 > 3.5)
    q0 = pot0.sum().item() / (cand | pot0).sum().item()
    gen = torch.Generator().manual_seed(0)
    u = torch.rand(n, n, generator=gen)
    res = {"model_share": q0, "k": k, "rows": []}

    def per_item(W, sel, m=1.0):
        mask = S[src[sel]]
        pp, mo = CAP["pp"][sel], m * CAP["mossy"][sel]
        state = torch.zeros_like(pp).scatter_(1, pp.topk(k, dim=1).indices, 1.0)
        for _ in range(c3.ROUNDS):
            state = torch.zeros_like(pp).scatter_(1, (pp + mo + state @ W).topk(k, dim=1).indices, 1.0)
        return (state * mask).sum(1) / mask.sum(1)

    print("share of a stored pattern's connected pairs potentiated in the model: {:.2f}".format(q0))
    for q in QS:
        W = W0.clone()
        if q is not None:
            add = cand & (u < (q - q0) / (1 - q0))
            W[add] = 3.56
        rep = per_item(W, ty == 0)
        lure = per_item(W, ty == 1)
        Tl = T[ty == 1]
        row = {"share": q0 if q is None else q, "repeat_mean": rep.mean().item(),
               "repeat_over_0.8": (rep >= 0.8).float().mean().item(), "lure_by_keep": [],
               "lure_over_0.8_by_keep": []}
        for lo, hi in zip(EDGES[:-1], EDGES[1:]):
            m = (Tl >= lo) & (Tl < hi)
            row["lure_by_keep"].append(lure[m].mean().item())
            row["lure_over_0.8_by_keep"].append((lure[m] >= 0.8).float().mean().item())
        # the dentate input left out at recall (its stored patterns unchanged): does CA3 then complete lures?
        rep0, lure0 = per_item(W, ty == 0, 0.0), per_item(W, ty == 1, 0.0)
        row["no_mossy"] = {"repeat_mean": rep0.mean().item(), "lure_by_keep": [], "lure_over_0.8_by_keep": []}
        for lo, hi in zip(EDGES[:-1], EDGES[1:]):
            m = (Tl >= lo) & (Tl < hi)
            row["no_mossy"]["lure_by_keep"].append(lure0[m].mean().item())
            row["no_mossy"]["lure_over_0.8_by_keep"].append((lure0[m] >= 0.8).float().mean().item())
        print("     without dentate input at recall: repeat {:.2f}; lures by keep {} (0.8 or more: {})".format(
            row["no_mossy"]["repeat_mean"], [round(v, 2) for v in row["no_mossy"]["lure_by_keep"]],
            [round(v, 2) for v in row["no_mossy"]["lure_over_0.8_by_keep"]]))
        res["rows"].append(row)
        print("share {:.2f}: repeat recalls {:.2f} of its pattern ({:.2f} of repeats recall 0.8 or more); lures by keep "
              "{}: {}  (0.8 or more: {})".format(row["share"], row["repeat_mean"], row["repeat_over_0.8"], EDGES,
                                                [round(v, 2) for v in row["lure_by_keep"]],
                                                [round(v, 2) for v in row["lure_over_0.8_by_keep"]]))
    (RES / "e39_ca3_q.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
