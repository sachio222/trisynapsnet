"""E11b diagnostic, before any E11b run: cross-adaptation against response
share, in the paradigm of Sawamura, Orban and Vogels 2006.

Background seed 410, list 0 (unused by any results file). For each
response share s on the grid of scripts/e11b_backward_solve.py (eta from
results/e11b_backward_solve.json), 200 random pairs of the list's study
drawings A, B, each from initial weights: the loss of A's response after
one viewing of B over its loss after one viewing of A, summed over
familiarity cells that respond to both with a response difference of at
most 20%. Recorded: 0.17 to 0.47 for an equally effective adapter one
picture back (computed from Sawamura and colleagues' %AD intercepts,
results/source_data/e11b_sources.json). Also E11's rule for comparison.

Writes results/e11b_specificity_solve.json and .md.
"""

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import familiarity as fm  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402
from trisynapsnet.model import perirhinal as pr  # noqa: E402

SEED, PAIRS, RD_MAX = 410, 200, 0.2
OUT = REPO / "results" / "e11b_specificity_solve"
RECORDED = (0.17, 0.47)


def run(codes, study, s, eta):
    a = fm.SETTINGS["anchor"]
    m = pr.Perirhinal(codes.dim, pr.cell_count(codes.dim, a["ratio"]), a["share"],
                      pr.half_up(a["k_share"] * codes.dim),
                      seed=rc.derive("e11 perirhinal", SEED * 1000), response_share=s)
    g = torch.Generator().manual_seed(rc.derive("e11b pairs", SEED))
    same = cross = 0.0
    cells, ratios = 0, []
    for _ in range(PAIRS):
        i, j = torch.randperm(len(study), generator=g)[:2].tolist()
        r = pr.cross_adaptation(m, study[i], study[j], eta, RD_MAX)
        same += r["same_loss"]
        cross += r["cross_loss"]
        cells += r["cells"]
        if r["cells"] > 0 and r["same_loss"] > 0:
            ratios.append(r["ratio"])
    t = torch.tensor(ratios, dtype=torch.float64)
    return {"eta": eta, "pooled_ratio": cross / same if same > 0 else float("nan"),
            "median_pair_ratio": t.median().item() if len(t) else float("nan"),
            "pairs_with_cells": len(ratios), "mean_cells_per_pair": cells / PAIRS}


def main():
    torch.set_num_threads(2)
    codes = bh.Codes(bh.encode_split("background"))
    _, study, _ = fm.build("background", SEED, 0, codes)
    grid = json.loads((REPO / "results" / "e11b_backward_solve.json").read_text())
    res = {}
    for s, row in grid.items():
        res[s] = run(codes, study, float(s), row["eta"])
        print(s, json.dumps(res[s]), flush=True)
    phys = json.loads((REPO / "results" / "e11_physiology.json").read_text())
    res["E11 rule"] = run(codes, study, None, phys["settings"]["anchor"]["eta"])
    print("E11 rule", json.dumps(res["E11 rule"]), flush=True)
    OUT.with_suffix(".json").write_text(json.dumps(res, indent=1))
    L = ["# E11b diagnostic: cross-adaptation against response share", "",
         "Built by `scripts/e11b_specificity_solve.py`, before any E11b run. Background seed 410, list 0; "
         "{} random pairs of study drawings, each from initial weights; familiarity cells responding to both "
         "drawings within 20% of each other. Ratio: loss of A's response after one viewing of B over its loss "
         "after one viewing of A. Recorded for an equally effective adapter one picture back: {} to {} "
         "(Sawamura, Orban and Vogels 2006, computed from their %AD intercepts).".format(PAIRS, *RECORDED), "",
         "| response share s | η | pooled ratio | median pair ratio | pairs with cells | cells per pair | "
         "inside the recorded range |", "|---|---|---|---|---|---|---|"]
    for s, r in res.items():
        inside = RECORDED[0] <= r["pooled_ratio"] <= RECORDED[1]
        L.append("| {} | {:.4g} | {:.3f} | {:.3f} | {} | {:.1f} | {} |".format(
            s, r["eta"], r["pooled_ratio"], r["median_pair_ratio"], r["pairs_with_cells"],
            r["mean_cells_per_pair"], "inside" if inside else "outside"))
    OUT.with_suffix(".md").write_text("\n".join(L) + "\n")
    print("Wrote", OUT.with_suffix(".md"))


if __name__ == "__main__":
    main()
