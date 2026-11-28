"""E72 range test on paper (F5): CA3 completion across the recorded range of one-viewing binding.

The potentiated record is rebuilt from the stored patterns: in each pattern a
cell has a plateau with probability p and then potentiates every connected
input from that pattern; otherwise each connected input from the pattern is
potentiated with probability f (union over the patterns a cell belongs to).
f = (percent per spike) x (spikes per viewing) / 78, the model's own reading
(ledger 7.5). Recorded ends: 1.02% to 2.13% per spike (Kobayashi and Poo 2004),
2 to 27 spikes per viewing (docs/e10_protocol.md, change 21), so f 0.026 to 0.737;
p 0.05 to 0.09 recorded, 0.30 in the model. The rebuilt record at the model's
values (p 0.30, f 0.0785) is checked against the model's own record.
Static competition as E66 (k 68, recurrent output u 1), the model's recall
inputs; unpotentiated wiring spread s 1 (model) or 0.28 (human size, E42).

    python -I scripts/e72_binding.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e66_completion as e66  # noqa: E402

torch, fd, pr, sc, ci, inp, qk, r47, r37 = e66.torch, e66.fd, e66.pr, e66.sc, e66.ci, e66.inp, e66.qk, e66.r47, e66.r37
CAP, top, BINS = e66.CAP, e66.top, e66.BINS
SETS = [("model record", None, None), ("rebuilt, model values", 0.30, 0.0785),
        ("p 0.09, f 0.164 (6 spikes, 2.13%)", 0.09, 0.164), ("p 0.09, f 0.382 (14 spikes, 2.13%)", 0.09, 0.382),
        ("p 0.09, f 0.737 (27 spikes, 2.13%)", 0.09, 0.737), ("p 0.30, f 0.382", 0.30, 0.382), ("p 0.30, f 0.737", 0.30, 0.737),
        ("p 0.05, f 0.026 (low ends)", 0.05, 0.026)]
SPREADS = [1.0, 0.28]


def rebuild(stored, conn, p, f, gen):
    n = stored.shape[1]
    P = torch.zeros(n, n)
    for j in range(stored.shape[0]):
        m = stored[j] > 0
        idx = m.nonzero().flatten()
        plateau = torch.rand(len(idx), generator=gen) < p
        sub = conn[idx][:, idx].clone()                       # from i (row) onto k (column), within the pattern
        keep = torch.rand(sub.shape, generator=gen) < f
        keep[:, plateau] = True                               # a plateau cell potentiates every input from its pattern
        sub = sub * keep.float()
        sub.fill_diagonal_(0.0)
        P[idx.unsqueeze(1), idx.unsqueeze(0)] = torch.maximum(P[idx.unsqueeze(1), idx.unsqueeze(0)], sub)
    return P


def main():
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e66.install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    res = {}
    for cond in ("u0.07_T0.68", "u0.19_T0.68"):
        acc = {(nm, sp): {"lure": [], "stand": [], "exact": [], "foil": [], "pot": []} for nm, _, _ in SETS for sp in SPREADS}
        gz = json.loads(r47.gpath(cond.split("_")[0][1:]).read_text())
        for i in range(e66.LISTS):
            CAP.clear()
            with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
                s.update(r47.OVER)
                g = sc.gains_for(name, base)
                g["dg"]["gain"] = gz["dg"]["gain"]
                for key in (name, ci.NAME, fd.gain_name(name)):
                    g["ca3"][key] = {"gain": gz["study"]["gain"]}
                for key in (name, ci.NAME, fd.recall_name(name)):
                    g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
                out = pr.e34.one_list(cond, "background", 0, i, cfg, g, name, inp.mst_pairs())
            blocks = [b[2:] for b in CAP["blocks"] if b[0] == 0 and b[1] == fd.steps_of(fd.RECALL_WINDOW_MS)]
            ff = torch.cat([b[0] for b in blocks]) + torch.cat([b[1] * e66.FAC + b[2] - b[3] for b in blocks]) - CAP["study"].theta.float()[None, :]
            mem = CAP["mem"]
            S = mem.S
            conn = (S > 0).float()
            stored = (mem.stored > 0).float()
            W0 = CAP["W0"].float()
            thorny = CAP["study"].thorny.bool()
            W0m = torch.zeros_like(W0)
            for a_ in (True, False):
                for b_ in (True, False):
                    rows, cols = (thorny == a_), (thorny == b_)
                    W0m[rows.nonzero().flatten().unsqueeze(1), cols.nonzero().flatten().unsqueeze(0)] = W0[rows][:, cols].mean()
            ty, src, T = torch.tensor(out["types"]), torch.tensor(out["paired"]), torch.tensor(out["T"])
            has = src >= 0
            gen = torch.Generator().manual_seed(72 + i)
            for nm, p, f in SETS:
                if p is None:
                    W = CAP["W"].float()
                    P = (mem.ca3.W > 0).float()
                else:
                    P = rebuild(stored, conn, p, f, gen)
                    W = (W0 + (P * S) * ((r47.OVER["rec_ltp"] - 1.0) * fd.REC_BASE)).fill_diagonal_(0.0)
                Wl = W - W0
                inpat = (stored.T @ stored > 0).float() * conn
                pot_share = ((P > 0).float() * inpat).sum().item() / max(inpat.sum().item(), 1)
                for sp in SPREADS:
                    Wx = W0m + sp * (W0 - W0m) + Wl
                    a = top(ff, 68)
                    for _ in range(e66.ROUNDS):
                        a = top(ff + a @ Wx, 68)
                    own = torch.full((len(ty),), -1.0)
                    own[has] = (a[has] * stored[src[has]]).sum(1) / stored[src[has]].sum(1)
                    d = acc[(nm, sp)]
                    d["lure"] += own[(ty == 1) & (T >= 0.5) & (T < 0.6)].tolist()
                    d["stand"] += own[(ty == 1) & (T >= 0.76) & (T < 0.84)].tolist()
                    d["exact"] += own[ty == 0].tolist()
                    d["foil"] += ((a[ty == 2] @ stored.T) / stored.sum(1)[None, :]).max(1).values.tolist()
                    d["pot"].append(pot_share)
            print(cond, "list", i, flush=True)
        mean = lambda x: round(sum(x) / max(len(x), 1), 3)
        rows = []
        for nm, p, f in SETS:
            for sp in SPREADS:
                d = {k: mean(v) for k, v in acc[(nm, sp)].items()}
                rows.append({"set": nm, "p": p, "f": f, "spread": sp, **d})
                print(cond, "{:36s} spread {:.2f} | pattern pairs potentiated {:.2f} | lure 0.5-0.6 {:.2f} | repeat 0.76-0.84 {:.2f} | exact {:.2f} | foil {:.2f}".format(
                    nm, sp, d["pot"], d["lure"], d["stand"], d["exact"], d["foil"]), flush=True)
        res[cond] = rows
    (r37.RESULTS / "e72_binding.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
