"""E64 range test on paper: potentiation at the dentate gyrus's entorhinal synapses with depression of the inputs that were silent.

As scripts/e61_dg_learning.py, with one change. A granule cell that fired for
a studied picture strengthens its synapses from that picture's active
entorhinal units and weakens its synapses from the units that were silent
(heterosynaptic depression). At test its drive changes by
p x (match - k x mismatch) x the spread of drive across cells, where match is
the share of the studied code's active units that the test code has and
mismatch is the test code's other active units as a share of the same count.
k = 0 is E61's rule. The 600 most driven cells fire; one pass, no loop.
Target (results/e62.md): repeat stand-in (keeps 0.76 to 0.84) 0.73 to 0.84 of
its source's granule cells, lure (0.6 to 0.7) no higher than without learning.

    python -I scripts/e64_dg_ltp_ltd.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e61_dg_learning as e61  # noqa: E402

e56 = e61.e56
torch, fd, pr, sc, ci, inp, qk, r47, r37 = e56.torch, e56.fd, e56.pr, e56.sc, e56.ci, e56.inp, e56.qk, e56.r47, e56.r37
GOT, top, LAST = e56.GOT, e56.top, e61.LAST
BINS = [(0.0, 0.5), (0.5, 0.6), (0.6, 0.7), (0.7, 0.76), (0.76, 0.84), (0.84, 0.92), (0.92, 1.01)]
PS = [1.0, 2.0, 4.0, 8.0, 16.0]
KS = [0.0, 0.25, 0.5, 1.0, 2.0]
A, LISTS = 600, 4


def main():
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e56.install()
    e61.install_inputs()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    res = {}
    for cond in ("u0.07_T0.68", "u0.19_T0.68"):
        keys = [(p, k) for k in KS for p in PS]
        acc = {key: {bn: {"dg": [], "g": []} for bn in BINS} for key in keys}
        ex = {key: {"foil": [], "other": [], "exact": [], "exact_g": []} for key in keys}
        info = {}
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
            S = top(ds, A)
            st, te = (L.study > 0).float(), (L.test > 0).float()
            n_st = st.sum(1)[None, :]
            match = (te @ st.T) / n_st
            mism = (te.sum(1)[:, None] - te @ st.T) / n_st
            sd = ds.std(dim=1).mean()
            cs = top(GOT["mossy"].drive(S) * GOT["thorny"][None], GOT["k"])
            lure, foil, rep = ty == 1, ty == 2, ty == 0
            li = torch.arange(int(lure.sum()))
            info = {"match_lure_mean": match[lure][li, src[lure]].mean().item(), "match_unrelated_mean": match[foil].mean().item()}
            for (p, k) in keys:
                Tt = top(dt + p * sd * ((match - k * mism) @ S), A)
                ct = top(GOT["mossy"].drive(Tt) * GOT["thorny"][None], GOT["k"])
                dg = (Tt[lure] * S[src[lure]]).sum(1) / A
                gg = (ct[lure] * cs[src[lure]]).sum(1) / GOT["k"]
                for bn in BINS:
                    sel = (T[lure] >= bn[0]) & (T[lure] < bn[1])
                    acc[(p, k)][bn]["dg"] += dg[sel].tolist()
                    acc[(p, k)][bn]["g"] += gg[sel].tolist()
                ex[(p, k)]["foil"] += ((Tt[foil] @ S.T) / A).max(1).values.tolist()
                o = (Tt[lure] @ S.T) / A
                o[li, src[lure]] = 0
                ex[(p, k)]["other"] += o.max(1).values.tolist()
                ex[(p, k)]["exact"] += ((Tt[rep] * S[src[rep]]).sum(1) / A).tolist()
                ex[(p, k)]["exact_g"] += ((ct[rep] * cs[src[rep]]).sum(1) / GOT["k"]).tolist()
            print(cond, "list", i, info, flush=True)
        mean = lambda x: round(sum(x) / max(len(x), 1), 3)
        rows = []
        for (p, k) in keys:
            row = {"p": p, "k": k,
                   "dg": {"{}-{}".format(*bn): mean(acc[(p, k)][bn]["dg"]) for bn in BINS},
                   "g": {"{}-{}".format(*bn): mean(acc[(p, k)][bn]["g"]) for bn in BINS},
                   **{kk: mean(v) for kk, v in ex[(p, k)].items()}}
            rows.append(row)
            print(cond, "k", k, "p", p, "| dg lure {:.2f} rep {:.2f} | g lure {:.2f} rep {:.2f} | exact dg {:.2f} g {:.2f} | foil {:.2f} other {:.2f}".format(
                row["dg"]["0.6-0.7"], row["dg"]["0.76-0.84"], row["g"]["0.6-0.7"], row["g"]["0.76-0.84"],
                row["exact"], row["exact_g"], row["foil"], row["other"]), flush=True)
        res[cond] = {"info": info, "rows": rows}
    (r37.RESULTS / "e64_dg_ltp_ltd.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
