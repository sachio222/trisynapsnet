"""E42 arithmetic: CA3 recall in the strict-competition limit (only the k most driven cells fire, k the
pattern size, five rounds; the stand-in of e39_ca3.py), with the unpotentiated wiring's random spread
shrunk by s (results/e42.md; s 0.28 for human size) and the share q of within-pattern pairs
potentiated. Intact arm, E38's model, overlap 0.07, lure keep 0.41 (e39_ca3.py's list). Reports the
share of a repeat's pattern recalled and of a lure's source pattern, and the best overlap with any
stored pattern for foils.

    python -I scripts/e42_static.py

Writes results/e42_static.json.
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
    n, k = W0.shape[0], int(round(S.sum(1).mean().item()))
    ty, src = torch.tensor(out["types"]), torch.tensor(out["paired"])
    pp, mo = CAP["pp"], CAP["mossy"]
    thorny = (((W0 == 2.0) | (W0 > 3.5)).sum(0) > 0)
    # base weight and probability per pair from the observed values (type pairs: 1.5, 2.0, 2.375, 2.875 when
    # connected); unconnected pairs take the thorny-thorny values where both cells are thorny, else the
    # athorny pair values are approximated by the mean connected base weight of that row-column type
    t = thorny.long()
    pw = {}
    for a_ in (0, 1):
        for b_ in (0, 1):
            blk = W0[t == a_][:, t == b_]
            base_w = blk[(blk > 0) & (blk < 3.5)]
            w = float(base_w.mode().values) if base_w.numel() else 2.0
            pw[(a_, b_)] = (w - 1.0) / w, w
    Pm = torch.zeros(n, n)
    Wb = torch.zeros(n, n)
    for (a_, b_), (p, w) in pw.items():
        m = (t[:, None] == a_) & (t[None, :] == b_)
        Pm[m], Wb[m] = p, w
    C = (W0 > 0).float()
    pot0 = (W0 > Wb + 1e-3).float() * C
    within = torch.zeros(n, n, dtype=torch.bool)
    for pt in S:
        idx = pt.nonzero().flatten()
        within[idx[:, None], idx[None, :]] = True
    within.fill_diagonal_(False)
    cand = within & (C > 0) & (pot0 == 0)
    q0 = (pot0.bool() & within).sum().item() / max(1, (within & (C > 0)).sum().item())
    u = torch.rand(n, n, generator=torch.Generator().manual_seed(0))
    res = {"pair_values": {str(k_): v for k_, v in pw.items()}, "model_share": q0, "rows": []}
    print("pair (p, w):", pw, "model share", round(q0, 2))

    def recall(W, sel):
        mask = S[src[sel].clamp_min(0)]
        a, b = pp[sel], mo[sel]
        st = torch.zeros_like(a).scatter_(1, a.topk(k, dim=1).indices, 1.0)
        for _ in range(5):
            st = torch.zeros_like(a).scatter_(1, (a + b + st @ W).topk(k, dim=1).indices, 1.0)
        own = ((st * mask).sum(1) / mask.sum(1)).mean().item()
        best = ((st @ S.T) / k).max(dim=1).values.median().item()
        return own, best

    for q in (None, 0.5, 0.65):
        pot = pot0.clone()
        if q is not None:
            pot[cand & (u < (q - q0) / (1 - q0))] = 1.0
        for s_ in (1.0, 0.5, 0.28, 0.0):
            W = Wb * (Pm + s_ * (C - Pm)) + pot * 0.78 * Wb
            W.fill_diagonal_(0.0)
            rep, rb = recall(W, ty == 0)
            lur, lb = recall(W, ty == 1)
            _, fb = recall(W, ty == 2)
            row = {"q": q0 if q is None else q, "s": s_, "repeat_own": rep, "lure_source": lur,
                   "best_median": {"repeat": rb, "lure": lb, "foil": fb}}
            res["rows"].append(row)
            print("q {:.2f} s {:.2f}: repeat recalls {:.2f} of its pattern, lure {:.2f} of its source's; best overlap median rep/lure/foil "
                  "{:.2f}/{:.2f}/{:.2f}".format(row["q"], s_, rep, lur, rb, lb, fb), flush=True)
    (RES / "e42_static.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
