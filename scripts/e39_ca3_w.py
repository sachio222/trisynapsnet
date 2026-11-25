"""E39 arithmetic on CA3's recurrent weights after one studied list (E37's model, overlap
0.07): how many of a stored pattern's own connected pairs are potentiated, how many of all
other connected pairs are, and what recurrent advantage a fully active stored pattern gives
its own cells under other values of those shares and of the potentiation factor.

    python -I scripts/e39_ca3_w.py

Writes results/e39_ca3_w.json.
"""

import json
import sys
from pathlib import Path
from statistics import NormalDist

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e36_drive as dv  # noqa: E402
import e37_run as r37  # noqa: E402
import e39_ca3 as c3  # noqa: E402

inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
RES = r37.RESULTS
ND = NormalDist()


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
        pr.e34.one_list(c3.COND, "evaluation", 300, 0, cfg, g, name, inp.mst_pairs())
    W, S = c3.W_CAP["W"], (dv.CAP["stored"] > 0).float()
    n = W.shape[0]
    vals, counts = torch.unique(W, return_counts=True)
    conn = W > 0
    # type-pair weights (expected inputs e + 1): 1.5, 2.0, 2.375, 2.875. Thorny-to-thorny pairs carry 2.0,
    # and 3.56 = 2.0 x 1.78 is a potentiated one; no other value is a potentiated weight.
    L = 1.78
    pot = W > 3.5
    tt = (W == 2.0) | pot
    thorny = tt.sum(0) > 0                 # cells that receive thorny-to-thorny input
    sizes = S.sum(1)
    member = S.sum(0)
    within = torch.zeros(n, n, dtype=torch.bool)
    for pt in S:
        idx = pt.nonzero().flatten()
        within[idx[:, None], idx[None, :]] = True
    within.fill_diagonal_(False)
    q = (pot & within).sum().item() / max(1, (within & conn).sum().item())
    q_tt = (pot & within).sum().item() / max(1, (within & tt).sum().item())
    beta = (pot & ~within).sum().item() / (~within & tt).sum().item()
    full = S @ W
    st = c3.stats(full, S)
    Th = thorny.float()[None, :]
    o = (1 - S) * Th
    m_src = (full * S).sum(1) / S.sum(1)
    m_oth = (full * o).sum(1) / o.sum(1)
    sd_th = ((((full - m_oth[:, None]) ** 2) * o).sum(1) / o.sum(1)).sqrt()
    out = {"cells": n, "thorny_cells": int(thorny.sum()), "patterns": int(S.shape[0]),
           "pattern_size_mean": sizes.mean().item(),
           "stored_cells_thorny_share": ((S * Th).sum() / S.sum()).item(),
           "weights": {str(round(v.item(), 3)): int(c) for v, c in zip(vals, counts)},
           "connected_share": conn.float().mean().item(),
           "potentiated_share_within_patterns_connected": q, "potentiated_share_within_patterns_tt": q_tt,
           "potentiated_share_other_tt_pairs": beta,
           "cells_in_no_pattern": int((member == 0).sum()), "max_patterns_per_cell": int(member.max()),
           "full_pattern_advantage_all_cells": st,
           "full_pattern_advantage_thorny_only": {"stored_mean": m_src.mean().item(), "other_mean": m_oth.mean().item(),
                                                  "other_sd": sd_th.mean().item(),
                                                  "advantage_sd": ((m_src - m_oth) / sd_th).mean().item()},
           "solve": []}
    print(json.dumps({k: v for k, v in out.items() if k != "solve"}, indent=1))
    A, p, w = sizes.mean().item(), 0.5, 2.0
    need = ND.inv_cdf(1 - A / n) + ND.inv_cdf(0.81)
    print("advantage needed for 0.81 of a pattern among the {:.0f} most driven of {} cells: {:.2f} sd".format(A, n, need))

    def adv(q_, b_, L_):
        mean = lambda sh: A * p * w * (1 + sh * (L_ - 1))
        var_o = A * p * w ** 2 * ((1 + b_ * (L_ ** 2 - 1)) - p * (1 + b_ * (L_ - 1)) ** 2)
        return (mean(q_) - mean(b_)) / var_o ** 0.5

    print("formula at the model's values (thorny pairs): {:.2f} sd (measured among thorny cells {:.2f})".format(
        adv(q_tt, beta, L), out["full_pattern_advantage_thorny_only"]["advantage_sd"]))
    for q_ in (q_tt, 0.5, 0.8, 1.0):
        row = []
        for L_ in (1.78, 2.5, 3.3):
            out["solve"].append({"within": q_, "other": beta, "factor": L_, "advantage_sd": adv(q_, beta, L_)})
            row.append("x{:.2f} -> {:.2f} sd".format(L_, adv(q_, beta, L_)))
        print("   within-pattern pairs potentiated {:.2f}: ".format(q_) + "  ".join(row))
    out["needed_advantage_sd"] = need
    (RES / "e39_ca3_w.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
