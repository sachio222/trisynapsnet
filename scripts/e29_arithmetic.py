"""E29 fail-fast arithmetic (docs/e29_protocol.md, step 1): predicted
p(old | lure) and the other MST rates before any model run.

Part A reads E28's equal-weight separations (recorded IT populations with
perirhinal decrements). Part B gives the separations of E29's three
readouts (P1 all cells, P2 decremental cells, P3 decremental over other
cells) for the model's perirhinal population, from E26's recorded IT
counts, noise and shared variance. Both parts then pass the familiarity
signal through rule B with the foil anchor (E11) on top of E10's
hippocampal answers (cand_p0.30, evaluation lists, closer lures).

    python scripts/e29_arithmetic.py      # writes results/e29_arithmetic.json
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

# E26, both monkeys, 300 to 500 ms (results/e26_invivo_suppression.json)
E26 = json.loads((RESULTS / "e26_invivo_suppression.json").read_text())["fam"]["FV"]["300_500ms"]
M_COUNT = E26["mean_novel_count"]                 # 1.49 spikes per unit per 200 ms
FANO = 1.05                                       # E26 noise Fano factor, median
RHO = 4.4                                         # E26 noise over signal variance, median
CURVE = {int(k): v for k, v in E26["eq_weight_subset_curve_pooled"].items()}

# E28 (Fahy 1993; Thome 2012)
SHARES = {"fahy_9pct": 0.09, "passive_3pct": 0.03}
DECREMENT = 0.50
T_LURE = (0.29, 0.41)                             # E25 lure-to-source, of a repeat's
WINDOWS = {"a_it_window_200ms": 200.0, "b_whole_viewing_2000ms": 2000.0}
N_CELLS = 33945                                   # E11's perirhinal cell count (1.66 x 20,449)
P_FOIL = 0.026                                    # foil anchor (Stark 2013 young adults)
Z_CRIT = N01.inv_cdf(1 - P_FOIL)
# E28 pooled equal-weight z (both monkeys' structure) at d 0.046 / 0.015 (200 ms)
E28_Z200 = {"fahy_9pct": (0.43, 0.61), "passive_3pct": (0.14, 0.20)}
PATIENTS = {"repeat": 0.80, "lure": 0.54, "foil": 0.28}   # Kirwan 2012, objects
PEOPLE = {"rec": 0.786, "ldi": 0.360, "old_lure": 0.403}


def shared_correlation():
    """c from E26's pooled curve: z(N) = k sqrt(N / (1 + (N - 1) c)), fitted
    on the 400 and 800 unit points (ratio of the two)."""
    r = CURVE[800] / CURVE[400]
    # r^2 = 2 (1 + 399 c) / (1 + 799 c)
    r2 = r * r
    c = (2 - r2) / (799 * r2 - 2 * 399)
    k = CURVE[400] / math.sqrt(400 / (1 + 399 * c))
    fit = {n: k * math.sqrt(n / (1 + (n - 1) * c)) for n in sorted(CURVE)}
    return c, fit


def hippocampus_rates():
    """E10 cand_p0.30 answers on the evaluation lists, closer lures, with
    E10's R1 thresholds (as E11 scored them): mean over seeds."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("mk11", REPO / "scripts" / "make_e11_table.py")
    mk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mk)
    e10 = json.loads((RESULTS / "e10_evaluation_n128_d1_cand_p0.30.json").read_text())
    cal = json.loads((RESULTS / "e10_candidates_calibration.json").read_text())
    hthr = cal["conditions"][mk.HIPPO]["thresholds"]["r1"]["intact"]
    acc = {}
    seeds = sorted(e10["per_seed"], key=int)
    for s in seeds:
        hi = e10["per_seed"][s]
        types, bins, keep = mk.lure_set(hi["types"], hi["level"], hi["similarity"], "close",
                                        cal["bin_edges"])
        r = mk.rates_from(mk.hippocampal_answers(hi, "intact", hthr), types, bins, keep)
        for t in mk.TYPES:
            for a in ("old", "similar", "new"):
                acc[(t, a)] = acc.get((t, a), 0.0) + r[t][a] / len(seeds)
    return {t: {a: acc[(t, a)] for a in ("old", "similar", "new")} for t in mk.TYPES}


def rule_b(h, z_rep, z_lure):
    pf = {"repeat": N01.cdf(z_rep - Z_CRIT), "lure": N01.cdf(z_lure - Z_CRIT), "foil": P_FOIL}
    old = {t: h[t]["old"] + h[t]["new"] * pf[t] for t in pf}
    return {"p_pass": pf, "old": old, "rec": old["repeat"] - old["foil"],
            "ldi": h["lure"]["similar"] - h["foil"]["similar"],
            "hippocampus_removed_old": pf}


def model_z(share, window_ms, sigma_g):
    """Repeat separations of P1 to P3 for N_CELLS cells, each counting
    mean mu = M_COUNT x window / 200 with noise variance FANO mu, image-signal
    variance (FANO M_COUNT / RHO) (window / 200)^2, and a shared gain sd
    sigma_g on every cell; decremental cells lose DECREMENT of their count."""
    w = window_ms / 200.0
    mu = M_COUNT * w
    v = FANO * mu + (FANO * M_COUNT / RHO) * w * w
    nd, no = share * N_CELLS, (1 - share) * N_CELLS
    p1 = share * DECREMENT * mu / math.sqrt(v / N_CELLS + (sigma_g * mu) ** 2)
    p2 = DECREMENT * mu / math.sqrt(v / nd + (sigma_g * mu) ** 2)
    p3 = DECREMENT / math.sqrt(v / mu ** 2 * (1 / nd + 1 / no))
    return {"p1": p1, "p2": p2, "p3": p3}


def needed():
    """z needed at the foil anchor for p(old | lure) = 0.403 under rule B
    and for the patients' rates with the hippocampus removed."""
    return {"patients_repeat_z": N01.inv_cdf(PATIENTS["repeat"]) - N01.inv_cdf(PATIENTS["foil"]),
            "patients_lure_z": N01.inv_cdf(PATIENTS["lure"]) - N01.inv_cdf(PATIENTS["foil"])}


def main():
    c, fit = shared_correlation()
    v1 = FANO * M_COUNT + FANO * M_COUNT / RHO
    sigma_g = math.sqrt(c * v1) / M_COUNT
    h = hippocampus_rates()
    pf_need = (PEOPLE["old_lure"] - h["lure"]["old"]) / h["lure"]["new"]
    out = {"inputs": {"mean_count_200ms": M_COUNT, "fano": FANO, "rho": RHO, "n_cells": N_CELLS,
                      "decrement": DECREMENT, "t_lure": T_LURE, "z_crit_foil_anchor": Z_CRIT},
           "shared": {"c": c, "sigma_gain": sigma_g, "curve_recorded": CURVE, "curve_fit": fit},
           "hippocampus_alone": h,
           "need": dict(needed(), p_pass_lure_for_people=pf_need,
                        z_lure_for_people=(N01.inv_cdf(pf_need) + Z_CRIT) if pf_need < 1 else float("inf"),
                        max_p_old_lure_rule_b=h["lure"]["old"] + h["lure"]["new"]),
           "part_a_e28": {}, "part_b_model": {}}
    for sh in SHARES:
        for wn, wms in WINDOWS.items():
            key = "{} / {}".format(sh, wn)
            zr = [z * math.sqrt(wms / 200.0) for z in E28_Z200[sh]]
            rows = []
            for z in zr:
                for t in T_LURE:
                    rows.append(dict(z_repeat=z, t=t, **rule_b(h, z, t * z)))
            out["part_a_e28"][key] = rows
            zm = model_z(SHARES[sh], wms, sigma_g)
            out["part_b_model"][key] = {k: {"z_repeat": z, "rows": [dict(t=t, **rule_b(h, z, t * z))
                                                                   for t in T_LURE]}
                                        for k, z in zm.items()}
    # Needed (reported, never run): decremental cells read by P3 for the
    # patients' repeat separation 1.42, other cells as many as in the model.
    zp = out["need"]["patients_repeat_z"]
    nd_need = {}
    for wn, wms in WINDOWS.items():
        w = wms / 200.0
        mu = M_COUNT * w
        v = FANO * mu + (FANO * M_COUNT / RHO) * w * w
        inv = (DECREMENT / zp) ** 2 / (v / mu ** 2) - 1.0 / (0.91 * N_CELLS)
        nd_need[wn] = 1.0 / inv
    out["need"]["p3_decremental_cells_for_patients_repeat_z"] = nd_need
    out["need"]["model_decremental_cells"] = {k: v * N_CELLS for k, v in SHARES.items()}
    (RESULTS / "e29_arithmetic.json").write_text(json.dumps(out, indent=1))
    print("c {:.5f}  sigma_gain {:.4f}  fit {}".format(c, sigma_g, {k: round(v, 3) for k, v in fit.items()}))
    print("hippocampus", json.dumps({t: {a: round(x, 3) for a, x in v.items()} for t, v in h.items()}))
    print("need", json.dumps(out["need"]))
    for key, rows in out["part_a_e28"].items():
        lo = min(r["old"]["lure"] for r in rows)
        hi = max(r["old"]["lure"] for r in rows)
        print("A", key, "p(old|lure) {:.3f} to {:.3f}".format(lo, hi))
    for key, d in out["part_b_model"].items():
        print("B", key, " ".join("{} z {:.2f} p(old|lure) {:.3f}-{:.3f} REC {:.3f}".format(
            k, v["z_repeat"], v["rows"][0]["old"]["lure"], v["rows"][1]["old"]["lure"], v["rows"][1]["rec"])
            for k, v in d.items()))


if __name__ == "__main__":
    main()
