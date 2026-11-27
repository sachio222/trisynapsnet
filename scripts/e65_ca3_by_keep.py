"""E65 arithmetic on saved lists (results/e52_evaluation_*.json): CA3's recall overlap B by how much of its source's code a test item keeps, with and without the DG."""
import json
from pathlib import Path
from statistics import mean

RES = Path(__file__).resolve().parents[1] / "results"
EDGES = [0.0, 0.5, 0.6, 0.7, 0.76, 0.84, 0.92, 1.01]
out = {}
for cond in ("u0.07_T0.68", "u0.19_T0.68"):
    d = json.loads((RES / "e52_evaluation_{}.json".format(cond)).read_text())
    row = {}
    for arm in ("intact", "no_dg"):
        xs = [(L["T"][i], L[arm]["best_overlap"][i]) for L in d["lists"] for i, t in enumerate(L["types"]) if t == 1]
        rep = mean(L[arm]["best_overlap"][i] for L in d["lists"] for i, t in enumerate(L["types"]) if t == 0)
        foil = mean(L[arm]["best_overlap"][i] for L in d["lists"] for i, t in enumerate(L["types"]) if t == 2)
        bins = []
        for a, b in zip(EDGES, EDGES[1:]):
            g = [x[1] for x in xs if a <= x[0] < b]
            bins.append(round(mean(g), 3) if g else None)
        row[arm] = {"foil": round(foil, 3), "by_keep": bins, "exact_copy": round(rep, 3)}
        print(cond, arm, "foil", round(foil, 3), "| by keep", EDGES, bins, "| exact", round(rep, 3))
    out[cond] = row
(RES / "e65_ca3_by_keep.json").write_text(json.dumps(out, indent=1))
