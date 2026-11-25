"""E41 arithmetic on saved lists: does the DG patient's error depend on the assumed decision rule?

E40's rule lets familiarity call an item old only when the retrieval-strength readout B passes
the "new" threshold (gated). Here a second rule, either route: an item is old if B passes the
"old" threshold or its familiarity passes its own criterion, whatever B is; "similar" if B passes
only the "new" threshold. Both rules have their thresholds and criterion set on intact background
lists (foils old 2.6%, repeats old 0.812 overall), so nothing is fitted to lures or lesions. Lesion
arms keep the intact thresholds. E38's evaluation lists, B logged per item.

    python -I scripts/e41_rule.py

Writes results/e41_rule.json.
"""

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e37_score as s37  # noqa: E402
import e38_score as s38  # noqa: E402
import e40_score as s40  # noqa: E402

RES = s37.RES
arr, fam, rates, avg = s37.arr, s37.fam, s37.rates, s37.avg


def either_thresholds(rb, tb, Tb, mTb, rng):
    """Criterion c so 2.6% of background foils are old (B alone calls almost no foil old), then the
    'old' threshold on B so 0.812 of background repeats are old overall."""
    tn = float(np.quantile(rb[tb == 2], s37.P_NEW_FOIL))
    Fb = fam(tb, Tb, mTb, rng)
    f, r = tb == 2, tb == 0
    tos_all = np.quantile(rb[r], np.linspace(0, 1, 401))
    best = None
    for to in tos_all[::4]:
        cs = np.linspace(-1, 5, 601)
        v = np.array([np.mean((rb[f] > to) | (Fb[f] > c)) for c in cs])
        c = float(cs[int(np.argmin(np.abs(v - s37.FOIL_OLD)))])
        hit = np.mean((rb[r] > to) | (Fb[r] > c))
        if best is None or abs(hit - s37.P_OLD_REP) < best[0]:
            best = (abs(hit - s37.P_OLD_REP), float(to), c)
    return best[1], tn, best[2]


def main():
    out = {}
    for cond in s38.CONDS:
        u = cond.split("_")[0]
        bg = json.loads((RES / "e37_background_{}_T0.41.json".format(u)).read_text())["lists"]
        ev = json.loads((RES / "e38_evaluation_{}.json".format(cond)).read_text())["lists"]
        tb, Tb = arr(bg, lambda x: x["types"]), arr(bg, lambda x: x["T"])
        te, Te, be = arr(ev, lambda x: x["types"]), arr(ev, lambda x: x["T"]), arr(ev, lambda x: x["bins"])
        meanT, mTb = float(np.nanmean(Te[te == 1])), float(np.nanmean(Tb[tb == 1]))
        rb = s40.B(bg, "intact")
        rng = np.random.default_rng(3)
        draws = []
        for _ in range(s37.DRAWS):
            to, tn, c = either_thresholds(rb, tb, Tb, mTb, rng)
            Fe = fam(te, Te, meanT, rng)
            row = {}
            for arm in s40.ARMS:
                re_ = s40.B(ev, arm)
                old = (re_ > to) | (Fe > c)
                row[arm] = rates(old, re_ > tn, te, be)
            draws.append(row)
        out[cond] = {arm: avg([d[arm] for d in draws]) for arm in s40.ARMS}
        print(cond, "either-route rule")
        for arm, g in out[cond].items():
            print("  {:12s} REC {:.3f} repeat old {:.2f} lure {:.2f}/{:.2f}/{:.2f} foil old {:.3f}; lures old over similar {:.2f}".format(
                arm, g["rec"], g["repeat"][0], *g["lure"], g["foil"][0], g["lure"][0] / max(1e-9, g["lure"][1])))
    (RES / "e41_rule.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
