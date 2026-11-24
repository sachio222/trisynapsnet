"""E17: arithmetic on source values only (no model run).

1. Transfer ratio T = decrement after a related adapter / decrement after the
   identical adapter, from each source's own numbers:
   - Kaliukhovich, De Baene and Vogels 2013, Table 1 (spikes/s, adapter minus
     test), single units at morph distance 2 and multi-unit sites.
   - Kuravi and Vogels 2017, Results (median adaptation contrast indices
     AI = (A - T)/(A + T), converted to a decrement 1 - T/A = 2 AI / (1 + AI)).
   - Sawamura, Orban and Vogels 2006, Tables 1 to 3: regression intercept
     %AD at %RD = 0, so T = 1 - %AD / 100.
2. Kirwan and colleagues 2012, Table 2 (objects): equal-variance signal
   detection separations of targets and lures from foils, d' = z(old | x) -
   z(old | foil), and their ratio.
3. Kirwan target in the model: with the hippocampus removed, the cortical
   part must call lures old 0.26 above its foil rate. With picture-specific
   depression (foils keep their response), E12 gives a repeat shift R in foil
   sd (results/e12_shared_depression_solve.json, picture_lo, delta 0.44); a
   lure shifts by T x R. At the foil anchor (0.026 old) p(old | lure) =
   Phi(T R - z(0.974)). Solved for the T that gives foil + 0.26, and the
   excess at the recorded ends of T.

Writes results/e17_transfer_arithmetic.json.
"""

import json
import os
from statistics import NormalDist

N = NormalDist()
z = N.inv_cdf
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ratio(a, b):
    return a / b


def dec_from_ai(ai):
    return 2 * ai / (1 + ai)


out = {}

# 1. Kaliukhovich 2013 Table 1
k = {
    "sua_P": {"adapter": 49.10, "identical": 14.38, "related": 9.23},
    "sua_L": {"adapter": 33.71, "identical": 8.37, "related": 6.19},
    "mua_P": {"adapter": 59.27, "identical": 12.85, "related": 3.16},
    "mua_L": {"adapter": 50.03, "identical": 8.15, "related": 3.30},
}
out["kaliukhovich2013"] = {
    key: {
        "decrement_identical": v["identical"] / v["adapter"],
        "decrement_related": v["related"] / v["adapter"],
        "T": ratio(v["related"], v["identical"]),
    }
    for key, v in k.items()
}

# 1. Kuravi and Vogels 2017, position test
kv = {"adapter_300ms": (0.18, 0.12), "adapter_3000ms": (0.24, 0.05)}
out["kuravi2017_position"] = {
    key: {
        "decrement_same_position": dec_from_ai(s),
        "decrement_other_position": dec_from_ai(d),
        "T": dec_from_ai(d) / dec_from_ai(s),
    }
    for key, (s, d) in kv.items()
}
out["kuravi2017_repeat_decrement_ai_0.21"] = dec_from_ai(0.21)

# 1. Sawamura 2006 intercepts (%AD at %RD = 0)
saw = {
    "test1_first_vs_second_ranges": [53, 62],
    "test1_adapting_neurons": [61, 62],
    "test2_ranges": [71, 83],
}
out["sawamura2006_T"] = {key: [1 - hi / 100, 1 - lo / 100] for key, (lo, hi) in saw.items()}

# 2. Kirwan 2012 Table 2, objects
kir = {
    "patients": {"target": 0.80, "lure": 0.54, "foil": 0.28},
    "controls": {"target": 0.91, "lure": 0.46, "foil": 0.25},
}
kout = {}
for g, r in kir.items():
    dt = z(r["target"]) - z(r["foil"])
    dl = z(r["lure"]) - z(r["foil"])
    kout[g] = {
        "lure_minus_foil": r["lure"] - r["foil"],
        "target_minus_foil": r["target"] - r["foil"],
        "d_target": dt,
        "d_lure": dl,
        "lure_over_target": dl / dt,
    }
out["kirwan2012_objects"] = kout

# 3. Kirwan target in the model (E12 path, picture_lo)
e12 = json.load(open(os.path.join(HERE, "results", "e12_shared_depression_solve.json")))
R, R_sd = e12["summary"]["repeat_shift"]
u = e12["unrelated"] if isinstance(e12["unrelated"], float) else None
foil = 0.026
zc = z(1 - foil)
target_excess = 0.26
need_shift = zc + z(foil + target_excess)
T_need = need_shift / R


def excess(T, rep=R):
    return N.cdf(T * rep - zc) - foil


# repeat shift that gives patients' hit rate 0.80 at the foil anchor
R_hit080 = zc + z(0.80)
T_ends = {"low_0.17": 0.17, "kirwan_ratio_0.48": kout["patients"]["lure_over_target"], "high_0.74": 0.74}
out["model_kirwan_target"] = {
    "repeat_shift_R": [R, R_sd],
    "foil_anchor": foil,
    "needed_lure_shift_sd": need_shift,
    "T_needed_at_R": T_need,
    "e12_linear_rule_T_at_C1": None,
    "excess_at_T_R": {k2: excess(v) for k2, v in T_ends.items()},
    "R_for_hit_0.80": R_hit080,
    "T_needed_at_R_hit_0.80": need_shift / R_hit080,
    "excess_at_T_R_hit_0.80": {k2: excess(v, R_hit080) for k2, v in T_ends.items()},
}
# E12's linear rule (o - u)/(1 - u) at C1 overlap 0.297, u 0.155
T_lin = (0.297 - 0.155) / (1 - 0.155)
out["model_kirwan_target"]["e12_linear_rule_T_at_C1"] = T_lin
out["model_kirwan_target"]["excess_e12_linear_rule"] = excess(T_lin)

with open(os.path.join(HERE, "results", "e17_transfer_arithmetic.json"), "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1))
