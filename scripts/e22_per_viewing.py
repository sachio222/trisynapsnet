"""E22 part 1: per-viewing depression from perirhinal LTD protocols and TE
firing during a picture (docs/e22_protocol.md). Arithmetic only.

    python scripts/e22_per_viewing.py      writes results/e22_per_viewing.json

Every input is a number a named source states; locations are in
results/source_data/e22_sources.json.
"""

import importlib.util
import json
import math
from pathlib import Path
from statistics import NormalDist

REPO = Path(__file__).resolve().parents[1]
RESULTS = REPO / "results"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# LTD protocols: depression D (fraction of baseline lost) at its stated mean and
# mean -/+ stated spread, and pulse count P.
PROTOCOLS = {
    "massey2008_field_5Hz": {"P": 3000, "D": (0.13, 0.17, 0.21),
                             "how": "field EPSP, 5 Hz for 10 min, 28-30 C, 17 +/- 4% (n = 10)"},
    "griffiths2008_wholecell_1Hz_-40mV": {"P": 200, "D": (0.48, 0.54, 0.60),
                                          "how": "whole-cell, 200 stimuli at 1 Hz paired with -40 mV, 20-25 C, "
                                                 "to 46 +/- 6% of baseline (n = 9)"},
    "cho2001_wholecell_1Hz_-40mV_0.5mM_EGTA": {"P": 200, "D": (0.32, 0.40, 0.48),
                                               "how": "whole-cell, 200 stimuli at 1 Hz, -40 mV, 0.5 mM EGTA, "
                                                      "28-30 C, -40 +/- 8% (n = 4)"},
    "cho2001_wholecell_1Hz_-70mV_0.5mM_EGTA": {"P": 200, "D": (0.31, 0.39, 0.47),
                                               "how": "whole-cell, 200 stimuli at 1 Hz, -70 mV, 0.5 mM EGTA, "
                                                      "-39 +/- 8% (n = 4)"},
}
# Beside the range only: the largest LTD in Cho 2001's EGTA series (2 mM, -56 +/- 7%).
CHO_MAX = {"P": 200, "D": (0.49, 0.56, 0.63)}

# Responsive IT cells, mean response to a picture (spikes/s), with window.
RATES = {
    "sawamura2006_A": 52.0, "sawamura2006_B": 47.0, "sawamura2006_C": 12.0,   # 60-360 ms, 169 (159) cells
    "kaliukhovich2013_SUA_P": 49.1, "kaliukhovich2013_SUA_L": 33.71,          # 50-350 ms, 80 cells
    "mruczek2012_excitatory_best": 24.0,                                     # most effective stimulus
}
RATE_ENDS = (12.0, 53.0)   # Sawamura 2006: C in adaptation test 1 (12), A in the search test (53)
T_VIEW = 2.0               # s, the model's picture (E12); 2-3 s in human studies (Meyer and Rust 2018)
NEED_E18 = 0.014
PLASTIC_SHARE = 0.25
DVS = (6.4, 10.4)


def geometric(D, P, n):
    return 1 - (1 - D) ** (n / P)


def linear(D, P, n):
    return min(1.0, D * n / P)


def main():
    e20 = _load("e20_selectivity", "e20_selectivity.py")
    n_ends = tuple(r * T_VIEW for r in RATE_ENDS)
    rows = {}
    for k, p in {**PROTOCOLS, "cho2001_max_2mM_EGTA (beside)": CHO_MAX}.items():
        r = {"P": p["P"], "D": p["D"], "per_pulse_geometric": [1 - (1 - D) ** (1 / p["P"]) for D in p["D"]],
             "per_pulse_linear": [D / p["P"] for D in p["D"]], "per_viewing": {}}
        for n in n_ends:
            r["per_viewing"]["n{:g}".format(n)] = {"geometric": [geometric(D, p["P"], n) for D in p["D"]],
                                                   "linear": [linear(D, p["P"], n) for D in p["D"]]}
        rows[k] = r
    vals = []
    for k, r in rows.items():
        if "beside" in k:
            continue
        for v in r["per_viewing"].values():
            vals += v["geometric"] + v["linear"]
    lo, hi = min(vals), max(vals)
    # ends as reported: geometric form at the extreme protocol and rate
    lo_g = geometric(PROTOCOLS["massey2008_field_5Hz"]["D"][0], 3000, n_ends[0])
    hi_g = geometric(PROTOCOLS["griffiths2008_wholecell_1Hz_-40mV"]["D"][2], 200, n_ends[1])
    field = [geometric(D, 3000, n) for D in PROTOCOLS["massey2008_field_5Hz"]["D"] for n in n_ends]
    pairing = [geometric(D, p["P"], n) for k, p in PROTOCOLS.items() if "wholecell" in k for D in p["D"] for n in n_ends]
    # repetition-suppression check: grand-mean drop at 1-back = 0.25 g(d)
    rs = {}
    for name, d in (("low", lo_g), ("high", hi_g), ("need_e18", NEED_E18), ("slice_13", 0.13), ("slice_21", 0.21)):
        rs[name] = {"d": d, **{"dv{}".format(dv): {"g_fam": e20.g_drop(d, dv),
                                                  "grand_mean": PLASTIC_SHARE * e20.g_drop(d, dv)} for dv in DVS}}
    # d whose grand-mean drop is 0.11 (needed, not run)
    need_rs = {}
    for dv in DVS:
        a, b = 1e-6, 0.999
        for _ in range(80):
            m = math.sqrt(a * b)
            if PLASTIC_SHARE * e20.g_drop(m, dv) < 0.11:
                a = m
            else:
                b = m
        need_rs["dv{}".format(dv)] = a
    nd = NormalDist()
    z = {"z_R": nd.inv_cdf(0.80) - nd.inv_cdf(0.28), "z_L": nd.inv_cdf(0.54) - nd.inv_cdf(0.28)}
    z["T"] = z["z_L"] / z["z_R"]
    out = {"t_view_s": T_VIEW, "rate_ends_spikes_per_s": RATE_ENDS, "rates": RATES, "n_ends": n_ends,
           "protocols": {k: p["how"] for k, p in PROTOCOLS.items()}, "rows": rows,
           "range_all_forms": [lo, hi], "range_geometric_ends": [lo_g, hi_g],
           "field_ltd_range": [min(field), max(field)], "pairing_ltd_range": [min(pairing), max(pairing)],
           "need_e18_beside": NEED_E18, "repetition_suppression": rs,
           "d_for_grand_mean_0.11_needed_not_run": need_rs, "kirwan_need": z}
    (RESULTS / "e22_per_viewing.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ("n_ends", "range_all_forms", "range_geometric_ends", "field_ltd_range",
                                          "pairing_ltd_range", "d_for_grand_mean_0.11_needed_not_run",
                                          "kirwan_need")}, indent=1))
    for k, v in rs.items():
        print(k, "d {:.5f}".format(v["d"]), {dv: round(v[dv]["grand_mean"], 5) for dv in ("dv6.4", "dv10.4")})


if __name__ == "__main__":
    main()
