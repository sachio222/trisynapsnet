"""E93 v2 (docs/e93_protocol.md): Unseen MST evaluation + graded lamellar DG lesion curve
(0%, 20%, 30%, 50% [patient BL], 70%, 100% [no_dg] of 10 septotemporal lamellae silenced at recall)
under E92 dg_4x10_s1.0_D2048 + E91 drive-determined bursting + Watson wiring + mossy_recall=1.0.

    python -I scripts/e93_mst_lesion.py --cond u0.07_T0.68 --r 0.8
    python -I scripts/e93_mst_lesion.py --cond u0.07_T0.68 --r 0.67
    python -I scripts/e93_mst_lesion.py --cond u0.19_T0.68 --r 0.8
    python -I scripts/e93_mst_lesion.py --cond u0.19_T0.68 --r 0.67
"""
import argparse
import json
import sys
import time
from pathlib import Path
from statistics import NormalDist

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e92_dale_dg as e92       # noqa: E402
import e91_ca3_dynamics as e91  # noqa: E402
import e49_support as e49       # noqa: E402

torch, fd, inp, rc = e92.torch, e92.fd, e92.inp, e92.rc
r47, r37 = e49.r47, e49.r37
pr, qk, sc, ci = r37.pr, r37.qk, r37.sc, r37.ci
modules = fd.modules
RES = r37.RESULTS

N_LAM = 10
LESION_ARMS = [
    ("intact", 0),
    ("lesion_20", 2),
    ("lesion_30", 3),
    ("half_dg", 5),
    ("lesion_70", 7),
    ("no_dg", 10),
]
N_NORM = NormalDist()
C_FAM = 0.904
A_REP = 0.584
PEOPLE = {"repeat": (0.812, 0.117, 0.041), "lure": (0.403, 0.476, 0.083), "foil": (0.026, 0.116, 0.820)}
BL = {"repeat": (0.78, 0.11, 0.11), "lure": (0.75, 0.125, 0.125), "foil": (0.17, 0.06, 0.77)}


class LamellarMossyFibres():
    """Septotemporal lamellar mossy projection: DG (30,000) and CA3 (3,400) split into
    N_LAM=10 lamellae; each CA3 cell receives in_degree=280 mossy inputs from its own lamella."""

    def __init__(self, n_dg, n_ca3, in_degree=280, seed=0, n_lam=N_LAM):
        self.n_dg, self.n_ca3, self.in_degree, self.n_lam = n_dg, n_ca3, in_degree, n_lam
        dg_per = n_dg // n_lam
        ca3_per = n_ca3 // n_lam
        g = torch.Generator().manual_seed(rc.derive("e93 lamellar mossy", seed))
        idx = torch.empty(n_ca3, in_degree, dtype=torch.long)
        for lam in range(n_lam):
            d0 = lam * dg_per
            d1 = n_dg if lam == n_lam - 1 else (lam + 1) * dg_per
            c0 = lam * ca3_per
            c1 = n_ca3 if lam == n_lam - 1 else (lam + 1) * ca3_per
            pick = torch.rand(c1 - c0, d1 - d0, generator=g).topk(in_degree, dim=1).indices + d0
            idx[c0:c1] = pick
        self.idx = idx
        self.w = torch.rand(n_ca3, in_degree, generator=g)

    def drive(self, D, block=64):
        D = (D.detach().cpu() > 0).float()
        out = torch.empty(D.shape[0], self.n_ca3)
        for start in range(0, self.n_ca3, block):
            stop = min(start + block, self.n_ca3)
            out[:, start:stop] = (D[:, self.idx[start:stop]] * self.w[start:stop]).sum(dim=2)
        return out


def lamellar_dg_inhibition(drive, gain, n_lam=N_LAM, lesion_lams=0):
    """Local lateral feedback inhibition within each of N_LAM lamellae (Espinoza et al. 2018)."""
    dg_per = drive.shape[1] // n_lam
    out = torch.zeros_like(drive)
    for lam in range(n_lam - lesion_lams):
        d0 = lam * dg_per
        d1 = drive.shape[1] if lam == n_lam - 1 else (lam + 1) * dg_per
        out[:, d0:d1] = fd.feedback_inhibition(drive[:, d0:d1], gain, fd.DG_THETA, cap=fd.dg_cap(d1 - d0))
    return out


def calibrate_lamellar_dg_gain(dg_obj, study_codes, n_lam=N_LAM):
    dr = dg_obj.drive(study_codes)
    dg_per = dr.shape[1] // n_lam
    target_per = rc.half_up(fd.DG_TARGET * dg_per)
    cap_per = fd.dg_cap(dg_per)
    blocks = [dr[:, lam * dg_per:(lam + 1) * dg_per].topk(min(512, dg_per), dim=1).values
              for lam in range(n_lam)]
    vals = torch.cat(blocks, dim=0)
    gain, mean_act, reached = fd.calibrate_gain(vals, target_per, fd.DG_THETA, cap=cap_per)
    return gain, mean_act * n_lam, reached


def score_lists(bg_lists, ev_lists):
    def flatten(lists, arm):
        return [{"t": t, "bin": L["bins"][i], "T": L["T"][i],
                 "sup": L[arm]["support"][i], "B": L[arm]["best_overlap"][i]}
                for L in lists for i, t in enumerate(L["types"])]

    bg = flatten(bg_lists, "intact")
    fo = sorted(x["B"] for x in bg if x["t"] == 2)
    n = fo[int(len(fo) * (1 - 0.142 / 0.962))]
    rs = sorted(x["sup"] for x in bg if x["t"] == 0)
    s = rs[int(len(rs) * (1 - A_REP))]
    lures_bg = [x["T"] for x in bg if x["t"] == 1]
    mT = sum(lures_bg) / max(len(lures_bg), 1)

    res = {"criteria": {"n": round(n, 4), "s": round(s, 4), "c": C_FAM, "mean_T": round(mT, 4)},
           "bg_lists": len(bg_lists), "ev_lists": len(ev_lists)}
    for arm, _ in LESION_ARMS:
        it = flatten(ev_lists, arm)

        def eval_set(xs, mu_fn):
            o = si = nw = 0.0
            for x in xs:
                if x["B"] <= n:
                    nw += 1
                    continue
                p = 1.0 if x["sup"] > s else 1.0 - N_NORM.cdf(C_FAM - mu_fn(x))
                o += p
                si += 1.0 - p
            k = max(len(xs), 1)
            return [round(o / k, 3), round(si / k, 3), round(nw / k, 3)]

        mus = {0: lambda x: 1.42, 1: lambda x: 0.68 * x["T"] / mT, 2: lambda x: 0.0}
        ar = {nm: eval_set([x for x in it if x["t"] == t], mus[t])
              for t, nm in ((0, "repeat"), (1, "lure"), (2, "foil"))}
        ar["B_mean"] = {nm: round(sum(x["B"] for x in it if x["t"] == t) / max(1, sum(1 for x in it if x["t"] == t)), 4)
                        for t, nm in ((0, "repeat"), (1, "lure"), (2, "foil"))}
        ar["sup_mean"] = {nm: round(sum(x["sup"] for x in it if x["t"] == t) / max(1, sum(1 for x in it if x["t"] == t)), 4)
                          for t, nm in ((0, "repeat"), (1, "lure"), (2, "foil"))}
        ar["LDI"] = round(ar["lure"][1] - ar["foil"][1], 3)
        ar["REC"] = round(ar["repeat"][0] - ar["foil"][0], 3)
        # Also report lure-old by similarity bin (1..5)
        by_bin = {}
        for b in sorted({x["bin"] for x in it if x["t"] == 1}):
            xs_b = [x for x in it if x["t"] == 1 and x["bin"] == b]
            by_bin[str(b)] = eval_set(xs_b, mus[1])
        ar["lure_by_bin"] = by_bin
        res[arm] = ar
    return res


def calibrate_recall_mult(cond, cfg, base, dg_gain, gz, pairs, target_fc=68.0):
    """Bisect CA3 recall gain multiplier on one background list (s0 l0) so intact mean final_cells ~ 68."""
    orig_dg = fd.dg_responses
    fd.dg_responses = lambda s, ds, dt, gains, cfg_: (
        lamellar_dg_inhibition(ds, dg_gain, N_LAM, 0),
        lamellar_dg_inhibition(dt, dg_gain, N_LAM, 0),
    )

    def eval_mult(mult):
        with pr.patched({"mossy_recall": 1.0}), sc.registered(pr.e34.ARM_INDEX) as (name, s):
            s.update(r47.OVER)
            s["rates"] = fd.WATSON_RATES
            g = sc.gains_for(name, base)
            g["dg"]["gain"] = dg_gain
            for key in (name, ci.NAME, fd.gain_name(name)):
                g["ca3"][key] = {"gain": gz["study"]["gain"]}
            for key in (name, ci.NAME, fd.recall_name(name)):
                g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"] * mult}
            pr.e34.ARMS[:] = ["intact"]
            out = pr.e34.one_list(cond, "background", 0, 0, cfg, g, name, pairs)
            fc = out["ca3"]["intact"]["final_cells"]
            return sum(fc) / len(fc)

    try:
        lo, hi = 0.8, 2.4
        fc_lo = eval_mult(lo)
        fc_hi = eval_mult(hi)
        best_m, best_fc = (lo, fc_lo) if abs(fc_lo - target_fc) < abs(fc_hi - target_fc) else (hi, fc_hi)
        for _ in range(5):
            mid = 0.5 * (lo + hi)
            fc = eval_mult(mid)
            if abs(fc - target_fc) < abs(best_fc - target_fc):
                best_m, best_fc = mid, fc
            if abs(fc - target_fc) <= 2.0:
                break
            if fc > target_fc:
                lo = mid
            else:
                hi = mid
        return round(best_m, 4), round(best_fc, 1)
    finally:
        fd.dg_responses = orig_dg


def run_one_list_graded(cond, split, seed, idx, cfg, g, name, pairs, dg_gain):
    """Run one list and score all graded lamellar DG lesion arms on the SAME stored memory."""
    orig_dg = fd.dg_responses
    fd.dg_responses = lambda s, ds, dt, gains, cfg_: (
        lamellar_dg_inhibition(ds, dg_gain, N_LAM, 0),
        lamellar_dg_inhibition(dt, dg_gain, N_LAM, 0),
    )
    orig_rec = pr.ci._recall
    cap = {}

    def rec_hook(mem, codes, condition, study, a_, W, block=128, pp_codes=None):
        s = fd.SETTINGS[condition]
        pp = fd.perforant_input(mem.pp, codes if pp_codes is None else pp_codes, s["naive"], s["pp_ltp"])
        S_bin = (mem.stored > 0).float()
        S_sum = S_bin.sum(1)[None, :].clamp_min(1)
        if a_ == "intact":
            # Intact support
            A_in = (study.dg_pattern > 0).float()
            sup_in, _ = e49.support(mem.ca3.W, mem.S, A_in)
            cap["intact_sup"] = sup_in

            # Graded partial lamellar silencing at recall: 2, 3, 5, 7 of 10 lamellae
            n_ca3 = pp.shape[1]
            mb0, ms0 = study.mossy_burst, study.mossy_single
            for arm_name, n_les in LESION_ARMS:
                if n_les in (0, N_LAM):
                    continue
                cut = (N_LAM - n_les) * (n_ca3 // N_LAM)
                k_intact = int(round(study.k * (N_LAM - n_les) / N_LAM))
                k_les = study.k - k_intact
                A_p = torch.zeros_like(pp)
                if k_intact > 0:
                    A_p[:, :cut] = (modules.kwta(study.mossy_raw[:, :cut], k_intact) > 0).float()
                if k_les > 0:
                    A_p[:, cut:] = (modules.kwta(pp[:, cut:].float(), k_les) > 0).float()
                sup_p, _ = e49.support(mem.ca3.W, mem.S, A_p)

                mb_p, ms_p = mb0.clone(), ms0.clone()
                mb_p[:, cut:] = 0.0
                ms_p[:, cut:] = 0.0
                study.mossy_burst, study.mossy_single = mb_p, ms_p
                r_p = orig_rec(mem, codes, condition, study, "intact", W, block=block, pp_codes=pp_codes)
                study.mossy_burst, study.mossy_single = mb0, ms0

                F_p = (r_p[1] > 0).float()
                B_p = ((F_p @ S_bin.T) / S_sum).max(1).values.tolist()
                cap[arm_name] = {"support": sup_p, "best_overlap": B_p,
                                 "final_cells": F_p.sum(1).int().tolist()}
        elif a_ == "no_dg":
            A_nd = (modules.kwta(pp.float(), study.k) > 0).float()
            sup_nd, _ = e49.support(mem.ca3.W, mem.S, A_nd)
            cap["no_dg_sup"] = sup_nd
        return orig_rec(mem, codes, condition, study, a_, W, block=block, pp_codes=pp_codes)

    pr.ci._recall = rec_hook
    try:
        pr.e34.ARMS[:] = ["intact", "no_dg"]
        out = pr.e34.one_list(cond, split, seed, idx, cfg, g, name, pairs)
    finally:
        fd.dg_responses = orig_dg
        pr.ci._recall = orig_rec

    cap["intact"] = {"support": cap.pop("intact_sup"),
                     "best_overlap": out["ca3"]["intact"]["best_overlap"],
                     "final_cells": out["ca3"]["intact"]["final_cells"]}
    cap["no_dg"] = {"support": cap.pop("no_dg_sup"),
                    "best_overlap": out["ca3"]["no_dg"]["best_overlap"],
                    "final_cells": out["ca3"]["no_dg"]["final_cells"]}
    return out, cap


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cond", required=True, choices=["u0.07_T0.68", "u0.19_T0.68"])
    ap.add_argument("--r", type=float, required=True)
    ap.add_argument("--bg-seeds", type=int, default=4)
    ap.add_argument("--ev-seeds", type=int, default=10)
    ap.add_argument("--lists-per-seed", type=int, default=4)
    ap.add_argument("--threads", type=int, default=4)
    a = ap.parse_args()

    torch.set_num_threads(a.threads)
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e91.install_drive_bursts()

    # Install amended E92 dg_4x10_s1.0_D2048 + ColumnarInputs(D=2048) + LamellarMossyFibres
    e92.N_COLS_EC = 2048
    e92.ColumnarInputs.R_VALUE = a.r
    inp.ListInputs = e92.ColumnarInputs
    rc.MossyFibres = LamellarMossyFibres

    def make_dale_dg(in_dim, units, k, gamma=0.95, knockout=0.25, seed=0, block=512):
        return e92.DaleConvergentDG(in_dim, units, k, gamma, knockout, seed=seed, block=block,
                                    d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)

    rc.StreamDG = make_dale_dg

    li0 = e92.ColumnarInputs(a.cond, "background", 0, 0)
    dg_cal = make_dale_dg(inp.N_UNITS, 30000, 600, seed=0)
    dg_gain, dg_mean, _ = calibrate_lamellar_dg_gain(dg_cal, li0.study, N_LAM)
    print(f"E93v2 {a.cond} R={a.r}: calibrated lamellar DG gain = {dg_gain:.6g} (active {dg_mean:.1f})", flush=True)

    cfg, base = pr.e34.setup(a.threads)
    u = a.cond.split("_")[0][1:]
    gz = json.loads(r47.gpath(u).read_text())
    pairs = inp.mst_pairs()

    path = RES / f"e93_v2_mst_{a.cond}_R{a.r}.json"
    if path.is_file():
        rec = json.loads(path.read_text())
        rec_mult = rec["recall_gain_mult"]
        print(f"E93v2 {a.cond} R={a.r}: resuming with recall_gain_mult={rec_mult}", flush=True)
    else:
        rec_mult, fc_cal = calibrate_recall_mult(a.cond, cfg, base, dg_gain, gz, pairs, target_fc=68.0)
        print(f"E93v2 {a.cond} R={a.r}: calibrated recall_gain_mult = {rec_mult} (mean fc={fc_cal})", flush=True)
        rec = {
            "experiment": "e93_v2", "cond": a.cond, "R": a.r,
            "dg_spec": "dg_4x10_s1.0_D2048_lamellar10",
            "dg_gain": dg_gain, "recall_gain_mult": rec_mult, "fc_cal": fc_cal,
            "background": [], "evaluation": [],
        }

    with pr.patched({"mossy_recall": 1.0}), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(r47.OVER)
        s["rates"] = fd.WATSON_RATES
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = dg_gain
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": gz["study"]["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"] * rec_mult}

        for split, seeds in [("background", list(range(0, a.bg_seeds))),
                             ("evaluation", list(range(600, 600 + a.ev_seeds)))]:
            done = {(x["seed"], x["list"]) for x in rec[split]}
            for seed in seeds:
                for i in range(a.lists_per_seed):
                    if (seed, i) in done:
                        continue
                    t0 = time.time()
                    out, cap = run_one_list_graded(a.cond, split, seed, i, cfg, g, name, pairs, dg_gain)
                    row = {
                        "seed": seed, "list": i,
                        "types": out["types"], "bins": out["bins"], "T": out["T"],
                        "seconds": round(time.time() - t0, 1),
                    }
                    for arm_name, _ in LESION_ARMS:
                        row[arm_name] = cap[arm_name]
                    rec[split].append(row)
                    tmp = path.with_suffix(".tmp")
                    tmp.write_text(json.dumps(rec))
                    tmp.replace(path)
                    print(f"E93v2 {a.cond} R={a.r} {split} s{seed} l{i} ({row['seconds']}s)", flush=True)

    summary = score_lists(rec["background"], rec["evaluation"])
    rec["summary"] = summary
    path.write_text(json.dumps(rec, indent=1))
    print("\n=== E93v2 SUMMARY:", a.cond, "R=", a.r, "===")
    print(json.dumps(summary, indent=1))
    print("PEOPLE:", PEOPLE)
    print("PATIENT BL:", BL)


if __name__ == "__main__":
    main()
