"""E39 arithmetic on saved E38 lists: how much of the stored CA3 pattern each item brings
back (CA3 overlap with its own or its source's stored pattern), by arm. A readout of how
strongly a stored memory is retrieved, rather than of how well the returned code matches
the test picture, would call a lure "old" when its CA3 overlap reaches a repeat's.

    python -I scripts/e39_readout.py

Writes results/e39_readout.json.
"""

import json
from pathlib import Path

import numpy as np

RES = Path(__file__).resolve().parents[1] / "results"


def main():
    out = {}
    for cond in ("u0.07_T0.59", "u0.19_T0.59"):
        ls = json.loads((RES / "e38_evaluation_{}.json".format(cond)).read_text())["lists"]
        cat = lambda f: np.array(sum([list(f(x)) for x in ls], []), dtype=float)
        ty = cat(lambda x: x["types"])
        out[cond] = {}
        print(cond)
        for arm in ("intact", "no_dg", "no_recurrent"):
            if arm not in ls[0]["ca3"]:
                continue
            ph = cat(lambda x: [v if v == v else np.nan for v in x["ca3"][arm]["phi_paired"]])
            best = cat(lambda x: x["ca3"][arm].get("best_overlap", [np.nan] * len(x["types"])))
            rep, lure = ph[ty == 0], ph[ty == 1]
            q = float(np.nanquantile(rep, 0.188))
            row = {"repeat_median": float(np.nanmedian(rep)), "lure_median": float(np.nanmedian(lure)),
                   "lure_share_at_or_above_repeat_threshold": float(np.nanmean(lure >= q)),
                   "repeat_threshold_p0.812": q}
            out[cond][arm] = row
            print("  {:12s} CA3 overlap with stored pattern: repeat {:.2f}, lure (with its source) {:.2f}; "
                  "lures at or above the level 0.812 of repeats reach: {:.3f}".format(
                      arm, row["repeat_median"], row["lure_median"], row["lure_share_at_or_above_repeat_threshold"]))
    (RES / "e39_readout.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
