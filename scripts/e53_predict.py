"""E53 arithmetic before the run: predicted answers at lure keep 0.59 from E47's saved lists.

E47's lists hold CA3's overlap B but not the support signal. From E49 and E52: with the DG, support
passes s for 0.584 of repeats (by construction) and under 0.02 of lures and foils; without the DG it
passes for nearly every recalled item. So here: intact, DG agrees for 0.584 of repeats and no lure
or foil; no DG, agrees for every recalled item. n from E47's background foils (T0.59).
"""
import json
from pathlib import Path
from statistics import NormalDist

N = NormalDist()
RES = Path(__file__).resolve().parents[1] / "results"
C, A = 0.904, 0.584


def m(x):
    return sum(x) / max(len(x), 1)


out = {}
for cond in ("u0.07_T0.59", "u0.19_T0.59"):
    u = cond.split("_")[0]
    bg = json.loads((RES / "e47_background_{}_T0.59.json".format(u)).read_text())["lists"]
    fo = sorted(L["ca3"]["intact"]["best_overlap"][i] for L in bg for i, t in enumerate(L["types"]) if t == 2)
    n = fo[int(len(fo) * (1 - 0.142 / 0.962))]
    ev = json.loads((RES / "e47_evaluation_{}.json".format(cond)).read_text())["lists"]
    mT = m([(L["T"][i] if isinstance(L["T"], list) else L["T"]) for L in ev for i, t in enumerate(L["types"]) if t == 1])
    out[cond] = {"n": n, "mean_keep": mT}
    print(cond, "n {:.3f} mean keep {:.3f}".format(n, mT))
    for arm in ("intact", "no_dg"):
        r = {}
        for t, nm in ((0, "repeat"), (1, "lure"), (2, "foil")):
            o = si = nw = k = 0.0
            for L in ev:
                for i, ty in enumerate(L["types"]):
                    if ty != t:
                        continue
                    k += 1
                    if L["ca3"][arm]["best_overlap"][i] <= n:
                        nw += 1
                        continue
                    T = L["T"][i] if isinstance(L["T"], list) else L["T"]
                    mu = (1.42, 0.68 * T / mT, 0.0)[t]
                    agree = 1.0 if arm == "no_dg" else (A if t == 0 else 0.0)
                    p = agree + (1 - agree) * (1 - N.cdf(C - mu))
                    o += p
                    si += 1 - p
            r[nm] = [round(o / k, 3), round(si / k, 3), round(nw / k, 3)]
        out[cond][arm] = r
        print("  ", arm, r)
(RES / "e53_predict.json").write_text(json.dumps(out, indent=1))
