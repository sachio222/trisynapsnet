"""Print E27 tables from results/e27_response_window.json, plus growth fits within viewing.
usage: python -I scripts/e27_tables.py results/e27_response_window.json
"""
import json
import sys

import numpy as np

r = json.load(open(sys.argv[1]))
for kind in ("fam", "lure"):
    for m in ("FR", "VE", "FV"):
        b = r[kind][m]
        print("\n=====", kind, m, b["info"]["units"], "units", "tmax", b["info"]["tmax_ms"],
              "reach q", {k: round(v) for k, v in b["info"]["reach_ms_quantiles"].items()},
              "RT q", {k: round(v) for k, v in b["info"]["rt_quantiles_files_clock"].items()})
        print(" coverage", {T: (round(c["novel"], 3), round(c["other"], 3)) for T, c in b["info"]["coverage"].items()
                            if 500 <= int(T) <= 1200})
        for fam in ("cumulative_from_0", "cumulative_from_100", "sliding_100", "sliding_200"):
            print(" --", fam)
            for w in b[fam]:
                s = "  %4d-%4d  N %.2f  d %.3f [%.3f %.3f]  z %.2f [%.2f %.2f]  within %.2f  rho %.1f/%.1f" % (
                    w["a"], w["b"], w["mean_novel"], w["d"], *w["d_ci95"], w["z_pooled"], *w["z_pooled_ci95"],
                    w["z_within_mean"], w["rho_median"], w["rho_sum"])
                if "most_similar_third" in w:
                    t = w["most_similar_third"]
                    s += "  | third d %.3f z %.2f within %.2f" % (t["d"], t["z_pooled"], t["z_within_mean"])
                print(s)

print("\n===== growth of pooled repeat z with window length, cumulative from 0 and from 100")
for m in ("FR", "VE", "FV"):
    for fam in ("cumulative_from_0", "cumulative_from_100"):
        rows = r["fam"][m][fam]
        for lo, hi, label in ((300, 500, "viewing 300-500"), (300, 10000, "all to tmax")):
            sel = [w for w in rows if lo <= w["b"] <= hi]
            if len(sel) < 2:
                continue
            L = np.array([w["b"] - w["a"] for w in sel], float)
            z = np.array([w["z_pooled"] for w in sel])
            bexp = np.polyfit(np.log(L), np.log(z), 1)[0] if np.all(z > 0) else float("nan")
            print(m, fam, label, "lengths", L.astype(int).tolist(), "z", np.round(z, 3).tolist(),
                  "power b %.2f" % bexp, "z/sqrt(len)", np.round(z / np.sqrt(L) * 10, 3).tolist())
