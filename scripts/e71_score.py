"""E71 scoring (docs/e71_protocol.md): E52's rule and criteria, on background-input lists."""
import json
from pathlib import Path
from statistics import NormalDist

N = NormalDist()
RES = Path(__file__).resolve().parents[1] / "results"
C, A_REP = 0.904, 0.584
RUNS = [("u0.07_T0.68", 0.8), ("u0.07_T0.68", 0.67), ("u0.19_T0.68", 0.8), ("u0.19_T0.68", 0.67)]


def items(d, arm):
    return [{"t": t, "bin": L["bins"][i], "T": L["T"][i], "sup": L[arm]["support"][i], "B": L[arm]["best_overlap"][i]}
            for L in d["lists"] for i, t in enumerate(L["types"])]


out = {}
for cond, r in RUNS:
    fb, fe = RES / "e71_background_{}_R{}.json".format(cond, r), RES / "e71_evaluation_{}_R{}.json".format(cond, r)
    if not (fb.is_file() and fe.is_file()):
        continue
    bg = items(json.loads(fb.read_text()), "intact")
    fo = sorted(x["B"] for x in bg if x["t"] == 2)
    n = fo[int(len(fo) * (1 - 0.142 / 0.962))]
    rs = sorted(x["sup"] for x in bg if x["t"] == 0)
    s = rs[int(len(rs) * (1 - A_REP))]
    ev = json.loads(fe.read_text())
    mT = sum(x["T"] for x in items(ev, "intact") if x["t"] == 1) / max(1, sum(1 for x in items(ev, "intact") if x["t"] == 1))
    res = {"lists": len(ev["lists"]), "criteria": {"n": round(n, 4), "s": round(s, 4)}}
    for arm in ("intact", "no_dg"):
        it = items(ev, arm)

        def score(xs, mu):
            o = si = nw = 0.0
            for x in xs:
                if x["B"] <= n:
                    nw += 1
                    continue
                p = 1.0 if x["sup"] > s else 1 - N.cdf(C - mu(x))
                o += p
                si += 1 - p
            k = max(len(xs), 1)
            return [round(o / k, 3), round(si / k, 3), round(nw / k, 3)]
        mus = {0: lambda x: 1.42, 1: lambda x: 0.68 * x["T"] / mT, 2: lambda x: 0.0}
        res[arm] = {nm: score([x for x in it if x["t"] == t], mus[t]) for t, nm in ((0, "repeat"), (1, "lure"), (2, "foil"))}
        res[arm]["bins_old"] = [score([x for x in it if x["t"] == 1 and int(x["bin"]) == b], mus[1])[0] for b in range(1, 6)]
    out["{}_R{}".format(cond, r)] = res
    print(cond, "R", r, json.dumps(res))
(RES / "e71_scores.json").write_text(json.dumps(out, indent=1))
