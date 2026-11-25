"""E31 ROC shapes under each combination rule (docs/e31_protocol.md, addition of 2026-11-24).

The familiarity criterion (or D's old criterion for a1 and a2) is swept over 41 background-foil
quantiles with every other criterion fixed; each step gives p(old) for repeats, lures and foils
on the ten evaluation seeds.

    python scripts/e31_roc.py --e30 ../trisynapsnet-e30     # results/e31_roc.json, results/e31_roc.md
"""

import argparse
import importlib.util
import json
from pathlib import Path
from statistics import NormalDist

import numpy as np

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e31", REPO / "scripts" / "e31_rules.py")
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)
N01 = NormalDist()
RULES = ("a1", "B", "b", "A")
STEPS = np.linspace(0, 1, 41)
MID = "f0.09_w{}_s0.24_T0.41"


def zslope(x, y):
    pts = [(N01.inv_cdf(a), N01.inv_cdf(b)) for a, b in zip(x, y) if 0.01 <= a <= 0.99 and 0.01 <= b <= 0.99]
    if len(pts) < 3:
        return None
    zx, zy = np.array(pts).T
    return float(np.polyfit(zx, zy, 1)[0])


def auc(x, y):
    o = np.argsort(x)
    x, y = np.concatenate([[0], np.asarray(x)[o], [1]]), np.concatenate([[0], np.asarray(y)[o], [1]])
    return float(np.trapz(y, x))


def roc(bg, ev, key, r, rule):
    types = np.concatenate([v["types"] for v in bg.values()])
    hf = np.concatenate([v["h"] for v in bg.values()])[types == E.FOIL]
    ff = np.concatenate([np.array(v["f"][key][r], dtype=np.float64) for v in bg.values()])[types == E.FOIL]
    c = E.criteria(bg, key, r)
    Df = (hf - c["z_h"][0]) / c["z_h"][1] + (ff - c["z_f"][0]) / c["z_f"][1]
    pts = {"foil": [], "repeat": [], "lure": []}
    for p in STEPS:
        for name in pts:
            pts[name].append([])
        for e in ev.values():
            R = E.respond(e["h"])
            f = e["f"][key][r]
            if rule == "a1":
                D = (e["h"] - c["z_h"][0]) / c["z_h"][1] + (f - c["z_f"][0]) / c["z_f"][1]
                crit = {"old": E.threshold_for(Df, p) if p > 0 else (np.inf, 0.0), "new": c["D"]["new"]}
                P = E.summed("a1", D, e["h"], crit)
            else:
                thr = E.threshold_for(ff, p) if p > 0 else (np.inf, 0.0)
                P = E.combine(rule, R, E.p_above(f, thr))
            for name, t in (("foil", E.FOIL), ("repeat", E.REPEAT), ("lure", E.LURE)):
                pts[name][-1].append(P[e["types"] == t, 0].mean())
    m = {k: [float(np.mean(v)) for v in pts[k]] for k in pts}
    out = {"points": m}
    for a, b in (("repeat", "foil"), ("lure", "foil"), ("repeat", "lure")):
        out[a + "-" + b] = {"auc": auc(m[b], m[a]), "intercept": m[a][0], "fa_at_intercept": m[b][0],
                            "zslope": zslope(m[b], m[a])}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--e30", required=True)
    a = ap.parse_args()
    e30 = Path(a.e30).resolve()
    bg, ev = E.background(e30), E.evaluation(e30)
    res = {}
    for n in ("low", "high"):
        for w in ("a", "b"):
            key = "{}_{}".format(n, MID.format(w))
            for r in E.READOUTS:
                for rule in RULES:
                    res["{} {} {}".format(key, r, rule)] = roc(bg, ev, key, r, rule)
                    x = res["{} {} {}".format(key, r, rule)]["repeat-foil"]
                    print(key, r, rule, {k: (None if v is None else round(v, 3)) for k, v in x.items()}, flush=True)
    (E.RESULTS / "e31_roc.json").write_text(json.dumps(res))
    L = ["# E31 ROC shapes by combination rule", "",
         "Built by `scripts/e31_roc.py`. Setting: f 9%, response share 0.24, lure transfer 0.41. The familiarity "
         "criterion (D's old criterion for a1) swept over 41 background-foil quantiles; ten evaluation seeds. "
         "Intercept: p(old) of the first item type when familiarity passes nothing (p(old | foil) then shown in "
         "brackets). zROC slope over points with both rates in 0.01 to 0.99; blank where fewer than three.", "",
         "| Noise end, window | Readout | Rule | repeats-foils AUC | intercept | zROC slope | lures-foils AUC | "
         "intercept | zROC slope | repeats-lures AUC | zROC slope |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    f = lambda v: "" if v is None else "{:.2f}".format(v)  # noqa: E731
    for k, v in res.items():
        key, r, rule = k.split()
        n, w = key.split("_")[0], "200 ms" if "_wa_" in key else "2 s"
        rf, lf, rl = v["repeat-foil"], v["lure-foil"], v["repeat-lure"]
        L.append("| {} | {} | {} | {:.3f} | {:.3f} ({:.3f}) | {} | {:.3f} | {:.3f} | {} | {:.3f} | {} |".format(
            n.capitalize() + ", " + w, r.upper(), "A = c" if rule == "A" else rule, rf["auc"], rf["intercept"],
            rf["fa_at_intercept"], f(rf["zslope"]), lf["auc"], lf["intercept"], f(lf["zslope"]), rl["auc"],
            f(rl["zslope"])))
    (E.RESULTS / "e31_roc.md").write_text("\n".join(L) + "\n")
    print("wrote results/e31_roc.md")


if __name__ == "__main__":
    main()
