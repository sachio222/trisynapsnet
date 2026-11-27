"""E60: the DG support signal of saved lures by how much of the source's code they keep (results/e52_evaluation_*.json)."""
import json
from pathlib import Path
from statistics import mean

RES = Path(__file__).resolve().parents[1] / "results"
EDGES = [0.0, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 1.01]
out = {}
for cond in ("u0.07_T0.68", "u0.19_T0.68", "u0.07_T0.59", "u0.19_T0.59"):
    d = json.loads((RES / "e52_evaluation_{}.json".format(cond)).read_text())
    xs = [(L["T"][i], L["intact"]["support"][i], L["intact"]["best_overlap"][i]) for L in d["lists"] for i, t in enumerate(L["types"]) if t == 1]
    rep = mean(L["intact"]["support"][i] for L in d["lists"] for i, t in enumerate(L["types"]) if t == 0)
    rows = []
    for a, b in zip(EDGES, EDGES[1:]):
        g = [x for x in xs if a <= x[0] < b]
        if g:
            rows.append({"keep": [a, b], "n": len(g), "support": round(mean(x[1] for x in g), 4), "B": round(mean(x[2] for x in g), 3)})
    out[cond] = {"exact_repeat_support": round(rep, 4), "rows": rows}
    print(cond, "exact repeats", round(rep, 3), " | ".join("{}-{} n{} sup {:.3f}".format(r["keep"][0], r["keep"][1], r["n"], r["support"]) for r in rows))
(RES / "e60_curve.json").write_text(json.dumps(out, indent=1))
