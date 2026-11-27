"""E63 range test on paper: an associative loop inside the dentate gyrus (granule cells, mossy cells, granule cells).

Four intact lists per overlap level supply granule cell drive at study and test
and the stored DG patterns (the 600 most driven cells per studied picture). The
loop is reduced to its effect on granule cells: a cell that belongs to stored
pattern j receives w x max(0, m_j - b) x (spread of drive across cells), where
m_j is the share of pattern j's cells firing now and b a threshold (mossy cells
that need enough active inputs, or inhibition they drive). Five rounds, the 600
most driven cells firing each round. Reported: the share of the source's
granule cells firing at the end, by how much of the source's entorhinal code
the test item keeps (0.76 to 0.84 stands for a varying repeat). Target from
results/e62.md: repeat 0.73 to 0.84, lure (0.6 to 0.7) at most 0.36.

    python -I scripts/e63_dg_loop.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e61_dg_learning as e61  # noqa: E402

e56 = e61.e56
torch, fd, pr, sc, ci, inp, qk, r47, r37 = e56.torch, e56.fd, e56.pr, e56.sc, e56.ci, e56.inp, e56.qk, e56.r47, e56.r37
GOT, top = e56.GOT, e56.top
BINS = [(0.0, 0.5), (0.5, 0.6), (0.6, 0.7), (0.7, 0.76), (0.76, 0.84), (0.84, 0.92), (0.92, 1.01)]
WS = [1.0, 2.0, 4.0, 8.0, 16.0]
BS = [0.0, 0.2, 0.4, 0.5]
A, LISTS, ROUNDS = 600, 4, 5


def main():
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e56.install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    res = {}
    for cond in ("u0.07_T0.68", "u0.19_T0.68"):
        keys = [(w, b) for b in BS for w in WS]
        acc = {k: {bn: [] for bn in BINS} for k in keys}
        ex = {k: {"foil": [], "other": [], "start": {bn: [] for bn in BINS}} for k in keys}
        gz = json.loads(r47.gpath(cond.split("_")[0][1:]).read_text())
        for i in range(LISTS):
            GOT.clear()
            with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
                s.update(r47.OVER)
                g = sc.gains_for(name, base)
                g["dg"]["gain"] = gz["dg"]["gain"]
                for key in (name, ci.NAME, fd.gain_name(name)):
                    g["ca3"][key] = {"gain": gz["study"]["gain"]}
                for key in (name, ci.NAME, fd.recall_name(name)):
                    g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
                out = pr.e34.one_list(cond, "background", 0, i, cfg, g, name, inp.mst_pairs())
            ty, src, T = torch.tensor(out["types"]), torch.tensor(out["paired"]), torch.tensor(out["T"])
            ds, dt = GOT["drive_study"], GOT["drive_test"]
            S = top(ds, A)
            sd = ds.std(dim=1).mean()
            lure, foil = ty == 1, ty == 2
            T0 = top(dt, A)
            for (w, b) in keys:
                Tt = T0
                for _ in range(ROUNDS):
                    m = (Tt @ S.T) / A
                    Tt = top(dt + w * sd * ((m - b).clamp_min(0) @ S), A)
                dg = (Tt[lure] * S[src[lure]]).sum(1) / A
                for bn in BINS:
                    sel = (T[lure] >= bn[0]) & (T[lure] < bn[1])
                    acc[(w, b)][bn] += dg[sel].tolist()
                ex[(w, b)]["foil"] += ((Tt[foil] @ S.T) / A).max(1).values.tolist()
                o = (Tt[lure] @ S.T) / A
                o[torch.arange(int(lure.sum())), src[lure]] = 0
                ex[(w, b)]["other"] += o.max(1).values.tolist()
            print(cond, "list", i, flush=True)
        mean = lambda x: round(sum(x) / max(len(x), 1), 3)
        rows = []
        for (w, b) in keys:
            vals = {"{}-{}".format(*bn): mean(acc[(w, b)][bn]) for bn in BINS}
            row = {"w": w, "b": b, "by_keep": vals, "foil_best": mean(ex[(w, b)]["foil"]), "lure_best_other": mean(ex[(w, b)]["other"])}
            row["fits"] = bool(vals["0.76-0.84"] >= 0.73 and vals["0.6-0.7"] <= 0.36)
            rows.append(row)
            print(cond, "b", b, "w", w, "|", " ".join("{}: {:.2f}".format(k, v) for k, v in vals.items()),
                  "| foil {:.2f} other {:.2f}".format(row["foil_best"], row["lure_best_other"]), "FITS" if row["fits"] else "", flush=True)
        res[cond] = rows
    (r37.RESULTS / "e63_dg_loop.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
