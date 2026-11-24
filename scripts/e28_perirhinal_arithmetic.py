"""E28: perirhinal single-exposure decrements (read from full-text sources, results/source_data/e28_sources.json)
in E26's separation arithmetic. See docs/e28_protocol.md. Arithmetic only; no model or module run.

Steps
1. Perirhinal population decrement d_PRh = share with a significant decrement x their typical decrement.
2. Equal-weight recorded IT sum rescaled to d: z = z_IT * d / d_IT (E26, 300-500 ms); needed d for 1.42.
3. Decrement held over a counting window T: z = z(200 ms) * sqrt(T / 200 ms); needed T for 1.42.
4. E26's module separation (Triple-N half-peak code, E26 lists and seeds) at the d candidates, with
   recorded noise rho = 4.4 and rho scaled to longer windows; lures as T x repeats.

usage: python -I scripts/e28_perirhinal_arithmetic.py <assy_Li2026_Assembly.nc> <e26_invivo_suppression.json> <out.json>
The data file is read where it was downloaded and is never committed.
"""
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e26_model_separation import SEED, SEED_LISTS, T_RANGE, load, run  # noqa: E402

NEED_R, NEED_L = 1.42, 0.68  # Kirwan and colleagues 2012, patients' familiarity
T0 = 200.0  # ms, E26 counting window (300-500 ms)

# Step 1 inputs (sources file): share of visually responsive neurons with a significant first-repeat
# decrement, and the typical size of that decrement in those neurons.
SIZE_FAHY = 0.5  # Fahy, Riches and Brown 1993, Discussion: "typically 50%"
SHARES = {
    "perirhinal_Fahy1993": 51 / 552,
    "lateral_entorhinal_Fahy1993": 8 / 58,
    "TE1_Fahy1993": 23 / 161,
    "TE2_Fahy1993": 9 / 54,
    "anterior_ventral_IT_Li1993_3_intervening": 13 / 72,
    "perirhinal_passive_Thome2012": 2 / 67,
}


def main():
    path, sup_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    sup = json.load(open(sup_path))
    out = {"needs": {"repeat": NEED_R, "lure": NEED_L}, "step1": {}, "step2": {}, "step3": {}, "step4": {}}

    # Step 1
    dprh = {k: {"share": s, "d_pop": s * SIZE_FAHY} for k, s in SHARES.items()}
    out["step1"] = dprh
    cand = {"PRh_passive_0.015": 0.5 * 2 / 67, "PRh_Fahy_0.046": 0.5 * 51 / 552, "aIT_Li_0.090": 0.5 * 13 / 72}

    # Step 2: IT values from E26 (300-500 ms)
    it = {}
    for m in ("FR", "VE", "FV"):
        f = sup["fam"][m]["300_500ms"]
        ew = f["eq_weight_raw"]
        it[m] = {"d": f["d_pooled"], "z_pooled": ew["pooled"], "z_within": ew["within_session_mean"]}
    out["it_e26"] = it
    for m, v in it.items():
        row = {"d_needed_pooled": v["d"] * NEED_R / v["z_pooled"],
               "d_needed_within_session": v["d"] * NEED_R / v["z_within"], "z_at": {}}
        for name, d in cand.items():
            row["z_at"][name] = {"pooled": v["z_pooled"] * d / v["d"], "within": v["z_within"] * d / v["d"]}
        out["step2"][m] = row

    # Step 3: window needed if the decrement is held at full size over T
    for m, v in it.items():
        row = {}
        for name, d in {**cand, "IT_own_d": v["d"]}.items():
            z0 = v["z_pooled"] * d / v["d"]
            zw = v["z_within"] * d / v["d"]
            row[name] = {"T_needed_ms_pooled": T0 * (NEED_R / z0) ** 2 if z0 > 0 else None,
                         "T_needed_ms_within": T0 * (NEED_R / zw) ** 2 if zw > 0 else None,
                         "z_pooled_at_1000ms": z0 * math.sqrt(1000 / T0),
                         "z_pooled_at_2000ms": z0 * math.sqrt(2000 / T0),
                         "z_within_at_1000ms": zw * math.sqrt(1000 / T0),
                         "z_within_at_2000ms": zw * math.sqrt(2000 / T0),
                         "lure_pooled_at_1000ms_T": [t * z0 * math.sqrt(1000 / T0) for t in T_RANGE],
                         "lure_pooled_at_2000ms_T": [t * z0 * math.sqrt(2000 / T0) for t in T_RANGE]}
        out["step3"][m] = row

    # Step 4: E26 module separation
    X = load(path)
    lr = np.random.default_rng(SEED_LISTS)
    lists = {30: [lr.choice(1000, 30, replace=False) for _ in range(20)],
             128: [lr.choice(1000, 128, replace=False) for _ in range(10)]}
    ds = sorted({round(d, 6) for d in cand.values()} | {round(it[m]["d"], 6) for m in it})
    rho_med = sup["fam"]["FV"]["300_500ms"]["noise"]["rho_noise_over_signal"]["median"]
    rng = np.random.default_rng(SEED)
    out["step4"] = {"units": int(X.shape[1]), "d_values": ds, "T_range": T_RANGE, "conditions": {}}
    # Reproduction check: E26 drew its per-unit rho sample before its first noisy run, so the same
    # draw is made here and E26's lists (10 at L 30, 5 at L 128) are used for this first condition.
    rng.choice(np.array(sup["rho_main_window"]["FV"]), X.shape[1], replace=True)
    rep = {}
    for L, ls in lists.items():
        rep["L{}".format(L)] = run(X, ls[:10] if L == 30 else ls[:5], rng, ds, rho_med)
    out["step4"]["reproduce_e26_rho_median"] = rep
    print("reproduce", {k: round(v["z_R_mean"], 3) for k, v in rep["L30"].items()}, flush=True)
    # Main conditions: all of E26's lists (20 at L 30, 10 at L 128) to halve the Monte Carlo error.
    conds = [("rho_4.40_recorded_200ms", rho_med),
             ("rho_2.00", 2.0),
             ("rho_1.00", 1.0),
             ("rho_0.88_1000ms_scaled", rho_med * T0 / 1000),
             ("rho_0.44_2000ms_scaled", rho_med * T0 / 2000),
             ("rho_0.25", 0.25),
             ("noiseless", None)]
    for name, rho in conds:
        out["step4"]["conditions"][name] = {"rho": rho}
        for L, ls in lists.items():
            r = run(X, ls, rng, ds, rho)
            out["step4"]["conditions"][name]["L{}".format(L)] = r
            print(name, L, {k: round(v["z_R_mean"], 3) for k, v in r.items()}, flush=True)
        json.dump(out, open(out_path, "w"), indent=1)
    json.dump(out, open(out_path, "w"), indent=1)


if __name__ == "__main__":
    main()
