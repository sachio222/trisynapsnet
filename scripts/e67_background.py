"""E67 arithmetic on saved lists: repeats and lures under background input, with the lure keep in its recorded units.

The recorded lure keep (Jannuzi and colleagues 2026, graded IT measure, 0.59 and
0.68) is (r_lure - r_unrelated) / (r_repeat - r_unrelated): a lure's similarity
as a share of a REPEAT's (results/e25.md, line 71). The model shows repeats as
exact copies (keep 1) and gives lures that share in absolute terms. With
background input on every presentation a repeat keeps R of its studied code and
a lure keeps T x R, which is what the recorded measure implies.

To the circuit an item that keeps k of its source's code is the same whatever it
is called, so saved lures resampled by keep stand for both (E52 background and
evaluation lists, the S52 model): repeats at keep R x (1 + 0.197 z), lures at
T x R, foils as saved. Criteria as in E52: n from background foils, s where
0.584 of background repeats pass, c = 0.904; familiarity repeats 1.42, lures
0.68 x T / mean T (patients' strengths). R is run across 0.5 to 1.0; recorded
entorhinal repeat reliability is 0.67 (five-run averages) to about 0.8 (day
averages), and 0.18 to 0.40 run to run (docs/sources/repeat_reliability.md, B).

    python -I scripts/e67_background.py
"""
import bisect
import json
import random
from pathlib import Path
from statistics import NormalDist, mean

N = NormalDist()
RES = Path(__file__).resolve().parents[1] / "results"
C, A_REP, REL = 0.904, 0.584, 0.197
PEOPLE = {"repeat": (0.812, 0.117, 0.041), "lure": (0.403, 0.476, 0.083), "foil": (0.026, 0.116, 0.820)}
RS = [0.5, 0.6, 0.67, 0.7, 0.8, 0.9, 1.0]


def items(cond, split):
    d = json.loads((RES / "e52_{}_{}.json".format(split, cond)).read_text())
    return [{"t": t, "T": L["T"][i], "bin": L["bins"][i], "sup": L["intact"]["support"][i], "B": L["intact"]["best_overlap"][i],
             "sup0": L["no_dg"]["support"][i], "B0": L["no_dg"]["best_overlap"][i]} for L in d["lists"] for i, t in enumerate(L["types"])]


def main():
    rng = random.Random(67)
    out = {}
    for cond in ("u0.07_T0.68", "u0.19_T0.68", "u0.07_T0.59", "u0.19_T0.59"):
        bg, ev = items(cond, "background"), items(cond, "evaluation")
        pool = sorted([x for x in bg + ev if x["t"] == 1] + [dict(x, T=1.0) for x in bg + ev if x["t"] == 0], key=lambda x: x["T"])
        keys = [x["T"] for x in pool]

        def draw(k):
            k = min(1.0, max(0.0, k))
            if k >= 0.999:
                cand = [x for x in pool if x["T"] >= 0.999]
                return rng.choice(cand)
            lo, hi = bisect.bisect_left(keys, k - 0.015), bisect.bisect_right(keys, k + 0.015)
            while hi - lo < 20:
                lo, hi = max(0, lo - 5), min(len(pool), hi + 5)
            return pool[rng.randrange(lo, hi)]

        fo = sorted(x["B"] for x in bg if x["t"] == 2)
        n = fo[int(len(fo) * (1 - 0.142 / 0.962))]
        mT = mean(x["T"] for x in ev if x["t"] == 1)
        res = {"n": round(n, 4)}
        for R in RS:
            def rep_k():
                return 1.0 if R >= 1.0 else min(0.99, R * (1 + REL * N.inv_cdf(rng.random())))
            bg_rep = [draw(rep_k()) for x in bg if x["t"] == 0]
            rs = sorted(x["sup"] for x in bg_rep)
            s = rs[int(len(rs) * (1 - A_REP))]
            ev_rep = [draw(rep_k()) for x in ev if x["t"] == 0]
            ev_lure = [(draw(x["T"] * R), x["T"], x["bin"]) for x in ev if x["t"] == 1]
            ev_foil = [x for x in ev if x["t"] == 2]

            def ans(xs, mu, sk="sup", bk="B"):
                o = si = nw = 0.0
                for x, m in xs:
                    if x[bk] <= n:
                        nw += 1
                        continue
                    p = 1.0 if x[sk] > s else 1 - N.cdf(C - m)
                    o += p
                    si += 1 - p
                k = max(len(xs), 1)
                return [round(o / k, 3), round(si / k, 3), round(nw / k, 3)]
            r = {"s": round(s, 4),
                 "repeat": ans([(x, 1.42) for x in ev_rep], None),
                 "lure": ans([(x, 0.68 * T / mT) for x, T, b in ev_lure], None),
                 "foil": ans([(x, 0.0) for x in ev_foil], None),
                 "bins_old": [ans([(x, 0.68 * T / mT) for x, T, b in ev_lure if int(b) == bb], None)[0] for bb in range(1, 6)],
                 "no_dg": {"repeat": ans([(x, 1.42) for x in ev_rep], None, "sup0", "B0"),
                           "lure": ans([(x, 0.68 * T / mT) for x, T, b in ev_lure], None, "sup0", "B0")}}
            res["R{}".format(R)] = r
            print(cond, "R {:.2f} | repeat {} lure {} foil {} | lure old by bin {} | no DG lure {}".format(
                R, r["repeat"], r["lure"], r["foil"], r["bins_old"], r["no_dg"]["lure"]), flush=True)
        out[cond] = res
    print("people", PEOPLE, "bins 0.66 0.52 0.38 0.30 0.18")
    (RES / "e67_background.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
