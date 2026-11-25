"""E38 prediction, before any run: lure answers at the graded recorded ends of mean lure
keep (0.59, 0.68; Jannuzi and colleagues 2026 via results/e25.md), from E37's saved lists.

Per unrelated overlap: the share of lures whose hippocampal signal passes the "new"
threshold is tabulated against keep (both E37 keep conditions pooled, flat beyond the last
filled step). Lures at mean keep T have keep T x (1 + 0.197 z), capped at 0.99. A lure is
called old if it passes and its familiarity N(0.68 x keep / T, 1) exceeds the criterion of
e38_solve step 1. Hippocampal "old" answers to lures are not included, so "old" is a lower
bound where keep nears 1.

    python -I scripts/e38_predict.py

Writes results/e38_predict.json.
"""

import json
import sys
from pathlib import Path
from statistics import NormalDist

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e38_solve as sv  # noqa: E402

RES = sv.RES
ND = NormalDist()
REL_SD = 0.062 / 0.315
EDGES = [0.0, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.7, 0.8]


def main():
    crit = json.loads((RES / "e38_solve.json").read_text())["step1"]
    z = np.array([ND.inv_cdf((i + 0.5) / 2000) for i in range(2000)])
    out = {}
    for u in ("0.07", "0.19"):
        R, TY, TT = [], [], []
        for T in ("0.41", "0.29"):
            r, t, k, _ = sv.load("evaluation", "u{}_T{}".format(u, T))
            R.append(r); TY.append(t); TT.append(k)
        R, TY, TT = np.concatenate(R), np.concatenate(TY), np.concatenate(TT)
        rb, tb, _, _ = sv.load("background", "u{}_T0.41".format(u))
        tn = float(np.quantile(rb[tb == 2], sv.P_NEW_FOIL))
        tab = []
        for lo, hi in zip(EDGES[:-1], EDGES[1:]):
            m = (TY == 1) & (TT >= lo) & (TT < hi)
            if m.sum() >= 30:
                tab.append([float(TT[m].mean()), float(np.mean(R[m] > tn)), float(np.median(R[m])), int(m.sum())])
        print("u {}: keep, passes 'new' threshold, signal median, n".format(u))
        for row in tab:
            print("   {:.2f}  {:.2f}  {:.2f}  {}".format(*row))
        c = crit["u{}_T0.41".format(u)]["criterion"]
        out[u] = {"by_keep": tab, "criterion": c, "predicted": {}}
        for T in (0.29, 0.41, 0.59, 0.68):
            k = np.clip(T * (1 + REL_SD * z), 0.0, 0.99)
            g = np.interp(k, [r[0] for r in tab], [r[1] for r in tab])
            pf = np.array([1 - ND.cdf(c - sv.Z_LURE * x / T) for x in k])
            old, new = float(np.mean(g * pf)), float(np.mean(1 - g))
            out[u]["predicted"][str(T)] = {"old": old, "similar": 1 - old - new, "new": new,
                                           "share_keep_above_0.9": float(np.mean(k > 0.9))}
            print("   mean keep {:.2f}: lures old {:.2f} similar {:.2f} new {:.2f}; keep above 0.9: {:.3f}".format(
                T, old, 1 - old - new, new, float(np.mean(k > 0.9))))
    (RES / "e38_predict.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
