"""E13 step 2, arithmetic on E10's scored file: how much of R1's lure signal
CA3 carries. For each arm of results/e10_evaluation_n128_d1_cand_p0.30.json
(seeds 300 to 309), M2 (closer lures above foils, lure sd), M3 (repeats above
foils, foil sd) and M4 (repeats above closer lures, lure sd) of R1, and the
correlation over closer lures between R1 and CA3 completion (intact arm).
Writes results/e13_arm_signal.json.
"""
import json
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[1]
rec = json.loads((REPO / "results" / "e10_evaluation_n128_d1_cand_p0.30.json").read_text())
out = {"arms": {}, "per_seed_corr": []}
arms = rec["arms"]
acc = {a: {"M2": [], "M3": [], "M4": []} for a in arms}
for seed, it in sorted(rec["per_seed"].items()):
    t = torch.tensor(it["types"])
    for a in arms:
        r = torch.tensor([float("nan") if x is None else x for x in it["signal"]["r1"][a]], dtype=torch.float64)
        rep, foil, lure = r[t == 0], r[t == 2], r[t == 3]
        acc[a]["M2"].append(((lure.mean() - foil.mean()) / lure.std()).item())
        acc[a]["M3"].append(((rep.mean() - foil.mean()) / foil.std()).item())
        acc[a]["M4"].append(((rep.mean() - lure.mean()) / lure.std()).item())
    r = torch.tensor(it["signal"]["r1"]["intact"], dtype=torch.float64)[t == 3]
    c = torch.tensor(it["ca3"]["intact"]["paired_overlap"], dtype=torch.float64)[t == 3]
    out["per_seed_corr"].append(torch.corrcoef(torch.stack([r, c]))[0, 1].item())
for a in arms:
    out["arms"][a] = {k: [torch.tensor(v).mean().item(), torch.tensor(v).std().item()] for k, v in acc[a].items()}
out["corr_r1_ca3_lures"] = [torch.tensor(out["per_seed_corr"]).mean().item(), torch.tensor(out["per_seed_corr"]).std().item()]
(REPO / "results" / "e13_arm_signal.json").write_text(json.dumps(out, indent=1))
for a, v in out["arms"].items():
    print("{:14s} M2 {:.2f} M3 {:.2f} M4 {:.2f}".format(a, v["M2"][0], v["M3"][0], v["M4"][0]))
print("corr R1 vs CA3 completion over closer lures", out["corr_r1_ca3_lures"])
