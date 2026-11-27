"""E70 arithmetic (F4): the lure gradient when pairs are ranked by people's similarity ratings instead of the vision network.

The 32 rated Set 1 pairs (scripts/e69_pair_similarity.py) are ranked by mean
dissimilarity (younger raters, both samples averaged); each gets keep
T x (1 + 0.197 z), z the normal quantile of its similarity rank (the same rule
as qk.keep_recorded), so only the ORDER comes from the ratings. Each pair's
lure is drawn from saved E52 items at keep x R (R background reliability, E67);
answers by the two-question rule with E67's criteria; familiarity by the line
2.31 x (keep - 0.38) or proportional. Lures old by bin against people's 0.66,
0.52, 0.38, 0.30, 0.18 (all MST pairs; the 32 pairs are 6 or 7 per bin).

    python -I scripts/e70_rated_gradient.py
"""
import bisect
import json
import random
import re
import sys
from pathlib import Path
from statistics import NormalDist, mean

sys.path.insert(0, str(Path(__file__).resolve().parent))
import e67_background as e67  # noqa: E402

N = NormalDist()
ROOT = Path(__file__).resolve().parents[1]
REPS = 400


def main():
    rows = []
    for ln in (ROOT / "docs" / "sources" / "mst_pair_similarity.md").read_text().splitlines():
        m = re.match(r"\| (\d{3}) \| (\d) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|", ln)
        if m:
            rows.append({"pair": int(m.group(1)), "bin": int(m.group(2)), "dis": (float(m.group(3)) + float(m.group(5))) / 2})
    order = sorted(rows, key=lambda r: r["dis"])          # most similar first
    for i, r in enumerate(order):
        r["z"] = -N.inv_cdf((i + 0.5) / len(order))      # most similar gets the highest keep
    rng = random.Random(70)
    out = {}
    for cond in ("u0.07_T0.68", "u0.07_T0.59", "u0.19_T0.68"):
        T0 = float(cond.split("_T")[1])
        bg, ev = e67.items(cond, "background"), e67.items(cond, "evaluation")
        pool = sorted([x for x in bg + ev if x["t"] == 1] + [dict(x, T=1.0) for x in bg + ev if x["t"] == 0], key=lambda x: x["T"])
        keys = [x["T"] for x in pool]

        def draw(k):
            k = min(1.0, max(0.0, k))
            lo, hi = bisect.bisect_left(keys, k - 0.015), bisect.bisect_right(keys, k + 0.015)
            while hi - lo < 20:
                lo, hi = max(0, lo - 5), min(len(pool), hi + 5)
            return pool[rng.randrange(lo, hi)]
        fo = sorted(x["B"] for x in bg if x["t"] == 2)
        n = fo[int(len(fo) * (1 - 0.142 / 0.962))]
        res = {}
        for R in (1.0, 0.8):
            rep = [draw(1.0 if R >= 1 else min(0.99, R * (1 + 0.197 * N.inv_cdf(rng.random())))) for _ in range(2000)]
            s = sorted(x["sup"] for x in rep)[int(2000 * (1 - e67.A_REP))]
            for fam in ("line", "proportional"):
                old = {b: [] for b in range(1, 6)}
                for _ in range(REPS):
                    for r in rows:
                        T = min(0.99, T0 * (1 + 0.197 * r["z"]))
                        x = draw(T * R)
                        mu = max(0.0, 2.31 * (T - 0.38)) if fam == "line" else 0.68 * T / T0
                        if x["B"] <= n:
                            p = 0.0
                        else:
                            p = 1.0 if x["sup"] > s else 1 - N.cdf(e67.C - mu)
                        old[r["bin"]].append(p)
                res["R{}_{}".format(R, fam)] = [round(mean(old[b]), 3) for b in range(1, 6)]
                print(cond, "R", R, fam, "| lures old by bin", res["R{}_{}".format(R, fam)], flush=True)
        out[cond] = res
    print("people 0.66 0.52 0.38 0.30 0.18")
    (ROOT / "results" / "e70_rated_gradient.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
