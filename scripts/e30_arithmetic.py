"""E30 fail-fast arithmetic (docs/e30_protocol.md, step 1): E29's perirhinal stage with
recorded shared noise among its cells, before any model run.

Each test count of cell i on one trial is
    g (mu_i + sqrt(F mu_i) (sqrt(1 - l_i^2) xi_i + l_i z)),
xi_i independent, z one shared factor per trial, g = 1 + sigma_g eps E29's shared gain.
Pairwise noise correlation is l_a l_b: l_o = sqrt(r) for cells that do not decrement and
l_d = k sqrt(r) for decrementing cells, so r_oo = r, r_dd = k^2 r, r_do = k r.
r and k come from recorded IT (results/e30_noise_correlation.json, published values).

For every E29 end (decrementing share f, window, response share s, lure transfer T) and
both noise ends, the script gives each readout's mean and sd for foils, repeats and lures
(Gaussian, linearised for P3), the pass rates at the foil anchor, the hippocampus-removed
rates against the patients, and the intact rates under rule B with E10's answers by lure
level. Part D is the rule-B diagnosis from E10's answers and E29's scores.

    python scripts/e30_arithmetic.py      # writes results/e30_arithmetic.json
"""

import json
import math
import sys
from pathlib import Path
from statistics import NormalDist

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
RESULTS = REPO / "results"
N01 = NormalDist()

M_COUNT, FANO, RHO, DECREMENT = 1.49, 1.05, 4.4, 0.50
SIGMA_G = 0.0648
N_CELLS = 33945
P_FOIL = 0.026
Z_CRIT = N01.inv_cdf(1 - P_FOIL)
SHARES_S = (0.051, 0.24)
DEC_SHARES = (0.09, 0.03)
WINDOWS = {"a": 200.0, "b": 2000.0}
T_LURES = (0.29, 0.41)
PATIENTS = {"repeat": 0.80, "lure": 0.54, "foil": 0.28}
PEOPLE = {"rec": 0.786, "ldi": 0.360, "old_lure": 0.403}

NC = json.loads((RESULTS / "e30_noise_correlation.json").read_text())
ENDS = json.loads((RESULTS / "e30_noise_ends.json").read_text())["ends"]


def cell_moments(s, w):
    """Mean count, E[sqrt(F mu_i)] and image-signal variance per cell for share s, window w."""
    A = math.sqrt(FANO * M_COUNT / RHO / (s * (1 - s)))
    b = M_COUNT - s * A
    mu = M_COUNT * w
    e_sqrt = (1 - s) * math.sqrt(FANO * b * w) + s * math.sqrt(FANO * (b + A) * w)
    sig_var = s * (1 - s) * (A * w) ** 2
    return mu, e_sqrt, sig_var


def readout_stats(f, s, w, m, r, k):
    """Mean and sd of P1, P2, P3 when decrementing cells keep a share m of their count."""
    mu, es, sv = cell_moments(s, w)
    nd, no = f * N_CELLS, (1 - f) * N_CELLS
    lo, ld = math.sqrt(r), min(k * math.sqrt(r), 0.999)
    vd = (FANO * m * mu * (1 - ld ** 2) + m * m * sv) / nd          # independent part, mean of dec
    vo = (FANO * mu * (1 - lo ** 2) + sv) / no
    ad = ld * math.sqrt(m) * es                                       # shared-factor coefficient
    ao = lo * es
    mD, mO = m * mu, mu
    out = {}
    mean1 = f * mD + (1 - f) * mO
    out["p1"] = (-mean1, math.sqrt(f * f * vd + (1 - f) ** 2 * vo + (f * ad + (1 - f) * ao) ** 2
                                   + (SIGMA_G * mean1) ** 2))
    out["p2"] = (-mD, math.sqrt(vd + ad ** 2 + (SIGMA_G * mD) ** 2))
    out["p3"] = (1 - m, math.sqrt(vd + m * m * vo + (ad - m * ao) ** 2) / mu)
    return out


def pass_rate(st, foil):
    theta = foil[0] + Z_CRIT * foil[1]
    return 1 - N01.cdf((theta - st[0]) / st[1]) if st[1] > 0 else float(st[0] > theta)


def hippocampus_by_level():
    """E10's answers (perirhinal removed arm of E29, ten seeds, closer lures)."""
    sc = json.loads((RESULTS / "e29_scores.json").read_text())
    k = next(iter(sc["cells"]))
    a = sc["cells"][k]["p3"]["close"]["no_perirhinal"]
    g = {m: a[m]["mean"] for m in a}
    lv = []
    for j in range(1, 6):
        o, si = g["lure old L{}".format(j)], g["lure similar L{}".format(j)]
        lv.append({"old": o, "similar": si, "new": 1 - o - si})
    return {"repeat": {x: g["repeat " + x] for x in ("old", "similar", "new")},
            "lure": {x: g["lure " + x] for x in ("old", "similar", "new")},
            "foil": {x: g["foil " + x] for x in ("old", "similar", "new")}, "levels": lv}


def diagnosis(h):
    """Part D: E29's P3 lure bins, read from E29's scores, against E10's 'new' share by level."""
    sc = json.loads((RESULTS / "e29_scores.json").read_text())
    rows = {}
    for key in sc["cells"]:
        c = sc["cells"][key]["p3"]["close"]
        I, H = c["intact"], c["no_hippocampus"]
        lure_pass = H["lure old"]["mean"]
        rows[key] = {
            "intact_by_level": [I["lure old L{}".format(j)]["mean"] for j in range(1, 6)],
            "hippocampus_removed_lure_old": lure_pass,
            "predicted_rule_b": [l["old"] + l["new"] * lure_pass for l in h["levels"]],
            "relabelled_new_to_old": [I["lure old L{}".format(j)]["mean"] - h["levels"][j - 1]["old"]
                                      for j in range(1, 6)],
            "counterfactual_rule_a_arithmetic": [l["old"] + (1 - l["old"]) * lure_pass for l in h["levels"]],
        }
    return {"e10_levels": h["levels"], "per_key": rows}


def needed_r(z_target):
    """Reported, never run: the noise correlation r among cells that do not decrement at
    which each readout's repeat separation equals the patients' 1.42, for each recorded k."""
    out = {}
    ks = sorted({e["k"] for e in ENDS.values()})
    for k in ks:
        for f in DEC_SHARES:
            for wn, wms in WINDOWS.items():
                for s in SHARES_S:
                    for rd in ("p1", "p2", "p3"):
                        def z(r):
                            fo = readout_stats(f, s, wms / 200.0, 1.0, r, k)[rd]
                            re = readout_stats(f, s, wms / 200.0, 1 - DECREMENT, r, k)[rd]
                            return (re[0] - fo[0]) / fo[1]
                        lo, hi = 0.0, min(0.998 / (k * k), 0.998)
                        if z(lo) < z_target:
                            val = "below target at r = 0"
                        elif z(hi) > z_target:
                            val = "above target at r = {:.3f}".format(hi)
                        else:
                            for _ in range(60):
                                mid = (lo + hi) / 2
                                lo, hi = (mid, hi) if z(mid) > z_target else (lo, mid)
                            val = (lo + hi) / 2
                        out["k{}_f{}_w{}_s{}_{}".format(k, f, wn, s, rd)] = val
    return out


def needed_k(z_target):
    """Reported, never run: the loading ratio k (decrementing over other cells) at which
    P3's repeat separation equals the patients' 1.42, at each end's r."""
    out = {}
    for en, e in ENDS.items():
        for f in DEC_SHARES:
            for wn, wms in WINDOWS.items():
                for s in SHARES_S:
                    r = e["r"][wn]
                    if r <= 0:
                        continue
                    def z(k):
                        fo = readout_stats(f, s, wms / 200.0, 1.0, r, k)["p3"]
                        re = readout_stats(f, s, wms / 200.0, 1 - DECREMENT, r, k)["p3"]
                        return (re[0] - fo[0]) / fo[1]
                    lo, hi = 1.0, 0.999 / math.sqrt(r)
                    if z(hi) > z_target:
                        val = "above target at the largest k, {:.2f}".format(hi)
                    else:
                        for _ in range(60):
                            mid = (lo + hi) / 2
                            lo, hi = (mid, hi) if z(mid) > z_target else (lo, mid)
                        val = (lo + hi) / 2
                    out["{}_f{}_w{}_s{}".format(en, f, wn, s)] = val
    return out


def main():
    h = hippocampus_by_level()
    out = {"inputs": {"mean_count_200ms": M_COUNT, "fano": FANO, "rho": RHO, "decrement": DECREMENT,
                      "sigma_gain": SIGMA_G, "n_cells": N_CELLS, "z_crit": Z_CRIT, "ends": ENDS},
           "hippocampus": h, "cells": {}}
    need_lure = (PEOPLE["old_lure"] - h["lure"]["old"]) / h["lure"]["new"]
    out["need"] = {"p_pass_lure_for_people_rule_b": need_lure,
                   "patients_repeat_z": N01.inv_cdf(PATIENTS["repeat"]) - N01.inv_cdf(PATIENTS["foil"]),
                   "patients_lure_z": N01.inv_cdf(PATIENTS["lure"]) - N01.inv_cdf(PATIENTS["foil"])}
    for en, e in ENDS.items():
        for f in DEC_SHARES:
            for wn, wms in WINDOWS.items():
                w = wms / 200.0
                for s in SHARES_S:
                    for t in T_LURES:
                        key = "{}_f{}_w{}_s{}_T{}".format(en, f, wn, s, t)
                        cell = {}
                        for rd in ("p1", "p2", "p3"):
                            rr = e["r"][wn]
                            fo = readout_stats(f, s, w, 1.0, rr, e["k"])[rd]
                            re = readout_stats(f, s, w, 1 - DECREMENT, rr, e["k"])[rd]
                            lu = readout_stats(f, s, w, 1 - DECREMENT * t, rr, e["k"])[rd]
                            pr_, pl = pass_rate(re, fo), pass_rate(lu, fo)
                            lv = [l["old"] + l["new"] * pl for l in h["levels"]]
                            old = {"repeat": h["repeat"]["old"] + h["repeat"]["new"] * pr_,
                                   "lure": h["lure"]["old"] + h["lure"]["new"] * pl,
                                   "foil": h["foil"]["old"] + h["foil"]["new"] * P_FOIL}
                            cell[rd] = {
                                "sep_repeat_foil_sd": (re[0] - fo[0]) / fo[1],
                                "sep_lure_foil_sd": (lu[0] - fo[0]) / fo[1],
                                "sd_ratio_repeat_over_foil": re[1] / fo[1],
                                "no_hippocampus": {"repeat": pr_, "lure": pl, "foil": P_FOIL,
                                                   "lure_minus_foil": pl - P_FOIL},
                                "intact": {"rec": old["repeat"] - old["foil"],
                                           "ldi": h["lure"]["similar"] - h["foil"]["similar"],
                                           "old_lure": old["lure"], "old_foil": old["foil"],
                                           "old_lure_by_level": lv}}
                        out["cells"][key] = cell
    out["needed_r_for_patients_repeat_z"] = needed_r(out["need"]["patients_repeat_z"])
    out["needed_k_for_patients_repeat_z_p3"] = needed_k(out["need"]["patients_repeat_z"])
    out["diagnosis"] = diagnosis(h)
    (RESULTS / "e30_arithmetic.json").write_text(json.dumps(out, indent=1))
    print("need", json.dumps(out["need"]))
    for key, c in out["cells"].items():
        print(key, " | ".join("{} z {:.2f}/{:.2f} noH {:.2f} {:.2f} intact lure {:.3f} C1 {:.2f} C5 {:.2f}".format(
            r, v["sep_repeat_foil_sd"], v["sep_lure_foil_sd"], v["no_hippocampus"]["repeat"],
            v["no_hippocampus"]["lure"], v["intact"]["old_lure"], v["intact"]["old_lure_by_level"][0],
            v["intact"]["old_lure_by_level"][4]) for r, v in c.items()))
    print("E10 levels", [{k: round(x, 3) for k, x in l.items()} for l in h["levels"]])


if __name__ == "__main__":
    main()
