"""E52 scoring (docs/e52_protocol.md): criteria from background lists, answers on evaluation lists."""
import json
import sys
from pathlib import Path
from statistics import NormalDist

N = NormalDist()
RES = Path(__file__).resolve().parents[1] / "results"
PEOPLE = {"repeat": (0.812, 0.117, 0.041), "lure": (0.403, 0.476, 0.083), "foil": (0.026, 0.116, 0.820)}
BIN_OLD = [0.66, 0.52, 0.38, 0.30, 0.18]
C = 0.904
A_REPEAT = 0.584


def items(d, arm):
    it = []
    for L in d["lists"]:
        for i, t in enumerate(L["types"]):
            it.append({"t": t, "bin": L["bins"][i], "T": L["T"][i] if isinstance(L["T"], list) else L["T"],
                       "sup": L[arm]["support"][i], "B": L[arm]["best_overlap"][i]})
    return it


def m(x):
    return sum(x) / max(len(x), 1)


out = {}
CONDS = sys.argv[2:] or ["u0.07_T0.68", "u0.19_T0.68"]
NAME = sys.argv[1] if len(sys.argv) > 1 else "e52_scores"
for cond in CONDS:
    bg = items(json.loads((RES / "e52_background_{}.json".format(cond)).read_text()), "intact")
    fo = sorted(x["B"] for x in bg if x["t"] == 2)
    n = fo[int(len(fo) * (1 - 0.142 / 0.962))]
    rs = sorted(x["sup"] for x in bg if x["t"] == 0)
    s = rs[int(len(rs) * (1 - A_REPEAT))]
    mT = m([x["T"] for x in bg if x["t"] == 1])
    ev = json.loads((RES / "e52_evaluation_{}.json".format(cond)).read_text())
    out[cond] = {"criteria": {"n": n, "s": s, "c": C, "mean_keep": mT}, "lists": len(ev["lists"])}
    print(cond, "lists", len(ev["lists"]), "criteria n {:.3f} s {:.3f} c {:.3f} mean keep {:.3f}".format(n, s, C, mT))
    rules = {"proportional": lambda x: 0.68 * x["T"] / mT, "line": lambda x: max(0.0, 2.31 * (x["T"] - 0.38))}
    for arm in ("intact", "no_dg"):
        it = items(ev, arm)
        for rn, lure_mu in rules.items():
            mus = {0: lambda x: 1.42, 1: lure_mu, 2: lambda x: 0.0}

            def score(xs, mu):
                o = si = nw = 0.0
                for x in xs:
                    if x["B"] <= n:
                        nw += 1
                        continue
                    p = 1.0 if x["sup"] > s else 1 - N.cdf(C - mu(x))
                    o += p
                    si += 1 - p
                return [round(o / len(xs), 3), round(si / len(xs), 3), round(nw / len(xs), 3)]

            r = {nm: score([x for x in it if x["t"] == t], mus[t]) for t, nm in ((0, "repeat"), (1, "lure"), (2, "foil"))}
            lures = [x for x in it if x["t"] == 1]
            r["bins_old"] = [score([x for x in lures if int(x["bin"]) == b], lure_mu)[0] for b in range(1, 6)]
            r["bin_keep"] = [round(m([x["T"] for x in lures if int(x["bin"]) == b]), 3) for b in range(1, 6)]
            out[cond].setdefault(arm, {})[rn] = r
            print("  {:7s} {:12s} repeat {} lure {} foil {} | lure old by bin {} (people {})".format(
                arm, rn, r["repeat"], r["lure"], r["foil"], r["bins_old"], BIN_OLD))
print("people (old/similar/new):", PEOPLE)
(RES / (NAME + ".json")).write_text(json.dumps(out, indent=1))
