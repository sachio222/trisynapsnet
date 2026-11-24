"""E12 check K1 on evaluation lists (list 0 of seeds 300 to 309) at every
declared end, whether or not that end was scored. For event_lo and event_hi
(run as cycle_lo and cycle_hi) K1 is the picture union's overlap.
Writes results/e12_k1_check.json."""

import importlib.util
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
spec = importlib.util.spec_from_file_location("t12", REPO / "scripts" / "make_e12_table.py")
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)

if __name__ == "__main__":
    import torch
    torch.set_num_threads(2)
    out = {e: T.checks(e) for e in ("picture_lo", "picture_hi")}
    # cycle ends: their own per-event overlap, with K1 taken from the picture runs above
    for e, u in (("cycle_lo", "picture_lo"), ("cycle_hi", "picture_hi")):
        codes = T.bh.Codes(T.bh.encode_split("evaluation"))
        layers = T.RUN.Layers(e)
        rows = []
        for seed in range(300, 310):
            _, study, _ = T.fm.build("evaluation", seed, 0, codes)
            rows.append(T.RUN.stage_report(layers, study, seed * 1000))
        own = [r["layer2"]["score"] for r in rows]
        k1 = out[u]["k1_scores"]
        out[e] = {"rows": rows, "layer2_score": T.T11.summarise(own), "k1_scores": k1,
                  "k1": T.T11.summarise(k1), "inside_all": all(0.07 <= s <= 0.19 for s in k1)}
    for e in ("picture_lo", "picture_hi"):
        out[e]["k1"] = T.T11.summarise(out[e]["k1_scores"])
    (REPO / "results" / "e12_k1_check.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({e: {"own": v["layer2_score"]["mean"], "k1": v["k1"]["mean"], "k1_sd": v["k1"]["std"],
                          "inside_all": v["inside_all"]} for e, v in out.items()}, indent=1))
