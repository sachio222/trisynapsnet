"""E36 step 2 arithmetic: how much more of a lure's similarity must the model's CA3 keep for
the hippocampal signal alone to give young adults' lure answers, and how does that compare
with recorded hippocampal units?

R1 (the answer signal) tracks each item's CA3 overlap with its studied source (r 0.85 to
0.95 over lures, E34). Per condition, R1 is fitted as a line in CA3 phi over every item
(repeats, lures, foils with their reference), and each item keeps its own residual. A
less separating CA3 is then applied two ways:

  scale  each lure's CA3 phi above unrelated multiplied by m (capped at the repeat's phi);
         CA3's keep ratio becomes m times E34's.
  share  each lure's CA3 phi mapped to a drive correlation by one threshold at CA3's 2%
         share (as E35's arithmetic), then read back at a looser share f; CA3's keep ratio
         is computed from the new phis.

For each, the value is solved at which hippocampus-alone p(new | lure) falls to people's
0.083 (thresholds on R1 unchanged, from E34's background repeats and foils), and
p(old | lure) and p(similar | lure) at that value are reported as checks against 0.403
and 0.476. The needed CA3 keep ratio is set beside recorded 0.72 to 1.23 (E35).

Writes results/e36_keep_need.json.
"""

import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import e35_arithmetic as ar  # noqa: E402

RES = REPO / "results"
OUT = RES / "e36_keep_need.json"
CONDS = ("u0.07_T0.29", "u0.07_T0.41", "u0.19_T0.29", "u0.19_T0.41")
P_OLD_REP, P_NEW_FOIL = 0.812, 0.820
PEOPLE = {"lure_old": 0.403, "lure_similar": 0.476, "lure_new": 0.083}
RECORDED = (0.7235, 1.2312)
F_CA3 = 67 / 3400


def load(split, cond):
    d = json.loads((RES / "e34_{}_{}.json".format(split, cond)).read_text())
    r1, ty, ca, cr, inp = [], [], [], [], []
    for x in d["lists"]:
        r1 += x["r1"]["intact"]
        ty += x["types"]
        ca += x["ca3"]["intact"]["phi_paired"]
        cr += x["ca3"]["intact"]["phi_ref"]
        inp += x["input_phi"]
    ty = np.array(ty)
    ca, cr = np.array(ca, dtype=float), np.array(cr, dtype=float)
    own = np.where(ty == 2, cr, ca)   # foils: overlap with an unrelated studied item
    return np.array(r1), ty, own, np.array(inp, dtype=float)


def answers(r1, to, tn, ty):
    lure = r1[ty == 1]
    old = float(np.mean(lure > to))
    new = float(np.mean(lure <= tn))
    return {"old": old, "similar": 1 - old - new, "new": new}


def bisect(f, lo, hi, target, n=50):
    a, b = f(lo) - target, f(hi) - target
    if a * b > 0:
        return None
    for _ in range(n):
        mid = 0.5 * (lo + hi)
        fm = f(mid) - target
        if fm * a > 0:
            lo, a = mid, fm
        else:
            hi = mid
    return 0.5 * (lo + hi)


def main():
    sc = json.loads((RES / "e34_scores.json").read_text())
    res = {"people": PEOPLE, "recorded_ratio": RECORDED, "conditions": {}}
    for cond in CONDS:
        r1b, tyb, phib, _ = load("background", cond)
        r1e, tye, phie, inpe = load("evaluation", cond)
        to = float(np.quantile(r1b[tyb == 0], 1 - P_OLD_REP))
        tn = float(np.quantile(r1b[tyb == 2], P_NEW_FOIL))
        A = np.vstack([np.ones_like(phie), phie]).T
        coef, *_ = np.linalg.lstsq(A, r1e, rcond=None)
        resid = r1e - A @ coef
        fit_r = float(np.corrcoef(A @ coef, r1e)[0, 1])
        tin = sc[cond]["keep"]["input"]["T"]
        rep, unr = phie[tye == 0].mean(), phie[tye == 2].mean()
        ratio0 = ((phie[tye == 1].mean() - unr) / (rep - unr)) / tin
        lure = tye == 1

        def r1_with(phi_l):
            p = phie.copy()
            p[lure] = phi_l
            return coef[0] + coef[1] * p + resid

        def ratio_of(phi_l):
            return ((phi_l.mean() - unr) / (rep - unr)) / tin

        # scale
        def scaled(m):
            return np.minimum(unr + m * (phie[lure] - unr), rep)
        m = bisect(lambda m: answers(r1_with(scaled(m)), to, tn, tye)["new"], 1.0, 200.0, PEOPLE["lure_new"])
        scale = {"m": m, "new_at_m200": answers(r1_with(scaled(200.0)), to, tn, tye)["new"],
                 "share_lures_at_or_below_unrelated": float(np.mean(phie[lure] <= unr))}
        if m is not None:
            scale.update(answers=answers(r1_with(scaled(m)), to, tn, tye), ca3_ratio=ratio_of(scaled(m)))
        # share: per-lure drive correlation from its CA3 phi at 2%, read at looser share f
        rel = np.clip(phie[lure] / rep, -0.05, 0.999)
        grid = np.round(np.unique(np.quantile(rel, np.linspace(0, 1, 41))), 4)
        rho_of = {g: ar.solve_rho(F_CA3, float(g)) if g > -0.02 else 0.0 for g in grid}
        rho = np.interp(rel, grid, [rho_of[g] for g in grid])

        def at_share(f):
            rg = np.linspace(rho.min(), rho.max(), 25)
            ph = np.array([ar.phi_out(f, float(r)) for r in rg])
            return np.interp(rho, rg, ph) * rep
        shares = [0.02, 0.04, 0.08, 0.14, 0.25, 0.35, 0.49]
        curve = {str(f): {"new": answers(r1_with(at_share(f)), to, tn, tye)["new"],
                          "ca3_ratio": ratio_of(at_share(f))} for f in shares}
        f_need = bisect(lambda f: answers(r1_with(at_share(f)), to, tn, tye)["new"], F_CA3, 0.49,
                        PEOPLE["lure_new"], n=25)
        share = {"curve": curve, "f_needed": f_need}
        if f_need is not None:
            share.update(answers=answers(r1_with(at_share(f_need)), to, tn, tye), ca3_ratio=ratio_of(at_share(f_need)))
        res["conditions"][cond] = {"fit": {"intercept": float(coef[0]), "slope": float(coef[1]), "r": fit_r},
                                   "ca3_ratio_now": ratio0, "now": answers(r1e, to, tn, tye),
                                   "scale": scale, "share": share}
    OUT.write_text(json.dumps(res, indent=1))
    for c, o in res["conditions"].items():
        s, h = o["scale"], o["share"]
        print(c, "fit r {:.2f}; CA3 ratio now {:.2f}; lure o/s/n now {:.2f}/{:.2f}/{:.2f}".format(
            o["fit"]["r"], o["ca3_ratio_now"], o["now"]["old"], o["now"]["similar"], o["now"]["new"]))
        print("   lures at or below unrelated CA3 overlap: {:.2f}".format(s["share_lures_at_or_below_unrelated"]))
        if s["m"] is None:
            print("   scale: no m reaches 0.083 new (at m 200: {:.2f})".format(s["new_at_m200"]))
        else:
            a = s["answers"]
            print("   scale: m {:.2f}, CA3 ratio {:.2f}, lure o/s/n {:.2f}/{:.2f}/{:.2f}".format(
                s["m"], s["ca3_ratio"], a["old"], a["similar"], a["new"]))
        print("   share curve:", {k: (round(v["new"], 2), round(v["ca3_ratio"], 2)) for k, v in h["curve"].items()})
        if h["f_needed"] is not None:
            a = h["answers"]
            print("   share: f {:.3f}, CA3 ratio {:.2f}, lure o/s/n {:.2f}/{:.2f}/{:.2f}".format(
                h["f_needed"], h["ca3_ratio"], a["old"], a["similar"], a["new"]))
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
