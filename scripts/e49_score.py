"""E49 scoring: support by item type, separation of repeats from lures, and lures by similarity bin."""
import json
import sys
from pathlib import Path

RES = Path(__file__).resolve().parents[1] / "results"


def q(x, p):
    x = sorted(x)
    return x[min(len(x) - 1, int(p * len(x)))]


def m(x):
    return sum(x) / max(len(x), 1)


out = {}
for c in ("u0.07_T0.68", "u0.19_T0.68"):
    d = json.loads((RES / "e49_support_{}.json".format(c)).read_text())
    out[c] = {}
    for arm in ("intact", "no_dg"):
        by = {0: [], 1: [], 2: []}
        f = {0: [], 1: []}
        bins = {}
        for L in d["lists"]:
            for i, t in enumerate(L["types"]):
                by[t].append(L[arm]["support"][i])
                if t < 2:
                    f[t].append(L[arm]["f"][i])
                if t == 1:
                    bins.setdefault(L["bins"][i], []).append(L[arm]["support"][i])
        cut = q(by[0], 0.05)
        cut50 = q(by[0], 0.188)
        r = {"repeat": m(by[0]), "lure": m(by[1]), "foil": m(by[2]), "f_repeat": m(f[0]), "f_lure": m(f[1]),
             "repeat_p05": cut, "lures_above_repeat_p05": m([x > cut for x in by[1]]),
             "foils_above_repeat_p05": m([x > cut for x in by[2]]),
             "cut_keeping_0.812_repeats": cut50, "lures_above_that": m([x > cut50 for x in by[1]]),
             "lure_to_repeat": m(by[1]) / m(by[0]),
             "lure_bins": {str(k): m(v) for k, v in sorted(bins.items())}, "n": [len(by[0]), len(by[1]), len(by[2])]}
        out[c][arm] = r
        print(c, arm, json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items() if k != "lure_bins"}))
        print("   lure bins", {k: round(v, 3) for k, v in r["lure_bins"].items()})
(RES / "e49_scores.json").write_text(json.dumps(out, indent=1))
