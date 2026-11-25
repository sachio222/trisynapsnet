"""Score the E36 quick look: hippocampus alone, and familiarity gated by the hippocampus
(familiarity counts toward "old" only for items whose R1 passes the "new" threshold).

Thresholds on R1 from the run's background lists (people's p(old | repeat) 0.812, p(new |
foil) 0.820, as E34). Familiarity per item, independent of R1: foils N(0, 1), repeats
N(1.42, 1), lures N(0.68 x T / mean T, 1), patients' strengths (Kirwan and colleagues 2012).
Its criterion c is set on background foils so that 2.6% of foils are called old (people,
0.812 - 0.786). Averaged over 20 familiarity draws.
"""

import json
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
RES = REPO / "results"
PEOPLE = "people: REC 0.786  LDI 0.360  lure old/sim/new 0.40/0.48/0.08"


def cat(lists, key):
    out = []
    for x in lists:
        v = x[key]
        out += v["intact"] if isinstance(v, dict) else v
    return np.array(out, dtype=float)


def score(path):
    d = json.loads(path.read_text())
    bg = [x for x in d["lists"] if x["split"] == "background"]
    ev = [x for x in d["lists"] if x["split"] == "probe"]
    rb, tb, Tb = cat(bg, "r1"), cat(bg, "types"), cat(bg, "T")
    re_, te, Te = cat(ev, "r1"), cat(ev, "types"), cat(ev, "T")
    to = float(np.quantile(rb[tb == 0], 1 - 0.812))
    tn = float(np.quantile(rb[tb == 2], 0.820))
    meanT = float(np.nanmean(Te[te == 1]))

    def rates(old, passes):
        r = {}
        for t, n in ((0, "rep"), (1, "lure"), (2, "foil")):
            s = te == t
            o = float(np.mean(old[s]))
            nw = float(np.mean(~passes[s] & ~old[s]))
            r[n] = (o, 1 - o - nw, nw)
        return r

    hip = rates(re_ > to, re_ > tn)
    acc = []
    rng = np.random.default_rng(0)
    for _ in range(20):
        def fam(t, T):
            m = np.where(t == 0, 1.42, np.where(t == 1, 0.68 * np.nan_to_num(T) / meanT, 0.0))
            return m + rng.standard_normal(len(t))
        Fb, Fe = fam(tb, Tb), fam(te, Te)
        fb = (tb == 2) & (rb > tn)
        # criterion c: foils old (recollection or gated familiarity) = 0.026 on background
        cs = np.linspace(-2, 5, 701)
        foil_old = [np.mean(((rb[tb == 2] > to) | ((Fb[tb == 2] > c) & (rb[tb == 2] > tn)))) for c in cs]
        c = cs[int(np.argmin(np.abs(np.array(foil_old) - 0.026)))]
        old = (re_ > to) | ((Fe > c) & (re_ > tn))
        acc.append(rates(old, re_ > tn))
        del fb
    gated = {k: tuple(float(np.mean([a[k][i] for a in acc])) for i in range(3)) for k in acc[0]}
    return d["variant"], d["condition"], meanT, hip, gated


def line(r):
    rec = r["rep"][0] - r["foil"][0]
    ldi = r["lure"][1] - r["foil"][1]
    return "REC {:.3f}  LDI {:.3f}  lure old/sim/new {:.2f}/{:.2f}/{:.2f}  foil old {:.3f}".format(
        rec, ldi, *r["lure"], r["foil"][0])


def main():
    print(PEOPLE)
    out = {}
    for p in sorted(RES.glob("e36_quick_*_u*.json")):
        v, c, mT, hip, gated = score(p)
        out["{} {}".format(v, c)] = {"hippocampus": hip, "gated": gated}
        print("{:6s} {}  hippocampus alone: {}".format(v, c, line(hip)))
        print("{:6s} {}  + gated familiarity: {}".format("", "", line(gated)))
    (RES / "e36_quick_scores.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
