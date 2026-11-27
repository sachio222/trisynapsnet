"""E59 chain arithmetic on saved lists (results/e38_evaluation_*.json): what removing 57% of CA1 costs the model's own CA1 signal.

The signal is the match between a test picture's entorhinal code and the code CA1
returns (r1). Discriminability from foils (difference of means over the pooled
sd) and its ratio, lesioned over intact, set beside the CA1 patient's 0.72
(targets) and 0.58 (lures) and beside sqrt(0.43) = 0.66 (results/e58.md).

    python -I scripts/e59_ca1_signal.py
"""
import json
import math
from pathlib import Path
from statistics import mean, pstdev

RES = Path(__file__).resolve().parents[1] / "results"
out = {}
for cond in ("u0.07_T0.68", "u0.19_T0.68", "u0.07_T0.59", "u0.19_T0.59"):
    d = json.loads((RES / "e38_evaluation_{}.json".format(cond)).read_text())
    row = {"lists": len(d["lists"])}
    for arm in ("intact", "ca1_partial"):
        x = {t: [v for L in d["lists"] for v, ty in zip(L["r1"][arm], L["types"]) if ty == t] for t in (0, 1, 2)}
        dp = lambda a, b: (mean(a) - mean(b)) / math.sqrt((pstdev(a) ** 2 + pstdev(b) ** 2) / 2)
        row[arm] = {"mean": {n: round(mean(x[t]), 3) for t, n in ((0, "target"), (1, "lure"), (2, "foil"))},
                    "sd": {n: round(pstdev(x[t]), 3) for t, n in ((0, "target"), (1, "lure"), (2, "foil"))},
                    "dprime": {"target": round(dp(x[0], x[2]), 2), "lure": round(dp(x[1], x[2]), 2)}}
    row["ratio"] = {k: round(row["ca1_partial"]["dprime"][k] / row["intact"]["dprime"][k], 3) for k in ("target", "lure")}
    out[cond] = row
    print(cond, json.dumps(row))
(RES / "e59_ca1_signal.json").write_text(json.dumps(out, indent=1))
