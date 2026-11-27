"""E68 range test on paper (F2): the mossy drive at recall from x 0.2 (in use; a drug-induced cut, ledger 4.12) to x 1.

Same captured recall inputs and static competition as scripts/e66_completion.py
(k 68, recurrent output u 0 and 1, learned part x 1), with the captured mossy
excitation and its feedforward inhibition multiplied by f / 0.2. Reported by how
much of the source's code an item keeps, as in E66.

    python -I scripts/e68_mossy_recall.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e66_completion as e66  # noqa: E402

torch, fd, pr, sc, ci, inp, qk, r47, r37 = e66.torch, e66.fd, e66.pr, e66.sc, e66.ci, e66.inp, e66.qk, e66.r47, e66.r37
CAP, top, BINS = e66.CAP, e66.top, e66.BINS
FS = [0.2, 0.4, 0.6, 0.8, 1.0]
US = [0.0, 1.0]


def main():
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e66.install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    res = {}
    for cond in ("u0.07_T0.68", "u0.19_T0.68"):
        acc = {(f, u): {b: [] for b in BINS} for f in FS for u in US}
        ex = {(f, u): {"exact": [], "foil": []} for f in FS for u in US}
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
            ext = torch.cat([b[0] for b in blocks])
            mo = torch.cat([b[1] * e66.FAC + b[2] - b[3] for b in blocks])
            theta = CAP["study"].theta.float()[None, :]
            W = CAP["W"].float()
            stored = (CAP["mem"].stored > 0).float()
            ty, src, T = torch.tensor(out["types"]), torch.tensor(out["paired"]), torch.tensor(out["T"])
            has = src >= 0
            for f in FS:
                ff = ext + mo * (f / 0.2) - theta
                for u in US:
                    a = top(ff, 68)
                    for _ in range(e66.ROUNDS):
                        a = top(ff + u * (a @ W), 68)
                    own = torch.full((len(ty),), -1.0)
                    own[has] = (a[has] * stored[src[has]]).sum(1) / stored[src[has]].sum(1)
                    for b in BINS:
                        acc[(f, u)][b] += own[(ty == 1) & (T >= b[0]) & (T < b[1])].tolist()
                    ex[(f, u)]["exact"] += own[ty == 0].tolist()
                    ex[(f, u)]["foil"] += ((a[ty == 2] @ stored.T) / stored.sum(1)[None, :]).max(1).values.tolist()
            print(cond, "list", i, flush=True)
        mean = lambda x: round(sum(x) / max(len(x), 1), 3)
        rows = []
        for f in FS:
            for u in US:
                v = {"{}-{}".format(*b): mean(acc[(f, u)][b]) for b in BINS}
                row = {"f": f, "u": u, "by_keep": v, "exact": mean(ex[(f, u)]["exact"]), "foil_best": mean(ex[(f, u)]["foil"])}
                rows.append(row)
                print(cond, "mossy at recall x{:.1f} u {:.0f} | keep 0.5-0.6 {:.2f} | 0.6-0.7 {:.2f} | 0.76-0.84 {:.2f} | exact {:.2f} | foil best {:.2f}".format(
                    f, u, v["0.5-0.6"], v["0.6-0.7"], v["0.76-0.84"], row["exact"], row["foil_best"]), flush=True)
        res[cond] = rows
    (r37.RESULTS / "e68_mossy_recall.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
