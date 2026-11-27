"""E50 arithmetic (no model run): can familiarity supply the lures called "old" and their gradient
across similarity bins, when the DG signal of E49 says "different" for nearly every lure?

Rule (E48): recalled if B > n; a recalled item is "old" if support > s (DG agrees) or familiarity
F > c, else "similar"; not recalled is "new". F: foils N(0,1), repeats N(1.42,1), lures
N(0.68 x keep / mean keep, 1). Uses the 8 E49 lists (support, B) and E47's keep per item.
Part 1 solves n, s, c from people's totals. Part 2 scores bins. Part 3 solves what each bin needs.
"""
import json
import math
import sys
from pathlib import Path

RES = Path(__file__).resolve().parents[1] / "results"
PEOPLE = {"repeat": (0.812, 0.117, 0.041), "lure": (0.403, 0.476, 0.083), "foil": (0.026, 0.116, 0.820)}
BIN_OLD = [0.66, 0.52, 0.38, 0.30, 0.18]


def Phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def Pinv(p):
    lo, hi = -8.0, 8.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if Phi(mid) < p else (lo, mid)
    return lo


def m(x):
    return sum(x) / max(len(x), 1)


out = {}
for c_ in ("u0.07_T0.68", "u0.19_T0.68"):
    d = json.loads((RES / "e49_support_{}.json".format(c_)).read_text())
    e = {(L["seed"], L["list"]): L for L in json.loads((RES / "e47_evaluation_{}.json".format(c_)).read_text())["lists"]}
    for arm in ("intact", "no_dg"):
        it = []
        for L in d["lists"]:
            T = e[(300, L["list"])]["T"]
            for i, t in enumerate(L["types"]):
                it.append({"t": t, "bin": L["bins"][i], "T": T[i] if isinstance(T, list) else T,
                           "sup": L[arm]["support"][i], "B": L[arm]["best_overlap"][i], "f": L[arm]["f"][i]})
        lures = [x for x in it if x["t"] == 1]
        mT = m([x["T"] for x in lures])
        if arm == "intact":
            # criteria from people's totals, intact arm only
            fo = sorted(x["B"] for x in it if x["t"] == 2)
            n = fo[int(len(fo) * (1 - 0.142 / 0.962))]          # foils recalled = old + similar
            c = Pinv(1 - 0.026 / 0.142)                          # recalled foils old by familiarity alone
            pr_ = 1 - Phi(c - 1.42)
            aR = (0.812 / 0.929 - pr_) / (1 - pr_)               # DG agreement repeats need
            rs = sorted(x["sup"] for x in it if x["t"] == 0)
            s = rs[int(len(rs) * (1 - max(aR, 0)))]
            crit = {"n": n, "c": c, "aR_needed": aR, "s": s}

        def score(xs, mu):
            o = si = nw = 0.0
            for x in xs:
                if x["B"] <= n:
                    nw += 1
                    continue
                p = 1.0 if x["sup"] > s else 1 - Phi(c - mu(x))
                o += p
                si += 1 - p
            k = len(xs)
            return [round(o / k, 3), round(si / k, 3), round(nw / k, 3)]

        mus = {0: lambda x: 1.42, 1: lambda x: 0.68 * x["T"] / mT, 2: lambda x: 0.0}
        r = {"criteria": crit, "mean_keep": mT}
        for t, nm in ((0, "repeat"), (1, "lure"), (2, "foil")):
            r[nm] = score([x for x in it if x["t"] == t], mus[t])
        r["bins"] = {}
        for b in sorted({x["bin"] for x in lures}):
            xs = [x for x in lures if x["bin"] == b]
            rec = m([x["B"] > n for x in xs])
            agree = m([x["sup"] > s for x in xs if x["B"] > n])
            need = BIN_OLD[int(b) - 1] if 1 <= int(b) <= 5 else None
            # familiarity mean this bin would need, given its recall and DG agreement
            pf = None if need is None or rec == 0 or agree >= 1 else (need / rec - agree) / (1 - agree)
            mu_need = None if pf is None or not 0 < pf < 1 else c + Pinv(pf)
            r["bins"][str(b)] = {"keep": round(m([x["T"] for x in xs]), 3), "f": round(m([x["f"] for x in xs]), 3),
                                 "recalled": round(rec, 3), "dg_agrees": round(agree, 3),
                                 "old_model": score(xs, mus[1])[0], "old_people": need,
                                 "mu_model": round(0.68 * m([x["T"] for x in xs]) / mT, 2),
                                 "mu_needed": None if mu_need is None else round(mu_need, 2)}
        out.setdefault(c_, {})[arm] = r
        print(c_, arm, "criteria", {k: round(v, 3) for k, v in crit.items()}, "mean keep", round(mT, 3))
        for nm in ("repeat", "lure", "foil"):
            print("   {:6s} old/similar/new model {}  people {}".format(nm, r[nm], PEOPLE[nm]))
        for b, v in r["bins"].items():
            print("   bin", b, v)
(RES / "e50_chain.json").write_text(json.dumps(out, indent=1))
