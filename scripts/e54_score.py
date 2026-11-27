"""E54 scoring (docs/e54_protocol.md): half-DG lists under the intact model's criteria and under their own."""
import json
from pathlib import Path
from statistics import NormalDist

N = NormalDist()
RES = Path(__file__).resolve().parents[1] / "results"
C, A_REPEAT = 0.904, 0.584
MU = {0: 1.42, 2: 0.0}


def items(d):
    return [{"t": t, "T": L["T"][i] if isinstance(L["T"], list) else L["T"], "sup": L["intact"]["support"][i],
             "B": L["intact"]["best_overlap"][i], "f": L["intact"]["f"][i]}
            for L in d["lists"] for i, t in enumerate(L["types"])]


def m(x):
    return sum(x) / max(len(x), 1)


def score(xs, n, s, mT):
    o = si = nw = 0.0
    for x in xs:
        if x["B"] <= n:
            nw += 1
            continue
        mu = MU[x["t"]] if x["t"] != 1 else 0.68 * x["T"] / mT
        p = 1.0 if x["sup"] > s else 1 - N.cdf(C - mu)
        o += p
        si += 1 - p
    return [round(o / len(xs), 3), round(si / len(xs), 3), round(nw / len(xs), 3)]


out = {}
e52 = json.loads((RES / "e52_scores.json").read_text())
for cond in ("u0.07_T0.68", "u0.19_T0.68"):
    bgd = json.loads((RES / "e54_background_{}.json".format(cond)).read_text())
    evd = json.loads((RES / "e54_evaluation_{}.json".format(cond)).read_text())
    bg, ev = items(bgd), items(evd)
    fo = sorted(x["B"] for x in bg if x["t"] == 2)
    rs = sorted(x["sup"] for x in bg if x["t"] == 0)
    own = {"n": fo[int(len(fo) * (1 - 0.142 / 0.962))], "s": rs[int(len(rs) * (1 - A_REPEAT))],
           "mean_keep": m([x["T"] for x in bg if x["t"] == 1])}
    r = {"lists": len(evd["lists"]), "dg": {k: round(m([L["dg"][k] for L in evd["lists"]]), 1) for k in ("alive", "active_study", "active_test")},
         "f": {nm: round(m([x["f"] for x in ev if x["t"] == t]), 3) for t, nm in ((0, "repeat"), (1, "lure"))},
         "support": {nm: round(m([x["sup"] for x in ev if x["t"] == t]), 3) for t, nm in ((0, "repeat"), (1, "lure"), (2, "foil"))}}
    for label, cr in (("intact_criteria", e52[cond]["criteria"]), ("own_criteria", own)):
        r[label] = {"criteria": {k: round(cr[k], 4) for k in ("n", "s")}}
        for t, nm in ((0, "repeat"), (1, "lure"), (2, "foil")):
            r[label][nm] = score([x for x in ev if x["t"] == t], cr["n"], cr["s"], cr["mean_keep"])
    out[cond] = r
    print(cond, json.dumps(r))
(RES / "e54_scores.json").write_text(json.dumps(out, indent=1))
