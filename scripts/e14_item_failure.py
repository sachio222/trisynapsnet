"""E14 repeat spread, item-level need (protocol addition 1, items 18 and 19),
arithmetic on E10's scored files, no model run.

Repeat completion in E10 varies as independent cells would (sd 0.057 about a
mean of 0.545), so repeats' R1 is tight. Item-level spread is spread that
moves a whole pattern at once. The simplest form: a share q of repeats is
not reinstated at all, and its R1 is that of a foil. For each q, on
background (seeds 0 to 9) and evaluation (300 to 309) files alike, each
repeat's R1 is replaced, with probability q, by the R1 of a foil drawn at
random from the same list (seeded draw); thresholds are set again on
background lists; evaluation scores on closer lures. Run for CA1's answer
weight w = 1 (E10) and w = 0 (direct entorhinal route alone). Writes
results/e14_item_failure.json.
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

import torch  # noqa: E402

import e14_route_blend as rb  # noqa: E402

QS = [0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30]


def failed(data, w, q, salt):
    out = {}
    for seed, d in data.items():
        g = torch.Generator().manual_seed(1000 * int(seed) + salt)
        s = rb.blend(d, w).clone()
        t = d["types"]
        rep, foil = (t == 0).nonzero().flatten(), (t == 2).nonzero().flatten()
        hit = torch.rand(len(rep), generator=g) < q
        pick = foil[torch.randint(len(foil), (int(hit.sum()),), generator=g)]
        s[rep[hit]] = s[pick]
        out[seed] = {"types": t, "a": s, "b": s}
    return out


def main():
    bg, ev = rb.load("background"), rb.load("evaluation")
    rows = []
    for w in (1.0, 0.0):
        for q in QS:
            b, e = failed(bg, w, q, 1), failed(ev, w, q, 2)
            thr = rb.thresholds(b, 1.0)
            s = rb.summary([rb.seed_scores(d, 1.0, thr) for d in e.values()])
            rows.append({"w": w, "q": q, **s})
            print("w {:.0f} q {:.2f}  spread {:.2f}  T_old {:.2f}  REC {:.3f}  LDI {:.3f}  "
                  "old|lure {:.3f}  old|foil {:.3f}  M2 {:.2f}".format(
                      w, q, s["sd_repeat_over_lure"][0], s["T_old"][0], s["rec"][0],
                      s["ldi"][0], s["old_lure"][0], s["old_foil"][0], s["M2"][0]))
    (REPO / "results" / "e14_item_failure.json").write_text(json.dumps(
        {"what": __doc__.split("\n\n")[1].replace("\n", " "), "people": rb.PEOPLE,
         "rows": rows}, indent=1))


if __name__ == "__main__":
    main()
