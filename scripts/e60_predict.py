"""E60 predictions from saved lists (results/e52_*.json): repeats shown with 0.8 of their code kept.

A repeat that keeps 0.8 of its code is, to the circuit, a lure with keep 0.8.
Saved lures with keep in [0.76, 0.84] stand for such repeats. Criteria as in
E52 (n from background foils; s the support level 0.584 of background repeats
exceed; c = 0.904), with the stand-in repeats in place of exact copies.

    python -I scripts/e60_predict.py
"""
import json
from pathlib import Path
from statistics import NormalDist, mean

N = NormalDist()
RES = Path(__file__).resolve().parents[1] / "results"
C, A_REPEAT, LO, HI = 0.904, 0.584, 0.76, 0.84


def items(d, arm):
    return [{"t": t, "T": L["T"][i], "sup": L[arm]["support"][i], "B": L[arm]["best_overlap"][i]}
            for L in d["lists"] for i, t in enumerate(L["types"])]


def score(xs, n, s, mu):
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


out = {}
for cond in ("u0.07_T0.68", "u0.19_T0.68"):
    bg = {a: items(json.loads((RES / "e52_background_{}.json".format(cond)).read_text()), a) for a in ("intact", "no_dg")}
    ev = {a: items(json.loads((RES / "e52_evaluation_{}.json".format(cond)).read_text()), a) for a in ("intact", "no_dg")}
    like = lambda xs: [x for x in xs if x["t"] == 1 and LO <= x["T"] <= HI]
    fo = sorted(x["B"] for x in bg["intact"] if x["t"] == 2)
    n = fo[int(len(fo) * (1 - 0.142 / 0.962))]
    pool = sorted(x["sup"] for x in like(bg["intact"]) + like(ev["intact"]))
    s = pool[int(len(pool) * (1 - A_REPEAT))]
    mT = mean(x["T"] for x in ev["intact"] if x["t"] == 1)
    r = {"stand_in_repeats": len(like(ev["intact"])), "criteria": {"n": round(n, 4), "s": round(s, 4)},
         "support_mean": {"stand_in_repeats": round(mean(x["sup"] for x in like(ev["intact"])), 4),
                          "all_lures": round(mean(x["sup"] for x in ev["intact"] if x["t"] == 1), 4),
                          "exact_repeats": round(mean(x["sup"] for x in ev["intact"] if x["t"] == 0), 4)},
         "share_above_s": {"stand_in_repeats": round(mean(x["sup"] > s for x in like(ev["intact"])), 3),
                           "all_lures": round(mean(x["sup"] > s for x in ev["intact"] if x["t"] == 1), 3),
                           "foils": round(mean(x["sup"] > s for x in ev["intact"] if x["t"] == 2), 3)}}
    for arm in ("intact", "no_dg"):
        r[arm] = {"repeat": score(like(ev[arm]), n, s, lambda x: 1.42),
                  "lure": score([x for x in ev[arm] if x["t"] == 1], n, s, lambda x: 0.68 * x["T"] / mT),
                  "foil": score([x for x in ev[arm] if x["t"] == 2], n, s, lambda x: 0.0)}
    out[cond] = r
    print(cond, json.dumps(r))
(RES / "e60_predict.json").write_text(json.dumps(out, indent=1))
