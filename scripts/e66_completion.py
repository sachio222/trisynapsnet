"""E66 range test on paper: what CA3 completion needs, from the model's own recall inputs and weights.

Two intact lists per overlap level. The recall inputs of each test item
(perforant input, mossy excitation at recall, mossy feedforward inhibition) and
the recurrent weights W are taken from the model's own recall call. Static
competition stands in for the dynamics: the k cells with the most drive
(feedforward minus rheobase, plus u x recurrent input from the active cells)
fire, for 8 rounds. u is a firing cell's output (rate x 54.4 ms; about 1 at
20 Hz). The learned part of W (potentiated over unpotentiated) is scaled by m.
Reported: the share of the source's stored pattern active at the end, by how
much of the source's code the item keeps (0.76 to 0.84 stands for a varying
repeat), exact copies, and foils' best overlap with any stored pattern.
Target: repeat stand-ins 0.8 or more (CA3 overlap 0.81 on a second visit,
docs/sources/one_shot_completion.md), lures at 0.6 to 0.7 no higher than with
no recurrent input.

    python -I scripts/e66_completion.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e49_support as e49  # noqa: E402

r47, r37 = e49.r47, e49.r37
inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
BINS = [(0.0, 0.5), (0.5, 0.6), (0.6, 0.7), (0.7, 0.76), (0.76, 0.84), (0.84, 0.92), (0.92, 1.01)]
US = [0.0, 0.5, 1.0, 2.0, 4.0]
MS = [1.0, 2.0, 4.0]
KS = [68, 34]
ROUNDS, LISTS = 8, 2
FAC = (1.0 + 2.57 + 3.12) / 3.0   # mean mossy facilitation over a burst (ledger 4.5)
CAP = {}


def install():
    rec0, dyn0 = pr.ci._recall, ci._step

    def recall(mem, codes, condition, study, a_, W, block=128, pp_codes=None):
        if a_ == "intact":
            s = fd.SETTINGS[condition]
            CAP.update(mem=mem, study=study, W=W, blocks=[], live=True,
                       W0=fd.recurrent_weights(torch.zeros_like(mem.ca3.W), mem.S, s["naive"], s["rec_ltp"]))
        out = rec0(mem, codes, condition, study, a_, W, block=block, pp_codes=pp_codes)
        CAP["live"] = False
        return out

    def step_dynamics(state, ext, rec, fire, n_steps, mossy=None, facilitation=None, ffi=None, ffi_from=1,
                      ffi_until=None, step0=0, count_from=0, mossy_single=None):
        if CAP.get("live"):
            z = torch.zeros_like(ext)
            CAP["blocks"].append((step0, n_steps, ext.float(), z if mossy is None else mossy.float(), z if mossy_single is None else mossy_single.float(),
                                  z if ffi is None else ffi.float()))
        return dyn0(state, ext, rec, fire, n_steps, mossy=mossy, facilitation=facilitation, ffi=ffi, ffi_from=ffi_from,
                    ffi_until=ffi_until, step0=step0, count_from=count_from, mossy_single=mossy_single)

    pr.ci._recall, ci._step = recall, step_dynamics


def top(x, k):
    return torch.zeros_like(x).scatter_(1, x.topk(k, dim=1).indices, 1.0)


def main():
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    res = {}
    for cond in ("u0.07_T0.68", "u0.19_T0.68"):
        keys = [(k, u, m) for k in KS for m in MS for u in US]
        acc = {key: {b: [] for b in BINS} for key in keys}
        ex = {key: {"exact": [], "foil": []} for key in keys}
        gz = json.loads(r47.gpath(cond.split("_")[0][1:]).read_text())
        for i in range(LISTS):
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
            ext = torch.cat([b[0] for b in blocks])
            mo = torch.cat([b[1] * FAC + b[2] - b[3] for b in blocks])
            theta = CAP["study"].theta.float()
            ff = ext + mo - theta[None, :]
            W, W0 = CAP["W"].float(), CAP["W0"].float()
            stored = (CAP["mem"].stored > 0).float()
            ty, src, T = torch.tensor(out["types"]), torch.tensor(out["paired"]), torch.tensor(out["T"])
            assert ff.shape[0] == len(ty), (ff.shape, len(ty))
            has = src >= 0
            for (k, u, m) in keys:
                Wm = W0 + m * (W - W0)
                a = top(ff, k)
                for _ in range(ROUNDS):
                    a = top(ff + u * (a @ Wm), k)
                own = torch.full((len(ty),), -1.0)
                own[has] = (a[has] * stored[src[has]]).sum(1) / stored[src[has]].sum(1)
                lure, rep, foil = ty == 1, ty == 0, ty == 2
                for b in BINS:
                    sel = lure & (T >= b[0]) & (T < b[1])
                    acc[(k, u, m)][b] += own[sel].tolist()
                ex[(k, u, m)]["exact"] += own[rep].tolist()
                ex[(k, u, m)]["foil"] += ((a[foil] @ stored.T) / stored.sum(1)[None, :]).max(1).values.tolist()
            print(cond, "list", i, "items", len(ty), flush=True)
        mean = lambda x: round(sum(x) / max(len(x), 1), 3)
        rows = []
        for key in keys:
            k, u, m = key
            v = {"{}-{}".format(*b): mean(acc[key][b]) for b in BINS}
            row = {"k": k, "u": u, "m": m, "by_keep": v, "exact": mean(ex[key]["exact"]), "foil_best": mean(ex[key]["foil"])}
            rows.append(row)
            print(cond, "k {:2d} m {:.0f} u {:.1f} | lure 0.6-0.7 {:.2f} | 0.7-0.76 {:.2f} | repeat 0.76-0.84 {:.2f} | 0.84-0.92 {:.2f} | exact {:.2f} | foil best {:.2f}".format(
                k, m, u, v["0.6-0.7"], v["0.7-0.76"], v["0.76-0.84"], v["0.84-0.92"], row["exact"], row["foil_best"]), flush=True)
        res[cond] = rows
    (r37.RESULTS / "e66_completion.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
