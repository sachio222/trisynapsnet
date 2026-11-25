"""E36 step 3 arithmetic: the hippocampus's lure answers if lures arrive with the spread of
keep fractions recorded in IT, not the spread E34 borrowed from ResNet-50.

E34 gave each lure the keep of one MST pair in ResNet-50 layer4, (overlap - foil median) /
(1 - foil median), floored at 0 and scaled to the condition's mean; 27% to 30% of lures
arrive with keep below 0.10, as unrelated as a foil. In recorded IT (Jannuzi and colleagues
2026, E25; binary T over a Poisson repeat, 150 to 500 ms) the thirds of pairs sorted by
CORnet similarity keep, least / all / most similar: monkey 1 0.240 / 0.290 / 0.342,
monkey 2 0.274 / 0.315 / 0.409. For a normal spread the outer thirds' means sit 1.09 sd
from the mean, so sd = (most - least) / 2.18: 0.047 and 0.062, or 0.16 and 0.20 of the
mean. Sorting by a model's similarity, not the neurons' own, mixes the thirds, so this sd
is a lower bound; 2 and 3 times it are carried as wider ends.

Method: E34's evaluation lures give R1 against each lure's input keep; for a recorded-like
keep distribution N(mean T, sd), each drawn lure takes the R1 of an E34 lure of nearest
keep (resampling 20,000 draws, seed 0), and answers use E34's thresholds. Repeats and foils
are unchanged.

Writes results/e36_spread.json.
"""

import json
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
RES = REPO / "results"
OUT = RES / "e36_spread.json"
CONDS = ("u0.07_T0.29", "u0.07_T0.41", "u0.19_T0.29", "u0.19_T0.41")
P_OLD_REP, P_NEW_FOIL = 0.812, 0.820
PEOPLE = {"rec": 0.786, "ldi": 0.360, "lure_old": 0.403, "lure_similar": 0.476, "lure_new": 0.083,
          "foil_similar": 0.116}
REL_SD = {"recorded_m1": 0.047 / 0.290, "recorded_m2": 0.062 / 0.315}


def load(split, cond):
    d = json.loads((RES / "e34_{}_{}.json".format(split, cond)).read_text())
    r1, ty, T = [], [], []
    for x in d["lists"]:
        r1 += x["r1"]["intact"]
        ty += x["types"]
        T += x["T"]
    return np.array(r1), np.array(ty), np.array(T, dtype=float)


def ans(r, to, tn):
    old = float(np.mean(r > to))
    new = float(np.mean(r <= tn))
    return {"old": old, "similar": 1 - old - new, "new": new}


def main():
    rng = np.random.default_rng(0)
    res = {"people": PEOPLE, "rel_sd": REL_SD, "conditions": {}}
    for cond in CONDS:
        r1b, tyb, _ = load("background", cond)
        r1e, tye, Te = load("evaluation", cond)
        to = float(np.quantile(r1b[tyb == 0], 1 - P_OLD_REP))
        tn = float(np.quantile(r1b[tyb == 2], P_NEW_FOIL))
        L = tye == 1
        lt, lr = Te[L], r1e[L]
        order = np.argsort(lt)
        lt, lr = lt[order], lr[order]
        meanT = float(lt.mean())
        foil_sim = float(np.mean((r1e[tye == 2] > tn) & (r1e[tye == 2] <= to)))
        foil_old = float(np.mean(r1e[tye == 2] > to))
        rep_old = float(np.mean(r1e[tye == 0] > to))
        out = {"mean_T": meanT, "share_T_below_0.10_E34": float(np.mean(lt < 0.10)),
               "E34": ans(lr, to, tn), "foil_similar": foil_sim, "rec": rep_old - foil_old, "spreads": {}}
        # answers by keep band, for the record
        bands = [0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.7, 1.01]
        out["by_band"] = {"{}-{}".format(a, b): dict(n=int(np.sum((lt >= a) & (lt < b))),
                                                    **ans(lr[(lt >= a) & (lt < b)], to, tn))
                          for a, b in zip(bands[:-1], bands[1:]) if np.sum((lt >= a) & (lt < b)) > 20}
        for name, rel in list(REL_SD.items()) + [("x2_m2", 2 * REL_SD["recorded_m2"]),
                                                 ("x3_m2", 3 * REL_SD["recorded_m2"])]:
            draw = np.clip(rng.normal(meanT, rel * meanT, 20000), 0, 1)
            idx = np.clip(np.searchsorted(lt, draw), 0, len(lt) - 1)
            # nearest neighbour, ties broken at random among E34 lures within 0.01 of the draw
            pick = []
            for d0, i in zip(draw, idx):
                lo, hi = np.searchsorted(lt, d0 - 0.01), np.searchsorted(lt, d0 + 0.01)
                pick.append(rng.integers(lo, hi) if hi > lo else i)
            a = ans(lr[np.array(pick)], to, tn)
            a["ldi"] = a["similar"] - foil_sim
            out["spreads"][name] = {"rel_sd": rel, **a}
        res["conditions"][cond] = out
    OUT.write_text(json.dumps(res, indent=1))
    for c, o in res["conditions"].items():
        e = o["E34"]
        print(c, "mean T {:.2f}; E34 lures below 0.10: {:.2f}; E34 lure o/s/n {:.2f}/{:.2f}/{:.2f}; REC {:.3f}".format(
            o["mean_T"], o["share_T_below_0.10_E34"], e["old"], e["similar"], e["new"], o["rec"]))
        print("   by keep band:", {k: (v["n"], round(v["new"], 2)) for k, v in o["by_band"].items()})
        for n, s in o["spreads"].items():
            print("   {:12s} sd/mean {:.2f}: lure o/s/n {:.2f}/{:.2f}/{:.2f}  LDI {:.3f}".format(
                n, s["rel_sd"], s["old"], s["similar"], s["new"], s["ldi"]))
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
