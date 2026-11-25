"""E38 arithmetic, before any run: what would the inputs and criteria have to be for the
model to give people's REC (0.786) and people's lure answers by similarity bin
(1 - p(old | lure) 0.34, 0.48, 0.62, 0.70, 0.82; Stark and colleagues 2013)?

Uses E37's saved lists only (results/e37_*_u0.07_T*.json, intact arm). No model is run.

Step 1  Criterion: E37 set the hippocampal "old" threshold so the hippocampus alone calls
        0.812 of repeats old, then let familiarity add more. Here the threshold is set so
        the whole rule calls 0.812 of background repeats old. Everything else as E37.
Step 2  The hippocampal signal against a lure's keep fraction T: share passing the "new"
        threshold and the "old" threshold, in T steps, pooled over both T conditions.
Step 3  Per bin: the familiarity mean a lure needs for people's p(old), given the share
        that passes the "new" threshold at the bin's keep; and the keep that mean implies
        under E37's rule (mean = 0.68 x keep / mean keep).
Step 4  The same if the hippocampus must supply the old answers: share of a bin's lures
        whose signal must pass the "old" threshold with familiarity at its E37 value.

    python -I scripts/e38_solve.py

Writes results/e38_solve.json.
"""

import json
from pathlib import Path
from statistics import NormalDist

import numpy as np

REPO = Path(__file__).resolve().parents[1]
RES = REPO / "results"
ND = NormalDist()
P_OLD_REP, P_NEW_FOIL, FOIL_OLD = 0.812, 0.820, 0.026
Z_REP, Z_LURE = 1.42, 0.68
PEOPLE_BIN_OLD = [0.66, 0.52, 0.38, 0.30, 0.18]
DRAWS = 20


def load(split, cond):
    ls = json.loads((RES / "e37_{}_{}.json".format(split, cond)).read_text())["lists"]
    cat = lambda f: np.array(sum([list(f(x)) for x in ls], []), dtype=float)
    return (cat(lambda x: x["r1"]["intact"]), cat(lambda x: x["types"]), cat(lambda x: x["T"]),
            cat(lambda x: x["bins"]))


def fam(ty, T, meanT, rng):
    m = np.where(ty == 0, Z_REP, np.where(ty == 1, Z_LURE * np.nan_to_num(T) / meanT, 0.0))
    return m + rng.standard_normal(len(ty))


def main():
    out = {}
    # ---- step 1
    print("Step 1: 'old' threshold set so the whole rule calls 0.812 of repeats old")
    out["step1"] = {}
    for cond in ("u0.07_T0.41", "u0.07_T0.29", "u0.19_T0.41", "u0.19_T0.29"):
        rb, tb, Tb, _ = load("background", cond)
        re_, te, Te, be = load("evaluation", cond)
        meanT = float(np.nanmean(Te[te == 1]))
        tn = float(np.quantile(rb[tb == 2], P_NEW_FOIL))
        rng = np.random.default_rng(0)
        acc = []
        for _ in range(DRAWS):
            Fb, Fe = fam(tb, Tb, meanT, rng), fam(te, Te, meanT, rng)
            # criterion from foils (the old threshold lies above every foil)
            cs = np.linspace(-2, 6, 801)
            f = tb == 2
            c = float(cs[int(np.argmin([abs(np.mean((Fb[f] > x) & (rb[f] > tn)) - FOIL_OLD) for x in cs]))])
            r = tb == 0
            qs = np.linspace(0.0, 1.0, 401)
            tos = np.quantile(rb[r], qs)
            hit = np.array([np.mean((rb[r] > t) | ((Fb[r] > c) & (rb[r] > tn))) for t in tos])
            to = float(tos[int(np.argmin(np.abs(hit - P_OLD_REP)))])
            old = (re_ > to) | ((Fe > c) & (re_ > tn))
            new = ~(re_ > tn) & ~old
            row = []
            for t in (0, 1, 2):
                s = te == t
                row += [old[s].mean(), 1 - old[s].mean() - new[s].mean(), new[s].mean()]
            row += [np.mean(rb[r] > to), c]
            row += [1 - old[(te == 1) & (be == b)].mean() for b in range(1, 6)]
            acc.append(row)
        a = np.mean(acc, axis=0)
        o = {"repeat": a[0:3].tolist(), "lure": a[3:6].tolist(), "foil": a[6:9].tolist(), "rec": a[0] - a[6],
             "ldi": a[4] - a[7], "hippocampal_hit": a[9], "criterion": a[10], "bin_not_old": a[11:16].tolist()}
        out["step1"][cond] = o
        print("  {}: REC {:.3f} LDI {:.3f} lure {:.2f}/{:.2f}/{:.2f} foil old {:.3f}; hippocampus alone calls {:.2f} of "
              "repeats old; criterion {:.2f}".format(cond, o["rec"], o["ldi"], *o["lure"], o["foil"][0],
                                                     o["hippocampal_hit"], o["criterion"]))
    # ---- step 2
    print("Step 2: hippocampal signal against keep, u 0.07 (both T conditions pooled; E37 thresholds)")
    R, TY, TT = [], [], []
    for cond in ("u0.07_T0.41", "u0.07_T0.29"):
        re_, te, Te, _ = load("evaluation", cond)
        R.append(re_); TY.append(te); TT.append(Te)
    rb, tb, _, _ = load("background", "u0.07_T0.41")
    to, tn = float(np.quantile(rb[tb == 0], 1 - P_OLD_REP)), float(np.quantile(rb[tb == 2], P_NEW_FOIL))
    R, TY, TT = np.concatenate(R), np.concatenate(TY), np.concatenate(TT)
    lure = TY == 1
    edges = [0.0, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.7]
    g_tab = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = lure & (TT >= lo) & (TT < hi)
        if m.sum() < 30:
            continue
        g_tab.append([float(TT[m].mean()), float(np.mean(R[m] > tn)), float(np.median(R[m])),
                      float(np.quantile(R[m], 0.95)), int(m.sum())])
        print("  keep {:.2f} to {:.2f} (n {:5d}): passes 'new' threshold {:.2f}; signal median {:.2f}, 95th pct {:.2f}".format(
            lo, hi, int(m.sum()), g_tab[-1][1], g_tab[-1][2], g_tab[-1][3]))
    print("  thresholds: new {:.3f}, old {:.3f}; repeat signal 5th pct {:.3f}; highest lure signal {:.3f} at keep {:.2f}".format(
        tn, to, float(np.quantile(R[TY == 0], 0.05)), float(R[lure].max()), float(TT[lure][np.argmax(R[lure])])))
    out["step2"] = {"thresholds": [tn, to], "by_keep": g_tab, "max_lure_signal": float(R[lure].max())}
    gT = lambda T: float(np.interp(T, [r[0] for r in g_tab], [r[1] for r in g_tab]))
    # ---- step 3
    c = out["step1"]["u0.07_T0.41"]["criterion"]
    meanT = 0.411
    slope = Z_LURE / meanT
    print("Step 3: familiarity a bin needs for people's p(old), criterion {:.2f}, no hippocampal 'old' to lures".format(c))
    print("  E37 rule: familiarity mean = {:.2f} x keep (repeat 1.42 corresponds to keep {:.2f})".format(slope, Z_REP / slope))
    out["step3"] = []
    for b, p in enumerate(PEOPLE_BIN_OLD, 1):
        # fixed point: keep T gives pass share g(T); need g(T) * P(F > c | mu) = p with mu = slope T
        best = None
        for T in np.linspace(0.05, 1.2, 1151):
            g = gT(min(T, g_tab[-1][0])) if T > g_tab[-1][0] else gT(T)
            v = g * (1 - ND.cdf(c - slope * T))
            if best is None or abs(v - p) < best[0]:
                best = (abs(v - p), float(T), g, slope * float(T))
        _, T, g, mu = best
        out["step3"].append({"bin": b, "people_old": p, "needed_keep": T, "pass_share": g, "needed_familiarity": mu,
                             "implied_new": 1 - g})
        print("  bin {}: people old {:.2f} -> keep {:.2f} (familiarity mean {:.2f}); share called new at that keep {:.2f}".format(
            b, p, T, mu, 1 - g))
    ks = [r["needed_keep"] for r in out["step3"]]
    print("  needed keep over bins: mean {:.2f}, bin 1 over bin 5 = {:.1f}; E37's input bins: 0.44 to 0.39 (x1.13); "
          "recorded IT thirds 0.34-0.41 over 0.26 (x1.3 to x1.6)".format(np.mean(ks), ks[0] / ks[-1]))
    print("  mean share called new over bins {:.2f} (people 0.083)".format(np.mean([r["implied_new"] for r in out["step3"]])))
    # ---- step 4
    print("Step 4: share of a bin's lures the hippocampus alone must call old, familiarity and keep as E37 (keep 0.41, pass 0.90)")
    pf = 1 - ND.cdf(c - Z_LURE)
    out["step4"] = []
    for b, p in enumerate(PEOPLE_BIN_OLD, 1):
        g = 0.90
        h = (p - g * pf) / (1 - pf)
        out["step4"].append({"bin": b, "needed_hippocampal_old": h})
        print("  bin {}: {:+.2f}".format(b, h))
    (RES / "e38_solve.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
