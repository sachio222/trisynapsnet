"""E39 arithmetic, before any run: what each route into CA1 returns, from E37's saved lists.

In the model, intact CA1 at recall is driven by CA3 alone; in the no-CA3 arm it is driven
by its direct entorhinal (EC3) input alone. This tabulates the hippocampal signal (cosine
of the entorhinal code with the code CA1 returns) by item type and by a lure's keep, for
the intact arm and the arms without CA3, without DG and without recurrent synapses, and
how well each arm's signal separates repeats from lures and lures from foils (area under
the ROC curve).

    python -I scripts/e39_arms.py

Writes results/e39_arms.json.
"""

import json
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
RES = REPO / "results"
ARMS = ("intact", "no_ca3", "no_dg", "no_recurrent", "ca1_partial")
EDGES = [0.0, 0.2, 0.3, 0.4, 0.5, 0.7]


def auc(a, b):
    """P(a random a exceeds a random b)."""
    x = np.concatenate([a, b])
    r = x.argsort().argsort() + 1.0
    return float((r[:len(a)].sum() - len(a) * (len(a) + 1) / 2) / (len(a) * len(b)))


def main():
    out = {}
    for u in ("0.07", "0.19"):
        ls = []
        for T in ("0.41", "0.29"):
            ls += json.loads((RES / "e37_evaluation_u{}_T{}.json".format(u, T)).read_text())["lists"]
        cat = lambda f: np.array(sum([list(f(x)) for x in ls], []), dtype=float)
        ty, T = cat(lambda x: x["types"]), cat(lambda x: x["T"])
        out[u] = {}
        print("overlap", u)
        for arm in ARMS:
            r = cat(lambda x: x["r1"][arm])
            rep, lure, foil = r[ty == 0], r[ty == 1], r[ty == 2]
            row = {"repeat_median": float(np.median(rep)), "repeat_p05": float(np.quantile(rep, 0.05)),
                   "foil_median": float(np.median(foil)), "foil_p95": float(np.quantile(foil, 0.95)),
                   "lure_median_by_keep": [], "auc_repeat_over_lure": auc(rep, lure),
                   "auc_lure_over_foil": auc(lure, foil),
                   "corr_signal_keep": float(np.corrcoef(lure, T[ty == 1])[0, 1])}
            for lo, hi in zip(EDGES[:-1], EDGES[1:]):
                m = (ty == 1) & (T >= lo) & (T < hi)
                row["lure_median_by_keep"].append(float(np.median(r[m])))
            out[u][arm] = row
            print("  {:12s} repeat {:.2f} (5th pct {:.2f})  foil {:.2f} (95th pct {:.2f})  lure by keep {}  "
                  "AUC repeat>lure {:.3f} lure>foil {:.3f}  corr with keep {:.2f}".format(
                      arm, row["repeat_median"], row["repeat_p05"], row["foil_median"], row["foil_p95"],
                      [round(v, 2) for v in row["lure_median_by_keep"]], row["auc_repeat_over_lure"],
                      row["auc_lure_over_foil"], row["corr_signal_keep"]))
    (RES / "e39_arms.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
