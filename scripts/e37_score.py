"""E37 scores (docs/e37_protocol.md). Per condition, from background (thresholds) and
evaluation lists: hippocampus alone and with familiarity gated by the hippocampus, for the
intact model and each lesion arm (intact thresholds and criterion, and the arm's own);
answers by lure bin; DG and CA3 keep ratios; familiarity alone (hippocampus removed).

Familiarity per item, independent of R1: foils N(0, 1), repeats N(1.42, 1), lures
N(0.68 x keep / mean keep, 1) (Kirwan and colleagues 2012). Its criterion: 2.6% of
background foils called old under the gate. 20 draws, rates averaged; sd over seeds given
for the intact model.

    python -I scripts/e37_score.py [--seeds 300]      # only these evaluation seeds

Writes results/e37_scores.json.
"""

import argparse
import json
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
RES = REPO / "results"
CONDS = ("u0.07_T0.41", "u0.07_T0.29", "u0.19_T0.41", "u0.19_T0.29")
ARMS = ("intact", "no_dg", "no_ca3", "no_recurrent", "ca1_partial")
P_OLD_REP, P_NEW_FOIL, FOIL_OLD = 0.812, 0.820, 0.026
Z_REP, Z_LURE = 1.42, 0.68
PEOPLE = {"rec": 0.786, "ldi": 0.360, "lure": (0.403, 0.476, 0.083), "bin_not_old": [0.34, 0.48, 0.62, 0.70, 0.82]}
DRAWS = 20


def arr(lists, f):
    out = []
    for x in lists:
        out += f(x)
    return np.array(out, dtype=float)


def fam(ty, T, meanT, rng):
    m = np.where(ty == 0, Z_REP, np.where(ty == 1, Z_LURE * np.nan_to_num(T) / meanT, 0.0))
    return m + rng.standard_normal(len(ty))


def rates(old, passes, ty, bins=None):
    r = {}
    for t, n in ((0, "repeat"), (1, "lure"), (2, "foil")):
        s = ty == t
        o = float(np.mean(old[s]))
        nw = float(np.mean(~passes[s] & ~old[s]))
        r[n] = [o, 1 - o - nw, nw]
    r["rec"] = r["repeat"][0] - r["foil"][0]
    r["ldi"] = r["lure"][1] - r["foil"][1]
    if bins is not None:
        r["bin_not_old"] = [float(1 - np.mean(old[(ty == 1) & (bins == b)])) for b in range(1, 6)]
        r["bin_similar"] = [float(np.mean((passes & ~old)[(ty == 1) & (bins == b)])) for b in range(1, 6)]
    return r


def avg(rs):
    out = {}
    for k in rs[0]:
        out[k] = np.mean([r[k] for r in rs], axis=0).tolist()
    return out


def crit(rb, tb, Fb, to, tn):
    cs = np.linspace(-2, 6, 801)
    f = tb == 2
    v = np.array([np.mean((rb[f] > to) | ((Fb[f] > c) & (rb[f] > tn))) for c in cs])
    return float(cs[int(np.argmin(np.abs(v - FOIL_OLD)))])


def keep(ev, getter, ty):
    ps, pr = arr(ev, lambda x: [v if v == v else 0.0 for v in getter(x)[0]]), arr(ev, lambda x: getter(x)[1])
    rep, unr = ps[ty == 0].mean(), pr[ty == 2].mean()
    return float((ps[ty == 1].mean() - unr) / (rep - unr)), float(rep)


def score(cond, seeds):
    pb, pe = RES / "e37_background_{}.json".format(cond), RES / "e37_evaluation_{}.json".format(cond)
    if not (pb.is_file() and pe.is_file()):
        return None
    bg = json.loads(pb.read_text())["lists"]
    ev = [x for x in json.loads(pe.read_text())["lists"] if seeds is None or x["seed"] in seeds]
    if not ev:
        return None
    tb, Tb = arr(bg, lambda x: x["types"]), arr(bg, lambda x: x["T"])
    te, Te, be = arr(ev, lambda x: x["types"]), arr(ev, lambda x: x["T"]), arr(ev, lambda x: x["bins"])
    seed_e = arr(ev, lambda x: [x["seed"]] * len(x["types"]))
    meanT = float(np.nanmean(Te[te == 1]))
    out = {"lists": len(ev), "background_lists": len(bg), "mean_T": meanT, "arms": {}}
    kin, _ = keep(ev, lambda x: (x["input_phi"], x["input_phi_ref"]), te)
    kdg, _ = keep(ev, lambda x: (x["dg"]["phi_paired"], x["dg"]["phi_ref"]), te)
    kca, rep_ca = keep(ev, lambda x: (x["ca3"]["intact"]["phi_paired"], x["ca3"]["intact"]["phi_ref"]), te)
    out["keep"] = {"input": kin, "dg": kdg, "ca3": kca, "dg_ratio": kdg / kin, "ca3_ratio": kca / kin,
                   "ca3_repeat_phi": rep_ca}
    thr0 = None
    for arm in ARMS:
        rb, re_ = arr(bg, lambda x: x["r1"][arm]), arr(ev, lambda x: x["r1"][arm])
        own = (float(np.quantile(rb[tb == 0], 1 - P_OLD_REP)), float(np.quantile(rb[tb == 2], P_NEW_FOIL)))
        if arm == "intact":
            thr0 = own
        row = {}
        for label, (to, tn) in (("intact_thresholds", thr0), ("own_thresholds", own)):
            hip = rates(re_ > to, re_ > tn, te, be)
            rng = np.random.default_rng(0)
            gs, per_seed = [], {}
            for _ in range(DRAWS):
                Fb, Fe = fam(tb, Tb, meanT, rng), fam(te, Te, meanT, rng)
                c = crit(rb, tb, Fb, to, tn)
                old = (re_ > to) | ((Fe > c) & (re_ > tn))
                gs.append(rates(old, re_ > tn, te, be))
                if arm == "intact" and label == "intact_thresholds":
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
    # hippocampus removed: familiarity alone, criterion from patients' repeats (0.80 old)
    rng = np.random.default_rng(1)
    pt = []
    for _ in range(DRAWS):
        Fb, Fe = fam(tb, Tb, meanT, rng), fam(te, Te, meanT, rng)
        c = float(np.quantile(Fb[tb == 0], 1 - 0.80))
        pt.append([float(np.mean(Fe[te == t] > c)) for t in (0, 1, 2)])
    out["no_hippocampus_old"] = dict(zip(("repeat", "lure", "foil"), np.mean(pt, axis=0).tolist()))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="*", default=None)
    a = ap.parse_args()
    res = {"people": PEOPLE, "conditions": {}}
    print("people: REC 0.786 LDI 0.360 lure old/sim/new 0.40/0.48/0.08; 1 - p(old|lure) by bin", PEOPLE["bin_not_old"])
    for cond in CONDS:
        o = score(cond, set(a.seeds) if a.seeds else None)
        if o is None:
            continue
        res["conditions"][cond] = o
        k = o["keep"]
        print("{} ({} lists): keep ratio DG {:.2f} CA3 {:.2f}; CA3 repeat phi {:.2f}".format(
            cond, o["lists"], k["dg_ratio"], k["ca3_ratio"], k["ca3_repeat_phi"]))
        for arm, row in o["arms"].items():
            for label in ("intact_thresholds", "own_thresholds"):
                if arm == "intact" and label == "own_thresholds":
                    continue
                h, g = row[label]["hippocampus"], row[label]["gated"]
                print("  {:12s} {:17s} alone: REC {:.3f} LDI {:.3f} lure {:.2f}/{:.2f}/{:.2f} | gated: REC {:.3f} LDI {:.3f} "
                      "lure {:.2f}/{:.2f}/{:.2f} foil old {:.3f}".format(
                          arm, label, h["rec"], h["ldi"], *h["lure"], g["rec"], g["ldi"], *g["lure"], g["foil"][0]))
        g = o["arms"]["intact"]["intact_thresholds"]["gated"]
        print("  bins 1 - p(old|lure):", [round(v, 2) for v in g["bin_not_old"]], " p(similar):",
              [round(v, 2) for v in g["bin_similar"]], " sd over seeds:",
              {k2: round(v, 3) for k2, v in o["arms"]["intact"]["intact_thresholds"].get("gated_sd_over_seeds", {}).items()})
        print("  no hippocampus, old to repeat/lure/foil:", {k2: round(v, 2) for k2, v in o["no_hippocampus_old"].items()})
    if not a.seeds:
        (RES / "e37_scores.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
