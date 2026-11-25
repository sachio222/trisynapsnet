"""E40 scores (docs/e40_protocol.md): E38's lists scored with the retrieval-strength readout B
(largest overlap of CA3's final state with any stored pattern) in place of R1. Lesion arms at
intact thresholds and criterion.

    python -I scripts/e40_score.py

Writes results/e40_scores.json.
"""

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e37_score as s37  # noqa: E402
import e38_score as s38  # noqa: E402

RES = s37.RES
ARMS = ("intact", "no_dg", "no_recurrent")
arr, fam, rates, avg, crit = s37.arr, s37.fam, s37.rates, s37.avg, s37.crit


def B(lists, arm):
    return arr(lists, lambda x: [0.0 if v != v else v for v in x["ca3"][arm]["best_overlap"]])


def score(cond):
    u = cond.split("_")[0]
    bg = json.loads((RES / "e37_background_{}_T0.41.json".format(u)).read_text())["lists"]
    ev = json.loads((RES / "e38_evaluation_{}.json".format(cond)).read_text())["lists"]
    tb, Tb = arr(bg, lambda x: x["types"]), arr(bg, lambda x: x["T"])
    te, Te, be = arr(ev, lambda x: x["types"]), arr(ev, lambda x: x["T"]), arr(ev, lambda x: x["bins"])
    meanT, mTb = float(np.nanmean(Te[te == 1])), float(np.nanmean(Tb[tb == 1]))
    rb = B(bg, "intact")
    to, tn = s38.thresholds(rb, tb, Tb, mTb)
    out = {"lists": len(ev), "thresholds": {"old": to, "new": tn,
           "hippocampus_alone_repeat_old": float(np.mean(rb[tb == 0] > to))}, "arms": {}}
    for arm in ARMS:
        re_ = B(ev, arm)
        hip = rates(re_ > to, re_ > tn, te, be)
        rng = np.random.default_rng(0)
        gs = []
        for _ in range(s37.DRAWS):
            Fb, Fe = fam(tb, Tb, mTb, rng), fam(te, Te, meanT, rng)
            c = crit(rb, tb, Fb, to, tn)
            gs.append(rates((re_ > to) | ((Fe > c) & (re_ > tn)), re_ > tn, te, be))
        out["arms"][arm] = {"hippocampus": hip, "gated": avg(gs),
                            "B_median": {n: float(np.median(re_[te == t])) for t, n in ((0, "repeat"), (1, "lure"), (2, "foil"))}}
    return out


def main():
    res = {"people": s37.PEOPLE, "conditions": {}}
    print("people: REC 0.786 LDI 0.360 lure old/sim/new 0.40/0.48/0.08; bins", s37.PEOPLE["bin_not_old"])
    for cond in s38.CONDS:
        o = score(cond)
        res["conditions"][cond] = o
        print("{}: thresholds new {:.3f} old {:.3f}; hippocampus alone calls {:.2f} of background repeats old".format(
            cond, o["thresholds"]["new"], o["thresholds"]["old"], o["thresholds"]["hippocampus_alone_repeat_old"]))
        for arm, r in o["arms"].items():
            h, g = r["hippocampus"], r["gated"]
            print("  {:12s} B median rep/lure/foil {:.2f}/{:.2f}/{:.2f} | alone: lure {:.2f}/{:.2f}/{:.2f} | gated: REC {:.3f} "
                  "LDI {:.3f} repeat old {:.2f} lure {:.2f}/{:.2f}/{:.2f} foil old {:.3f} new {:.2f}".format(
                      arm, *r["B_median"].values(), *h["lure"], g["rec"], g["ldi"], g["repeat"][0], *g["lure"],
                      g["foil"][0], g["foil"][2]))
        print("  intact bins 1 - p(old|lure):", [round(v, 2) for v in o["arms"]["intact"]["gated"]["bin_not_old"]])
    (RES / "e40_scores.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
