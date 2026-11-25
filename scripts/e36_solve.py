"""E36 arithmetic: solve the one unmeasured value of a decision stage that joins the
hippocampal signal with cortical familiarity, so that young adults' p(old | lure) 0.403 is
reached, for each candidate rule and each familiarity strength a source gives. Nothing
here runs the model: the hippocampal signal is E34's logged R1 per item.

Hippocampal signal: R1 (cosine of the entorhinal code with CA1's returned code), E34
evaluation lists (80 per condition), standardised by background foils.
Familiarity F: one Gaussian value per item, sd 1, foils mean 0, repeats z_R, each lure
z_L * (its own keep fraction / the condition's mean lure keep fraction), drawn
independently of R1 (separate cortical route; Johnson, Suzuki and Rugg 2013).

Familiarity strengths (sources):
  F_it_noisy   z_R 0.67, z_L = T z_R  recorded-IT module with single-trial noise (E26)
  F_it_clean   z_R 1.50, z_L = T z_R  same, monkey 1, no trial noise (E26), the upper end
  F_patients   z_R 1.42, z_L 0.68     patients without a hippocampus (Kirwan and colleagues 2012)

Rules (the unmeasured value in brackets):
  sum  D = zR1 + w F; old and new thresholds on D from background repeats and foils
       (p(old | repeat) 0.812, p(new | foil) 0.820), as E34 sets them on R1.        [w]
  or   old if R1 passes its old threshold or F > c; otherwise similar if R1 passes the
       new threshold, else new; R1 thresholds from repeats and foils as E34.        [c]
  or2  as "or", with the R1 old threshold set again so p(old | repeat) stays 0.812.  [c]

Checks not used in the solve: p(similar | lure) 0.476 and p(new | lure) 0.083, p(old | foil)
0.026 (0.812 - REC 0.786), REC, LDI (Stark and colleagues 2013, Table 2), 1 - p(old | lure)
by bin 0.34, 0.48, 0.62, 0.70, 0.82 (Stark 2013 Fig 3C, read by eye), and patients
(hippocampus removed, F alone, criteria set again): old to repeats 0.80, lures 0.54, foils
0.28 (Kirwan and colleagues 2012); the patients' check is circular for F_patients.

Writes results/e36_solve.json.
"""

import json
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
RES = REPO / "results"
OUT = RES / "e36_solve.json"
CONDS = ("u0.07_T0.29", "u0.07_T0.41", "u0.19_T0.29", "u0.19_T0.41")
P_OLD_REP, P_NEW_FOIL, P_OLD_LURE = 0.812, 0.820, 0.403
PEOPLE = {"rec": 0.786, "ldi": 0.360, "lure_old": 0.403, "lure_similar": 0.476, "lure_new": 0.083,
          "foil_old": 0.026, "foil_similar": 0.116, "bin_not_old": [0.34, 0.48, 0.62, 0.70, 0.82]}
PATIENTS = {"repeat_old": 0.80, "lure_old": 0.54, "foil_old": 0.28}
STRENGTHS = {"F_it_noisy": (0.67, None), "F_it_clean": (1.50, None), "F_patients": (1.42, 0.68)}


def load(split, cond):
    d = json.loads((RES / "e34_{}_{}.json".format(split, cond)).read_text())
    r1, ty, T, b = [], [], [], []
    for x in d["lists"]:
        r1 += x["r1"]["intact"]
        ty += x["types"]
        T += x["T"]
        b += x["bins"]
    return np.array(r1), np.array(ty), np.array(T, dtype=float), np.array(b)


def fam(ty, T, zr, zl, meanT, rng):
    m = np.zeros(len(ty))
    m[ty == 0] = zr
    lure = ty == 1
    m[lure] = (zl if zl is not None else meanT * zr) * T[lure] / meanT
    return m + rng.standard_normal(len(ty))


def thr_rep(x, p):   # threshold with share p of x above it
    return float(np.quantile(x, 1 - p))


def thr_foil(x, p):  # threshold with share p of x below it
    return float(np.quantile(x, p))


def answers(old, sim_or_more):
    """old (bool), sim_or_more (bool, passes new threshold) -> answer codes 0 old 1 sim 2 new."""
    a = np.full(len(old), 2)
    a[sim_or_more] = 1
    a[old] = 0
    return a


def rates(a, ty, b):
    r = {}
    for t, n in ((0, "repeat"), (1, "lure"), (2, "foil")):
        s = ty == t
        r[n] = {k: float(np.mean(a[s] == i)) for i, k in enumerate(("old", "similar", "new"))}
    r["rec"] = r["repeat"]["old"] - r["foil"]["old"]
    r["ldi"] = r["lure"]["similar"] - r["foil"]["similar"]
    r["bin_not_old"] = [float(1 - np.mean(a[(ty == 1) & (b == k)] == 0)) for k in range(1, 6)]
    return r


def bisect(f, lo, hi, target, n=60):
    flo = f(lo) - target
    fhi = f(hi) - target
    if flo * fhi > 0:
        return None
    for _ in range(n):
        mid = 0.5 * (lo + hi)
        fm = f(mid) - target
        if fm * flo > 0:
            lo, flo = mid, fm
        else:
            hi = mid
    return 0.5 * (lo + hi)


def patients(Fb, tyb, Fe, tye):
    """F alone, criteria from patients' own repeat and foil rates (set again)."""
    t_old = thr_rep(Fb[tyb == 0], PATIENTS["repeat_old"])
    lure_old = float(np.mean(Fe[tye == 1] > t_old))
    foil_old = float(np.mean(Fe[tye == 2] > t_old))
    rep_old = float(np.mean(Fe[tye == 0] > t_old))
    return {"repeat_old": rep_old, "lure_old": lure_old, "foil_old": foil_old}


def main():
    res = {"people": PEOPLE, "patients": PATIENTS, "conditions": {}}
    for cond in CONDS:
        r1b, tyb, Tb, bb = load("background", cond)
        r1e, tye, Te, be = load("evaluation", cond)
        mu, sd = r1b[tyb == 2].mean(), r1b[tyb == 2].std()
        zb, ze = (r1b - mu) / sd, (r1e - mu) / sd
        meanT = float(Te[tye == 1].mean())
        # hippocampus alone, as E34
        to, tn = thr_rep(zb[tyb == 0], P_OLD_REP), thr_foil(zb[tyb == 2], P_NEW_FOIL)
        hip = rates(answers(ze > to, ze > tn), tye, be)
        # people's single-axis need: lure-foil and repeat-foil separations on R1
        sep = {"repeat_minus_foil_sd": float(ze[tye == 0].mean() - ze[tye == 2].mean()),
               "lure_minus_foil_sd": float(ze[tye == 1].mean() - ze[tye == 2].mean())}
        out = {"mean_lure_T": meanT, "hippocampus_alone": hip, "r1_separation": sep, "rules": {}}
        for name, (zr, zl) in STRENGTHS.items():
            rng_b, rng_e = np.random.default_rng(1), np.random.default_rng(2)
            Fb = fam(tyb, Tb, zr, zl, meanT, rng_b)
            Fe = fam(tye, Te, zr, zl, meanT, rng_e)
            row = {"patients_check": patients(Fb, tyb, Fe, tye)}

            def sum_rule(w):
                Db, De = zb + w * Fb, ze + w * Fe
                o, n = thr_rep(Db[tyb == 0], P_OLD_REP), thr_foil(Db[tyb == 2], P_NEW_FOIL)
                return rates(answers(De > o, De > n), tye, be)
            w = bisect(lambda w: sum_rule(w)["lure"]["old"], 0.0, 50.0, P_OLD_LURE)
            wmax = sum_rule(50.0)["lure"]["old"]
            row["sum"] = {"w": w, "lure_old_at_w50": wmax, "rates": sum_rule(w) if w is not None else None}

            def or_rule(c, refit=False):
                t_old = to
                if refit:
                    # R1 old threshold set again so repeats called old stay at 0.812
                    rep_b = (zb[tyb == 0], Fb[tyb == 0])
                    t_old = bisect(lambda t: float(np.mean((rep_b[0] > t) | (rep_b[1] > c))),
                                   -10.0, 60.0, P_OLD_REP)
                    if t_old is None:
                        t_old = 60.0
                old = (ze > t_old) | (Fe > c)
                return rates(answers(old, ze > tn), tye, be)
            for key, refit in (("or", False), ("or2", True)):
                c = bisect(lambda c: or_rule(c, refit)["lure"]["old"], -3.0, 8.0, P_OLD_LURE)
                row[key] = {"c": c, "rates": or_rule(c, refit) if c is not None else None}
            def veto_rule(c, tv):
                # familiarity calls an item old only when the hippocampal signal does not
                # reject it (R1 above tv); recollection alone calls it old above to
                old = (ze > to) | ((Fe > c) & (ze > tv))
                return rates(answers(old, ze > tn), tye, be)

            def veto_bg_foil(c, tv):
                return float(np.mean(((zb[tyb == 2] > to) | ((Fb[tyb == 2] > c) & (zb[tyb == 2] > tv)))))

            def tv_for(c):
                # veto threshold set on background foils so foils called old are people's 0.026
                return bisect(lambda tv: veto_bg_foil(c, tv), -10.0, 60.0, PEOPLE["foil_old"])

            def lure_old_at(c):
                tv = tv_for(c)
                return veto_rule(c, tv)["lure"]["old"] if tv is not None else 0.0
            cs = np.linspace(-3.0, 6.0, 91)
            vals = [lure_old_at(c) for c in cs]
            best = int(np.argmax(vals))
            row["veto_max_lure_old"] = {"c": float(cs[best]), "lure_old": float(vals[best])}
            c = bisect(lure_old_at, -3.0, float(cs[best]), P_OLD_LURE) if vals[best] >= P_OLD_LURE else None
            if c is not None:
                tv = tv_for(c)
                row["veto"] = {"c": c, "tv": tv, "rates": veto_rule(c, tv)}
            else:
                cb = float(cs[best])
                row["veto"] = {"c": None, "best_c": cb, "rates": None,
                               "rates_at_best": veto_rule(cb, tv_for(cb))}
            out["rules"][name] = row
        res["conditions"][cond] = out

    OUT.write_text(json.dumps(res, indent=1))
    for cond, o in res["conditions"].items():
        h = o["hippocampus_alone"]
        print(cond, "hippocampus alone: REC {:.3f} LDI {:.3f} lure old {:.3f}".format(h["rec"], h["ldi"], h["lure"]["old"]),
              "R1 sep rep {:.2f} lure {:.2f}".format(o["r1_separation"]["repeat_minus_foil_sd"],
                                                     o["r1_separation"]["lure_minus_foil_sd"]))
        for name, row in o["rules"].items():
            pc = row["patients_check"]
            print("  ", name, "patients (F alone): rep {:.2f} lure {:.2f} foil {:.2f}".format(
                pc["repeat_old"], pc["lure_old"], pc["foil_old"]))
            for rule, key in (("sum", "w"), ("or", "c"), ("or2", "c"), ("veto", "c")):
                r = row[rule]
                if rule == "veto" and r["rates"] is None:
                    q = r["rates_at_best"]
                    print("     veto no solution; best lure old {:.3f} at c {:.2f}: REC {:.3f} LDI {:.3f} lure o/s/n "
                          "{:.2f}/{:.2f}/{:.2f}".format(row["veto_max_lure_old"]["lure_old"], r["best_c"], q["rec"],
                                                       q["ldi"], q["lure"]["old"], q["lure"]["similar"], q["lure"]["new"]))
                    continue
                if r["rates"] is None:
                    extra = " (lure old at w 50: {:.3f})".format(r["lure_old_at_w50"]) if rule == "sum" else ""
                    print("     {:4s} no solution{}".format(rule, extra))
                    continue
                q = r["rates"]
                print("     {:4s} {}={:.3f}  REC {:.3f} LDI {:.3f}  lure o/s/n {:.2f}/{:.2f}/{:.2f}  foil old {:.3f} "
                      "rep old {:.3f}  bins not-old {}".format(rule, key, r[key], q["rec"], q["ldi"], q["lure"]["old"],
                                                           q["lure"]["similar"], q["lure"]["new"], q["foil"]["old"],
                                                           q["repeat"]["old"], [round(v, 2) for v in q["bin_not_old"]]))
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
