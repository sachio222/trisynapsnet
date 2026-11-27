"""E62 chain arithmetic on saved lists (results/e52_*.json): how far apart a varying repeat and a lure must be in the DG support signal.

People's answers under the two-question rule need about 0.58 of repeats and at
most about 0.03 of lures above the support criterion. Stand-in repeats are
saved lures that keep 0.76 to 0.84 of their source's code. The signal above the
level of new pictures goes with the square of f, the share of an item's
selected CA3 cells that lie in its source's stored pattern.

    python -I scripts/e62_needed_gap.py
"""
import json
import math
from pathlib import Path
from statistics import mean

RES = Path(__file__).resolve().parents[1] / "results"
out = {}


def pct(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(len(xs) * p))]


for cond in ("u0.07_T0.68", "u0.19_T0.68"):
    its = []
    for split in ("background", "evaluation"):
        d = json.loads((RES / "e52_{}_{}.json".format(split, cond)).read_text())
        its += [(t, L["T"][i], L["intact"]["support"][i]) for L in d["lists"] for i, t in enumerate(L["types"])]
    foil = mean(x[2] for x in its if x[0] == 2)
    lures = [x[2] for x in its if x[0] == 1]
    typical = [x[2] for x in its if x[0] == 1 and 0.6 <= x[1] < 0.7]
    rep = [x[2] for x in its if x[0] == 1 and 0.76 <= x[1] <= 0.84]
    exact = [x[2] for x in its if x[0] == 0]
    r = {"new_picture_level": round(foil, 4)}
    for lim in (0.03, 0.10):
        need = pct(lures, 1 - lim)
        have = pct(rep, 1 - 0.584)
        k = (need - foil) / (have - foil)
        r["lures_above_at_most_{}".format(lim)] = {
            "criterion_needed": round(need, 4), "repeat_level_now": round(have, 4),
            "factor_on_signal_above_new": round(k, 2), "factor_on_f": round(math.sqrt(k), 2)}
    r["means"] = {"lure_keep_0.6_0.7": round(mean(typical), 4), "repeat_stand_in": round(mean(rep), 4), "exact_copy": round(mean(exact), 4)}
    r["f_from_signal"] = {k: round(math.sqrt(max(v - foil, 0) / 0.37), 3) for k, v in r["means"].items()}
    out[cond] = r
    print(cond, json.dumps(r))
(RES / "e62_needed_gap.json").write_text(json.dumps(out, indent=1))
