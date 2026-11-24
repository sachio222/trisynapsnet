"""E14, a concept channel beside the visual one (protocol addition 3),
arithmetic on E10's scored files, no model run.

The model's test items already differ in identity: other-drawer lures are
another person's drawing of a studied character (a different exemplar of
the same object, as an MST lure is), closer lures are distorted copies of
the studied drawing, foils are drawings of characters not studied (E8 and
E8b protocols). A concept channel that encodes character identity would
respond to a repeat, to either kind of lure of a studied character, and not
to a foil.

R1 is first put on a scale where each list's foil mean is 0 and its repeat
mean is 1: v = (R1 - m_foil) / (m_repeat - m_foil). The concept channel's
answer on the same scale is C = 1 + e for a repeat, iota + e for a lure,
f0 + e for a foil, with e normal, sd sigma, drawn per item (seeded): iota is
a lure's concept response as a share of a repeat's, sigma the trial-to-trial
spread of the response, f0 the foil response (held at 0, no response to
other concepts). The answer is (1 - g) v + g C. For each (g, iota, sigma),
thresholds are set on background lists made the same way, and evaluation
lists are scored on other-drawer lures and on closer lures. Writes
results/e14_concept_channel.json.
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

import torch  # noqa: E402

import e14_route_blend as rb  # noqa: E402
from trisynapsnet.eval import behaviour as bh  # noqa: E402

GS = [0.0, 0.2, 0.4, 0.6, 0.8]
IOTAS = [0.5, 0.75, 1.0]
SIGMAS = [0.0, 0.25, 0.5, 1.0]
F0 = 0.0


def mixed(data, g, iota, sigma, salt):
    out = {}
    for seed, d in data.items():
        t, r = d["types"], d["a"]
        v = (r - r[t == 2].mean()) / (r[t == 0].mean() - r[t == 2].mean())
        gen = torch.Generator().manual_seed(1000 * int(seed) + salt)
        base = torch.where(t == 0, torch.tensor(1.0, dtype=torch.float64),
                           torch.where(t == 2, torch.tensor(F0, dtype=torch.float64),
                                       torch.tensor(iota, dtype=torch.float64)))
        c = base + sigma * torch.randn(len(t), generator=gen, dtype=torch.float64)
        s = (1 - g) * v + g * c
        out[seed] = {"types": t, "a": s, "b": s}
    return out


def drawer_scores(d, thr):
    s, t = d["a"], d["types"]
    keep = t < 3
    r = bh.rates(s[keep], t[keep], thr)
    return {"rec": bh.rec(r), "ldi": bh.ldi(r), "old_lure": r["lure"]["old"],
            "old_foil": r["foil"]["old"]}


def main():
    bg, ev = rb.load("background"), rb.load("evaluation")
    rows = []
    for g in GS:
        for iota in IOTAS:
            for sigma in SIGMAS:
                if g == 0 and (iota, sigma) != (IOTAS[0], SIGMAS[0]):
                    continue
                b, e = mixed(bg, g, iota, sigma, 1), mixed(ev, g, iota, sigma, 2)
                thr = rb.thresholds(b, 1.0)
                close = rb.summary([rb.seed_scores(x, 1.0, thr) for x in e.values()])
                drawer = rb.summary([drawer_scores(x, thr) for x in e.values()])
                rows.append({"g": g, "iota": iota, "sigma": sigma, "close": close,
                             "drawer": drawer})
                print("g {:.1f} iota {:.2f} sigma {:.2f} | closer: REC {:.3f} LDI {:.3f} "
                      "old|lure {:.3f} old|foil {:.3f} spread {:.2f} | drawer: REC {:.3f} "
                      "LDI {:.3f} old|lure {:.3f}".format(
                          g, iota, sigma, close["rec"][0], close["ldi"][0], close["old_lure"][0],
                          close["old_foil"][0], close["sd_repeat_over_lure"][0],
                          drawer["rec"][0], drawer["ldi"][0], drawer["old_lure"][0]))
    (REPO / "results" / "e14_concept_channel.json").write_text(json.dumps(
        {"what": "answer = (1 - g) v + g C; v = R1 on a foil-0, repeat-1 scale; C = 1, iota, "
                 "f0 = 0 for repeat, lure, foil plus normal noise sd sigma",
         "people": rb.PEOPLE, "rows": rows}, indent=1))


if __name__ == "__main__":
    main()
