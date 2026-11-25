"""E34 step 1: arithmetic and one list, before any model run (docs/e34_protocol.md).

Part A. The vision code's own statistics (background split): active share and the
        distribution of active values, which the synthetic entorhinal code copies so
        that E10's DG and CA3 gains still apply.
Part B. E33's MST lure pairs (ResNet-50 layer4) turned into a per-pair keep fraction
        s = (overlap - foil median) / (1 - foil median), clipped at 0, then scaled so
        that the mean over all 1,152 pairs equals each recorded end T (0.29, 0.41;
        E25, Jannuzi and colleagues 2026 IT units). Per bin: mean T and the input
        lure overlap phi_L = u + T (1 - u) at each unrelated end u (0.07, 0.19).
Part C. One synthetic list per condition (scripts/e34_inputs.py): measured unrelated
        overlap, lure overlap per bin, active share, against the targets.

    python -I scripts/e34_arithmetic.py --vision-cache <path to e8_vc_background.pt>

Writes results/e34_arithmetic.json.
"""

import argparse
import json
import statistics
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

import torch  # noqa: E402

import e34_inputs as inp  # noqa: E402
from trisynapsnet.model import entorhinal as ec  # noqa: E402

OUT = REPO / "results" / "e34_arithmetic.json"


def vision_stats(path):
    d = torch.load(path, weights_only=False)
    crow, val, dim = d["crow"], d["val"].double(), d["dim"]
    n = len(crow) - 1
    pos = val[val > 0]
    qs = torch.linspace(0, 1, 201, dtype=torch.float64)
    return {"items": n, "dim": dim, "active_share_mean": pos.numel() / (n * dim),
            "nonzero_share_mean": val.numel() / (n * dim),
            "negative_share_of_nonzero": (val < 0).double().mean().item(),
            "value_quantiles_201": torch.quantile(pos, qs).tolist(),
            "value_mean": pos.mean().item(), "value_sd": pos.std().item()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vision-cache", required=True)
    args = ap.parse_args()
    res = {"vision": vision_stats(args.vision_cache)}
    print("vision", {k: v for k, v in res["vision"].items() if k != "value_quantiles_201"})
    (REPO / "results" / "e34_value_quantiles.json").write_text(json.dumps(
        {"source": "E10 vision code, background split, active (positive) values",
         "active_share": res["vision"]["active_share_mean"],
         "quantiles_201": res["vision"]["value_quantiles_201"]}, indent=1))

    pairs = inp.mst_pairs()
    res["pairs"] = {"n": len(pairs), "layer": inp.LAYER, "foil_median": inp.FOIL_MEDIAN,
                    "s_mean": statistics.mean(p["s"] for p in pairs),
                    "s_clipped_at_0": sum(p["s"] == 0 for p in pairs)}
    res["bins"] = {}
    for T in inp.T_ENDS:
        tp = inp.keep_fractions(pairs, T)
        rows = {}
        for b in range(1, 6):
            v = [t for t, p in zip(tp, pairs) if p["bin"] == b]
            rows[b] = {"n": len(v), "T_mean": statistics.mean(v), "T_median": statistics.median(v),
                       "phi_L": {str(u): u + statistics.mean(v) * (1 - u) for u in inp.U_ENDS}}
        res["bins"][str(T)] = {"T_all_mean": statistics.mean(tp), "T_max": max(tp),
                               "clipped_at_cap": sum(t >= inp.T_CAP for t in tp), "per_bin": rows}
        print("T", T, {b: round(r["T_mean"], 3) for b, r in rows.items()})

    # Part C: one list per condition, measured
    res["one_list"] = {}
    for cond in inp.CONDITIONS:
        g = inp.ListInputs(cond, "background", 0, 0)
        S, X = g.study, g.test
        u_meas = ec.score(S > 0)
        types, bins, paired = g.lst["types"], g.bins, g.lst["paired"]
        lure_phi = {}
        for b in range(1, 6):
            v = [ec.pair_score(X[k], S[paired[k]]) for k in range(len(types))
                 if types[k] == 1 and bins[k] == b]
            lure_phi[b] = statistics.mean(v) if v else float("nan")
        want = {b: statistics.mean([g.target_phi[k] for k in range(len(types))
                                    if types[k] == 1 and bins[k] == b] or [float("nan")])
                for b in range(1, 6)}
        rep = statistics.mean(ec.pair_score(X[k], S[paired[k]]) for k in range(len(types))
                              if types[k] == 0)
        share = (S > 0).float().mean().item()
        res["one_list"][cond] = {"unrelated_measured": u_meas, "unrelated_target": g.u,
                                 "lure_phi_measured": lure_phi, "lure_phi_target": want,
                                 "repeat_phi": rep, "active_share": share,
                                 "value_mean": S[S > 0].mean().item()}
        print(cond, round(u_meas, 3), {b: (round(lure_phi[b], 3), round(want[b], 3)) for b in lure_phi},
              "share", round(share, 4))
    OUT.write_text(json.dumps(res, indent=1))
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
