"""E61 chain arithmetic: can learning at the dentate gyrus's input synapses steady a repeat and still separate a lure?

Intact lists supply each granule cell's drive at study and test, the
entorhinal codes and the mossy wiring. Learning rule tried on paper: every
granule cell that fired for a studied picture strengthens its synapses from
that picture's active entorhinal units, so at test its drive rises by
p x (overlap of the test code with the studied code, as a share of the studied
code's own) x the spread of drive across cells. The DG pattern is the 600 most
driven cells. Reported by how much of its source's code a lure keeps (a lure
that keeps about 0.8 stands for a varying repeat): the share of the source's DG
cells that fire again, and g, the share of the source's selected CA3 cells that
the test item also selects. No CA3 dynamics.

    python -I scripts/e61_dg_learning.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e56_sparsity as e56  # noqa: E402

torch, fd, pr, sc, ci, inp, qk, r47, r37 = e56.torch, e56.fd, e56.pr, e56.sc, e56.ci, e56.inp, e56.qk, e56.r47, e56.r37
GOT, top = e56.GOT, e56.top
BINS = [(0.0, 0.5), (0.5, 0.6), (0.6, 0.7), (0.7, 0.76), (0.76, 0.84), (0.84, 0.92), (0.92, 1.01)]
PS = [0.0, 1.0, 2.0, 4.0, 8.0, 16.0]
A = 600
LISTS = 4
LAST = {}


def install_inputs():
    init0 = inp.ListInputs.__init__

    def init(self, *a, **k):
        init0(self, *a, **k)
        LAST["inputs"] = self

    inp.ListInputs.__init__ = init


def main():
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e56.install()
    install_inputs()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    res = {}
    for cond in ("u0.07_T0.68", "u0.19_T0.68"):
        acc = {p: {b: {"dg": [], "g": []} for b in BINS} for p in PS}
        extra = {p: {"foil_dg": [], "other_dg": [], "exact_dg": [], "exact_g": []} for p in PS}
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
            L = LAST["inputs"]
            ty, src, T = torch.tensor(out["types"]), torch.tensor(out["paired"]), torch.tensor(out["T"])
            ds, dt = GOT["drive_study"], GOT["drive_test"]
            assert dt.shape[0] == L.test.shape[0] and ds.shape[0] == L.study.shape[0]
            S = top(ds, A)
            st, te = (L.study > 0).float(), (L.test > 0).float()
            ov = (te @ st.T) / st.sum(1)[None, :]          # share of each studied code's active units in the test code
            sd = ds.std(dim=1).mean()
            cs = top(GOT["mossy"].drive(S) * GOT["thorny"][None], GOT["k"])
            lure, foil, rep = ty == 1, ty == 2, ty == 0
            for p in PS:
                Tt = top(dt + p * sd * (ov @ S), A)
                ct = top(GOT["mossy"].drive(Tt) * GOT["thorny"][None], GOT["k"])
                dg = (Tt[lure] * S[src[lure]]).sum(1) / A
                gg = (ct[lure] * cs[src[lure]]).sum(1) / GOT["k"]
                for b in BINS:
                    m = (T[lure] >= b[0]) & (T[lure] < b[1])
                    acc[p][b]["dg"] += dg[m].tolist()
                    acc[p][b]["g"] += gg[m].tolist()
                extra[p]["foil_dg"] += ((Tt[foil] @ S.T) / A).max(1).values.tolist()
                allov = (Tt[lure] @ S.T) / A
                allov[torch.arange(int(lure.sum())), src[lure]] = 0
                extra[p]["other_dg"] += allov.max(1).values.tolist()
                extra[p]["exact_dg"] += ((Tt[rep] * S[src[rep]]).sum(1) / A).tolist()
                extra[p]["exact_g"] += ((ct[rep] * cs[src[rep]]).sum(1) / GOT["k"]).tolist()
            print(cond, "list", i, flush=True)
        mean = lambda x: round(sum(x) / max(len(x), 1), 3)
        rows = []
        for p in PS:
            row = {"p": p, "bins": [{"keep": list(b), "n": len(acc[p][b]["dg"]), "dg": mean(acc[p][b]["dg"]), "g": mean(acc[p][b]["g"])} for b in BINS],
                   **{k: mean(v) for k, v in extra[p].items()}}
            rows.append(row)
            print(cond, "p", p, "| by keep (dg, g):", " ".join("{}-{}: {:.2f},{:.2f}".format(b["keep"][0], b["keep"][1], b["dg"], b["g"]) for b in row["bins"]),
                  "| exact {:.2f},{:.2f} foil best dg {:.2f} lure's best other dg {:.2f}".format(row["exact_dg"], row["exact_g"], row["foil_dg"], row["other_dg"]), flush=True)
        res[cond] = rows
    (r37.RESULTS / "e61_dg_learning.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
