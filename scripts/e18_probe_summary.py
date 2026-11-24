"""E18 probe: summary numbers from the probe files (no run).
Writes results/e18_probe_summary.json."""
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1] / "results"
sc = json.loads((R / "e18_scores_probe.json").read_text())
out = {}
for d in ("d0.13", "d0.21"):
    fe = json.loads((R / "e18_fam_evaluation_{}_probe.json".format(d)).read_text())
    it = fe["per_seed"]["300"]
    t, f = it["types"], it["f"][d]
    kept = {}
    for name, code in (("repeat", 0), ("foil", 2), ("closer lure", 3)):
        a = sum(x for x, y in zip(f["fam_after"], t) if y == code)
        n = sum(x for x, y in zip(f["fam_naive"], t) if y == code)
        kept[name] = a / n
    silent = {name: sum(1 for x, y in zip(f["fam_after"], t) if y == code and x == 0) / t.count(code)
              for name, code in (("repeat", 0), ("foil", 2), ("closer lure", 3))}
    e = sc["ends"][d]
    cells = {}
    for k, c in e["cells"].items():
        if "foil anchor" not in k:
            continue
        g = lambda arm, key: c[arm][key]["mean"]  # noqa: E731
        cells[k] = {"no_hippocampus": {"lure_old": g("no_hippocampus", "lure old"), "foil_old": g("no_hippocampus", "foil old"),
                                       "repeat_old": g("no_hippocampus", "repeat old"),
                                       "lure_excess": g("no_hippocampus", "lure old") - g("no_hippocampus", "foil old")},
                    "intact": {"rec": g("intact", "rec"), "ldi": g("intact", "ldi"), "lure_old": g("intact", "lure old"),
                               "foil_old": g("intact", "foil old")}}
    ha = e["hippocampus_alone"]
    out[d] = {"T": e["T"], "delta_cell": e["delta_cell"], "kept_after_list": kept, "silent_share_after_list": silent,
              "study_log": [x for x in e["lists_log"] if x["seed"] == 300],
              "hippocampus_alone": {k: ha[k]["mean"] for k in ("rec", "ldi", "lure old", "foil old")},
              "cells": cells}
(R / "e18_probe_summary.json").write_text(json.dumps(out, indent=1))
print(json.dumps({d: {k: v for k, v in o.items() if k != "cells"} for d, o in out.items()}, indent=1))
for d, o in out.items():
    for k, c in o["cells"].items():
        print(d, k, json.dumps(c))
