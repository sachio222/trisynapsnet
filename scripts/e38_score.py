"""E38 scores (docs/e38_protocol.md). As e37_score, except that the "old" threshold on the
hippocampal signal is set so the whole rule (signal above it, or familiarity above its
criterion when the signal passes the "new" threshold) calls 0.812 of background repeats
old. Background lists are E37's at the same overlap.

    python -I scripts/e38_score.py [--seeds 300]

Writes results/e38_scores.json (not with --seeds).
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e37_score as s37  # noqa: E402

RES = s37.RES
CONDS = ("u0.07_T0.59", "u0.07_T0.68", "u0.19_T0.59", "u0.19_T0.68")
arr, fam, rates, avg, crit, keep = s37.arr, s37.fam, s37.rates, s37.avg, s37.crit, s37.keep
DRAWS = s37.DRAWS


def thresholds(rb, tb, Tb, meanT):
    """'New' threshold from foils; 'old' threshold so the whole rule calls 0.812 of repeats old."""
    tn = float(np.quantile(rb[tb == 2], s37.P_NEW_FOIL))
    rng = np.random.default_rng(7)
    r = tb == 0
    tos_all = np.quantile(rb[r], np.linspace(0.0, 1.0, 401))
    tos = []
    for _ in range(DRAWS):
        Fb = fam(tb, Tb, meanT, rng)
        c = crit(rb, tb, Fb, np.inf, tn)
        hit = np.array([np.mean((rb[r] > t) | ((Fb[r] > c) & (rb[r] > tn))) for t in tos_all])
        tos.append(tos_all[int(np.argmin(np.abs(hit - s37.P_OLD_REP)))])
    return float(np.mean(tos)), tn


def score(cond, seeds):
    u = cond.split("_")[0]
    pb, pe = RES / "e37_background_{}_T0.41.json".format(u), RES / "e38_evaluation_{}.json".format(cond)
    if not pe.is_file():
        return None
    bg = json.loads(pb.read_text())["lists"]
    ev = [x for x in json.loads(pe.read_text())["lists"] if seeds is None or x["seed"] in seeds]
    if not ev:
        return None
    tb, Tb = arr(bg, lambda x: x["types"]), arr(bg, lambda x: x["T"])
    te, Te, be = arr(ev, lambda x: x["types"]), arr(ev, lambda x: x["T"]), arr(ev, lambda x: x["bins"])
    seed_e = arr(ev, lambda x: [x["seed"]] * len(x["types"]))
    meanT = float(np.nanmean(Te[te == 1]))
    mTb = float(np.nanmean(Tb[tb == 1]))
    out = {"lists": len(ev), "background_lists": len(bg), "mean_T": meanT, "arms": {}}
    out["bin_keep"] = [float(np.nanmean(Te[(te == 1) & (be == b)])) for b in range(1, 6)]
    kin, _ = keep(ev, lambda x: (x["input_phi"], x["input_phi_ref"]), te)
    kdg, _ = keep(ev, lambda x: (x["dg"]["phi_paired"], x["dg"]["phi_ref"]), te)
    kca, rep_ca = keep(ev, lambda x: (x["ca3"]["intact"]["phi_paired"], x["ca3"]["intact"]["phi_ref"]), te)
    out["keep"] = {"input": kin, "dg": kdg, "ca3": kca, "dg_ratio": kdg / kin, "ca3_ratio": kca / kin,
                   "ca3_repeat_phi": rep_ca}
    thr0 = None
    for arm in s37.ARMS:
        rb, re_ = arr(bg, lambda x: x["r1"][arm]), arr(ev, lambda x: x["r1"][arm])
        own = thresholds(rb, tb, Tb, mTb)
        if arm == "intact":
            thr0 = own
            out["thresholds"] = {"old": own[0], "new": own[1],
                                 "hippocampus_alone_repeat_old": float(np.mean(rb[tb == 0] > own[0]))}
        row = {}
        for label, (to, tn) in (("intact_thresholds", thr0), ("own_thresholds", own)):
            hip = rates(re_ > to, re_ > tn, te, be)
            rng = np.random.default_rng(0)
            gs, per_seed = [], {}
            for _ in range(DRAWS):
                Fb, Fe = fam(tb, Tb, mTb, rng), fam(te, Te, meanT, rng)
                c = crit(rb, tb, Fb, to, tn)
                old = (re_ > to) | ((Fe > c) & (re_ > tn))
                gs.append(rates(old, re_ > tn, te, be))
                if arm == "intact":
                    for sd in np.unique(seed_e):
                        m = seed_e == sd
                        r = rates(old[m], (re_ > tn)[m], te[m])
                        per_seed.setdefault(int(sd), []).append([r["rec"], r["ldi"]] + r["lure"])
            row[label] = {"hippocampus": hip, "gated": avg(gs)}
            if per_seed:
                ps = np.array([np.mean(v, axis=0) for v in per_seed.values()])
                row[label]["gated_sd_over_seeds"] = dict(zip(("rec", "ldi", "lure_old", "lure_similar", "lure_new"),
                                                             ps.std(axis=0).tolist()))
            if arm == "intact":
                row["own_thresholds"] = row["intact_thresholds"]
                break
        out["arms"][arm] = row
    rng = np.random.default_rng(1)
    pt = []
    for _ in range(DRAWS):
        Fb, Fe = fam(tb, Tb, mTb, rng), fam(te, Te, meanT, rng)
        c = float(np.quantile(Fb[tb == 0], 1 - 0.80))
        pt.append([float(np.mean(Fe[te == t] > c)) for t in (0, 1, 2)])
    out["no_hippocampus_old"] = dict(zip(("repeat", "lure", "foil"), np.mean(pt, axis=0).tolist()))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="*", default=None)
    a = ap.parse_args()
    res = {"people": s37.PEOPLE, "conditions": {}}
    print("people: REC 0.786 LDI 0.360 lure old/sim/new 0.40/0.48/0.08; 1 - p(old|lure) by bin", s37.PEOPLE["bin_not_old"])
    for cond in CONDS:
        o = score(cond, set(a.seeds) if a.seeds else None)
        if o is None:
            continue
        res["conditions"][cond] = o
        k = o["keep"]
        print("{} ({} lists): input keep {:.2f}; keep ratio DG {:.2f} CA3 {:.2f}; hippocampus alone calls {:.2f} of repeats old".format(
            cond, o["lists"], k["input"], k["dg_ratio"], k["ca3_ratio"], o["thresholds"]["hippocampus_alone_repeat_old"]))
        for arm, row in o["arms"].items():
            for label in ("intact_thresholds", "own_thresholds"):
                if arm == "intact" and label == "own_thresholds":
                    continue
                h, g = row[label]["hippocampus"], row[label]["gated"]
                print("  {:12s} {:17s} alone: REC {:.3f} lure {:.2f}/{:.2f}/{:.2f} | gated: REC {:.3f} LDI {:.3f} "
                      "lure {:.2f}/{:.2f}/{:.2f} foil old {:.3f}".format(
                          arm, label, h["rec"], *h["lure"], g["rec"], g["ldi"], *g["lure"], g["foil"][0]))
        g = o["arms"]["intact"]["intact_thresholds"]["gated"]
        print("  bins 1 - p(old|lure):", [round(v, 2) for v in g["bin_not_old"]], " bin keep:",
              [round(v, 2) for v in o["bin_keep"]], " sd over seeds:",
              {k2: round(v, 3) for k2, v in o["arms"]["intact"]["intact_thresholds"].get("gated_sd_over_seeds", {}).items()})
        print("  no hippocampus, old to repeat/lure/foil:", {k2: round(v, 2) for k2, v in o["no_hippocampus_old"].items()})
    if not a.seeds:
        (RES / "e38_scores.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
