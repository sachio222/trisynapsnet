"""E36 quick look (not the protocol run): the model with lures at the recorded IT spread of
keep fractions, E35's variants (base, dentate drive at recall x0.2), two probe lists and two
background lists per condition, intact arm. Answers are scored by e36_quick_score.py.

Recorded spread: each MST pair keeps its ResNet-50 rank (so bins keep their order), and its
keep fraction is mean T x (1 + 0.197 z), z the normal quantile of its rank; 0.197 is monkey
2's sd across pairs over the mean (Jannuzi and colleagues 2026 via E25 thirds), a lower bound.

    python -I scripts/e36_quick.py --variant mr0.2 --cond u0.07_T0.41
"""

import argparse
import json
import sys
from pathlib import Path
from statistics import NormalDist

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

import e34_inputs as inp  # noqa: E402
import e35_probe as pr  # noqa: E402

REL_SD = 0.062 / 0.315
RESULTS = REPO / "results"


def keep_recorded(pairs, T):
    n = len(pairs)
    order = sorted(range(n), key=lambda i: pairs[i]["s"])
    out = [0.0] * n
    nd = NormalDist()
    for r, i in enumerate(order):
        z = nd.inv_cdf((r + 0.5) / n)
        out[i] = min(inp.T_CAP, max(0.0, T * (1 + REL_SD * z)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant", required=True, choices=["base", "mr0.2"])
    ap.add_argument("--cond", required=True, choices=inp.CONDITIONS)
    ap.add_argument("--threads", type=int, default=3)
    a = ap.parse_args()
    inp.keep_fractions = keep_recorded
    v = pr.VARIANTS[a.variant]
    cfg, base = pr.e34.setup(a.threads)
    pr.e34.ARMS[:] = ["intact"]
    u = inp.parse(a.cond)[0]
    pairs = inp.mst_pairs()
    rec = {"variant": a.variant, "condition": a.cond, "rel_sd": REL_SD, "lists": []}
    with pr.patched(v), pr.sc.registered(pr.e34.ARM_INDEX) as (name, _s):
        gains = pr.gains_for(name, base, a.variant, u)
        for split, seed, i in (("probe", 0, 0), ("probe", 1, 0), ("background", 0, 0), ("background", 0, 1)):
            out = pr.e34.one_list(a.cond, split, seed, i, cfg, gains, name, pairs)
            out["split"] = split
            rec["lists"].append(out)
            print(a.variant, a.cond, split, seed, i, "{:.0f} s".format(out["seconds"]), flush=True)
    p = RESULTS / "e36_quick_{}_{}.json".format(a.variant, a.cond)
    p.write_text(json.dumps(rec))
    print("Wrote", p)


if __name__ == "__main__":
    main()
