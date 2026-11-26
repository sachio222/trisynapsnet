"""E47 scores (docs/e47_protocol.md): the hippocampal signal R1 under E38's rule and the retrieval-strength
readout B under E40's rule, both with thresholds from E47's own background lists; CA3 and DG keep ratios.

    python -I scripts/e47_score.py [--seeds 300]

Writes results/e47_scores.json (not with --seeds).
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e37_score as s37  # noqa: E402
import e38_score as s38  # noqa: E402

RES = s37.RES
CONDS = ("u0.07_T0.59", "u0.07_T0.68", "u0.19_T0.59", "u0.19_T0.68")
arr, fam, rates, avg, crit, keep = s37.arr, s37.fam, s37.rates, s37.avg, s37.crit, s37.keep
B_ARMS = ("intact", "no_dg", "no_recurrent")


def signal(lists, kind, arm):
    if kind == "R1":
        return arr(lists, lambda x: x["r1"][arm])
    return arr(lists, lambda x: [0.0 if v != v else v for v in x["ca3"][arm]["best_overlap"]])


def score(cond, seeds):
    u = cond.split("_")[0]
    pb, pe = RES / "e47_background_{}_T0.59.json".format(u), RES / "e47_evaluation_{}.json".format(cond)
    if not (pb.is_file() and pe.is_file()):
        return None
    bg = json.loads(pb.read_text())["lists"]
    ev = [x for x in json.loads(pe.read_text())["lists"] if seeds is None or x["seed"] in seeds]
    if not ev:
        return None
    tb, Tb = arr(bg, lambda x: x["types"]), arr(bg, lambda x: x["T"])
    te, Te, be = arr(ev, lambda x: x["types"]), arr(ev, lambda x: x["T"]), arr(ev, lambda x: x["bins"])
    meanT, mTb = float(np.nanmean(Te[te == 1])), float(np.nanmean(Tb[tb == 1]))
    out = {"lists": len(ev), "background_lists": len(bg)}
    kin, _ = keep(ev, lambda x: (x["input_phi"], x["input_phi_ref"]), te)
    kdg, _ = keep(ev, lambda x: (x["dg"]["phi_paired"], x["dg"]["phi_ref"]), te)
    kca, rep_ca = keep(ev, lambda x: (x["ca3"]["intact"]["phi_paired"], x["ca3"]["intact"]["phi_ref"]), te)
    out["keep"] = {"input": kin, "dg": kdg, "ca3": kca, "dg_ratio": kdg / kin, "ca3_ratio": kca / kin, "ca3_repeat_phi": rep_ca}
    fc = arr(ev, lambda x: x["ca3"]["intact"]["final_cells"])
    out["final_cells_median"] = [float(np.median(fc[te == t])) for t in (0, 1, 2)]
    for kind, arms in (("R1", s37.ARMS), ("B", B_ARMS)):
        rb = signal(bg, kind, "intact")
        to, tn = s38.thresholds(rb, tb, Tb, mTb)
        block = {"thresholds": {"old": to, "new": tn}, "arms": {}}
        for arm in arms:
            re_ = signal(ev, kind, arm)
            rng = np.random.default_rng(0)
            gs = []
            for _ in range(s37.DRAWS):
                Fb, Fe = fam(tb, Tb, mTb, rng), fam(te, Te, meanT, rng)
                c = crit(rb, tb, Fb, to, tn)
                gs.append(rates((re_ > to) | ((Fe > c) & (re_ > tn)), re_ > tn, te, be))
            block["arms"][arm] = {"hippocampus": rates(re_ > to, re_ > tn, te, be), "gated": avg(gs)}
        out[kind] = block
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="*", default=None)
    a = ap.parse_args()
    res = {"people": s37.PEOPLE, "conditions": {}}
    print("people: REC 0.786 LDI 0.360 lure old/sim/new 0.40/0.48/0.08; bins", s37.PEOPLE["bin_not_old"])
    for cond in CONDS:
        o = score(cond, set(a.seeds) if a.seeds else None)
        if o is None:
            continue
        res["conditions"][cond] = o
        k = o["keep"]
        print("{} ({} lists): input keep {:.2f}; keep ratio DG {:.2f} CA3 {:.2f}; CA3 cells at recall rep/lure/foil {}".format(
            cond, o["lists"], k["input"], k["dg_ratio"], k["ca3_ratio"], o["final_cells_median"]))
        for kind in ("R1", "B"):
            for arm, r in o[kind]["arms"].items():
                h, g = r["hippocampus"], r["gated"]
                print("  {:2s} {:12s} alone lure {:.2f}/{:.2f}/{:.2f} | REC {:.3f} LDI {:.3f} repeat old {:.2f} lure {:.2f}/{:.2f}/{:.2f} "
                      "foil old {:.3f} new {:.2f}".format(kind, arm, *h["lure"], g["rec"], g["ldi"], g["repeat"][0], *g["lure"],
                                                          g["foil"][0], g["foil"][2]))
            print("  {} intact bins 1 - p(old|lure): {}".format(kind, [round(v, 2) for v in o[kind]["arms"]["intact"]["gated"]["bin_not_old"]]))
    if not a.seeds:
        (RES / "e47_scores.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
