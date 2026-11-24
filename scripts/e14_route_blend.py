"""E14 step A1 (docs/e14_protocol.md, items 1 to 6), arithmetic on E10's
scored files, no model run: CA1's answer as a weighted blend of its two
routes, R1_w = w * R1_intact + (1 - w) * R1_no_ca3, for w = 0, 0.05, ..., 1.

For each w: thresholds set on R1_w on background seeds 0 to 9 (pooled, E8c's
rule, people's p(old | repeat) 0.812 and p(new | foil) 0.820), then on
evaluation seeds 300 to 309, closer lures: M2, M3, M4, REC, LDI and
p(old | lure), mean and sd over seeds. A secondary row holds E10's intact
thresholds fixed. Writes results/e14_route_blend.json.
"""
import json
import math
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.eval import behaviour as bh  # noqa: E402

YOUNG = (0.812, 0.820)
PEOPLE = {"rec": 0.786, "ldi": 0.360, "old_lure": 0.403, "M2": 1.69, "M3": 2.83, "M4": 1.13}
H4 = 0.253
RES = REPO / "results"


def load(split):
    rec = json.loads((RES / "e10_{}_n128_d1_cand_p0.30.json".format(split)).read_text())
    out = {}
    for seed, it in rec["per_seed"].items():
        f = lambda a: torch.tensor([float("nan") if x is None else x  # noqa: E731
                                    for x in it["signal"]["r1"][a]], dtype=torch.float64)
        out[seed] = {"types": torch.tensor(it["types"]), "a": f("intact"), "b": f("no_ca3")}
    return out


def blend(d, w):
    return w * d["a"] + (1.0 - w) * d["b"]


def thresholds(bg, w):
    s = torch.cat([blend(d, w) for d in bg.values()])
    t = torch.cat([d["types"] for d in bg.values()])
    return bh.calibrate(s[t == 0], s[t == 2], *YOUNG)


def seed_scores(d, w, thr):
    s, t = blend(d, w), d["types"]
    keep = t != 1                       # closer lures only: type 3 becomes the lure
    s, t = s[keep], torch.where(t[keep] == 3, torch.ones_like(t[keep]), t[keep])
    r = bh.rates(s, t, thr)
    rep, lure, foil = s[t == 0], s[t == 1], s[t == 2]
    return {"rec": bh.rec(r), "ldi": bh.ldi(r), "old_lure": r["lure"]["old"],
            "similar_lure": r["lure"]["similar"], "old_foil": r["foil"]["old"],
            "old_repeat": r["repeat"]["old"],
            "M2": ((lure.mean() - foil.mean()) / lure.std()).item(),
            "M3": ((rep.mean() - foil.mean()) / foil.std()).item(),
            "M4": ((rep.mean() - lure.mean()) / lure.std()).item(),
            # where the old threshold sits above the lure mean, in lure sd
            # (people: z(1 - 0.403) = 0.245), and the repeat-to-lure spread
            "T_old": ((thr["old"] - lure.mean()) / lure.std()).item(),
            "sd_repeat_over_lure": (rep.std() / lure.std()).item()}


def summary(rows):
    keys = rows[0].keys()
    out = {}
    for k in keys:
        v = torch.tensor([r[k] for r in rows], dtype=torch.float64)
        out[k] = [v.mean().item(), v.std().item()]
    return out


def crossing(grid, key, target):
    """w at which key crosses target, by linear interpolation between grid
    points (w descending from 1), or None."""
    for (w1, s1), (w0, s0) in zip(grid[:-1], grid[1:]):
        a, b = s1[key][0], s0[key][0]
        if (a - target) * (b - target) <= 0 and a != b:
            return w1 + (target - a) * (w0 - w1) / (b - a)
    return None


def at(grid, w, key):
    for (w1, s1), (w0, s0) in zip(grid[:-1], grid[1:]):
        if w0 <= w <= w1:
            f = (w - w1) / (w0 - w1)
            return s1[key][0] + f * (s0[key][0] - s1[key][0])
    return None


def main():
    bg, ev = load("background"), load("evaluation")
    thr_fixed = thresholds(bg, 1.0)
    ws = [round(1.0 - 0.05 * i, 2) for i in range(21)]
    own, fixed = [], []
    for w in ws:
        thr = thresholds(bg, w)
        own.append((w, dict(summary([seed_scores(d, w, thr) for d in ev.values()]),
                            thresholds=thr)))
        fixed.append((w, summary([seed_scores(d, w, thr_fixed) for d in ev.values()])))
    ref = json.loads((RES / "e10_candidates_scores.json").read_text())["fixed"]["cand_p0.30"]["r1 close"]
    check = {}
    for w, arm in ((1.0, "intact"), (0.0, "no_ca3")):
        f = dict(fixed)[w]
        e = {"rec": ref[arm]["rec"]["mean"], "ldi": ref[arm]["ldi"]["mean"],
             "old_lure": ref[arm]["rates lure old"]["mean"]}
        check[arm] = {k: {"here": f[k][0], "e10": e[k], "diff": f[k][0] - e[k]} for k in e}
    passed = all(abs(v["diff"]) <= 1e-3 for a in check.values() for v in a.values())
    solve = {}
    for target in (1.39, 1.69):
        w = crossing(own, "M2", target)
        solve[str(target)] = None if w is None else {
            "w": w, **{k: at(own, w, k) for k in ("rec", "ldi", "old_lure", "M3", "M4")},
            "fixed_thresholds": {k: at(fixed, w, k) for k in ("rec", "ldi", "old_lure")}}
    bar = [w for w, s in own if s["old_lure"][0] >= H4 and abs(s["rec"][0] - PEOPLE["rec"]) <= 0.10
           and abs(s["ldi"][0] - PEOPLE["ldi"]) <= 0.10]
    out = {"what": "R1_w = w * R1_intact + (1 - w) * R1_no_ca3 on E10 cand_p0.30's scored files; "
                   "thresholds on background seeds 0-9 (own) or E10's intact thresholds (fixed); "
                   "evaluation seeds 300-309, closer lures",
           "people": PEOPLE, "check": {"passed": passed, "values": check},
           "own": [{"w": w, **s} for w, s in own], "fixed": [{"w": w, **s} for w, s in fixed],
           "solve_M2": solve, "w_meeting_stop_rule_A1": bar}
    (RES / "e14_route_blend.json").write_text(json.dumps(out, indent=1))
    print("check passed", passed, json.dumps(check))
    print("  w    M2    M3    M4  T_old sdR/L  REC   LDI  old|lure  | fixed thr: REC  LDI  old|lure")
    for (w, s), (_, f) in zip(own, fixed):
        print("{:.2f} {:5.2f} {:5.2f} {:5.2f} {:5.2f} {:5.2f} {:5.3f} {:5.3f} {:6.3f}   | {:5.3f} {:5.3f} {:6.3f}".format(
            w, s["M2"][0], s["M3"][0], s["M4"][0], s["T_old"][0], s["sd_repeat_over_lure"][0],
            s["rec"][0], s["ldi"][0], s["old_lure"][0],
            f["rec"][0], f["ldi"][0], f["old_lure"][0]))
    print("solve", json.dumps(solve, indent=1))
    print("w meeting stop rule A1:", bar)


if __name__ == "__main__":
    main()
