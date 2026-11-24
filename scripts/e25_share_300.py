"""E25 check: half-peak share per unit when the peak is taken over 300 images, the
number Rust and DiCarlo 2012 used, instead of all 1,000 (more images raise each unit's
peak and lower its share). Ten random 300-image subsets; reliable IT single units.

usage: python -I scripts/e25_share_300.py <assy_Li2026_Assembly.nc> <out.json>
"""
import json
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import e25_recorded_it as e  # noqa: E402


def main():
    R, meta = e.load(sys.argv[1])
    sets = e.unit_sets(meta)
    rng = np.random.default_rng(300)
    out = {}
    for name in ("SU_reliable", "SU_anterior_reliable", "MUA_reliable"):
        X = R[:, sets[name]].astype(np.float64)
        X = X[:, X.std(0) > 0]
        med, mean, sd, S = [], [], [], []
        for _ in range(10):
            Y = X[rng.choice(1000, 300, replace=False)]
            p = e.half_peak_code(Y).mean(0)
            med.append(np.median(p)); mean.append(p.mean()); sd.append(p.std(ddof=1))
            S.append(np.nanmean(e.lifetime_S(np.clip(Y, 0, None))))
        out[name] = {k: float(np.mean(v)) for k, v in
                     (("share_median", med), ("share_mean", mean), ("share_sd", sd), ("lifetime_S_mean", S))}
        print(name, out[name], flush=True)
    json.dump(out, open(sys.argv[2], "w"), indent=1)


if __name__ == "__main__":
    main()
