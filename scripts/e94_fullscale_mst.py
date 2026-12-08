"""E94 (docs/e94_protocol.md): Full-scale (N=21,500) unseen MST evaluation + graded
10-lamella DG lesion curve on Apple Silicon MPS fp32.

Combines E92 dg_4x10_s1.0_D2048 + lamellar DG/mossy topography + E91 drive-determined
65% granule bursting + Watson wiring + mossy_recall=1.0 at full mouse CA3 input count
(N=21,500, ~430 active cells/item), running the exact unseen 16-bg / 40-eval MST split
and graded lamellar recall silencing (0%, 20%, 30%, 50%, 70%, 100%).

    python -I scripts/e94_fullscale_mst.py --cond u0.19_T0.68 --r 0.8 --variant burst_win150 --arm 0.74
    python -I scripts/e94_fullscale_mst.py --cond u0.19_T0.68 --r 0.8 --variant burst_only --arm control
    python -I scripts/e94_fullscale_mst.py --cond u0.07_T0.68 --r 0.8 --variant burst_win150 --arm control
"""
import argparse
import copy
import json
import sys
import time
from pathlib import Path
from statistics import NormalDist

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e93_mst_lesion as e93    # noqa: E402
import e92_dale_dg as e92       # noqa: E402
import e91_ca3_dynamics as e91  # noqa: E402
import e91_mps as mps_accel     # noqa: E402
import e82_inhibition as e82    # noqa: E402
import e81_dynamics as e81      # noqa: E402
import e72_binding as b72       # noqa: E402

torch, fd, inp, rc = e92.torch, e92.fd, e92.inp, e92.rc
pr, qk, sc, ci = e93.pr, e93.qk, e93.sc, e93.ci
r47, r37 = e93.r47, e93.r37
modules = fd.modules
RES = r37.RESULTS

N_FULL = 21500
N_LAM = 10
LESION_ARMS = e93.LESION_ARMS
N_NORM = NormalDist()
C_FAM = e93.C_FAM
A_REP = e93.A_REP
PEOPLE = e93.PEOPLE
BL = e93.BL


def lamellar_lift_idx(n0, N, n_lam, gen):
    """Lift n0=3,400 (340/lamella) to N=21,500 (2,150/lamella) preserving exact lamellar blocks."""
    c0_per = n0 // n_lam
    cN_per = N // n_lam
    parts = []
    for lam in range(n_lam):
        lo = lam * c0_per
        hi = n0 if lam == n_lam - 1 else (lam + 1) * c0_per
        m = hi - lo
        tgt = (N - lam * cN_per) if lam == n_lam - 1 else cN_per
        reps = tgt // m
        rem = tgt - reps * m
        chunks = [lo + torch.randperm(m, generator=gen) for _ in range(reps)]
        if rem > 0:
            chunks.append(lo + torch.randperm(m, generator=gen)[:rem])
        parts.append(torch.cat(chunks))
    return torch.cat(parts)


@torch.no_grad()
def support_mps(P_bin, C_bin, A_dict, dev):
    """Compute E49 recurrent support ((A @ Pb) * A).sum(1) / ((A @ C) * A).sum(1) on MPS fp32
    without holding both 21,500x21,500 matrices on GPU simultaneously."""
    nums = {}
    Pb_d = P_bin.to(device=dev, dtype=torch.float32)
    for k, A in A_dict.items():
        Ad = A.to(device=dev, dtype=torch.float32)
        nums[k] = ((Ad @ Pb_d) * Ad).sum(1).cpu()
        del Ad
    del Pb_d
    if dev.type == "mps":
        torch.mps.empty_cache()

    out = {}
    C_d = C_bin.to(device=dev, dtype=torch.float32)
    for k, A in A_dict.items():
        Ad = A.to(device=dev, dtype=torch.float32)
        den = ((Ad @ C_d) * Ad).sum(1).cpu().clamp_min(1.0)
        out[k] = (nums[k] / den).tolist()
        del Ad
    del C_d
    if dev.type == "mps":
        torch.mps.empty_cache()
    return out


def build_weights_and_P(arm, S, stored, gen, ltp):
    """Build full 21,500x21,500 weight matrix W and binary potentiated matrix P (diagonal 0)."""
    C = (S > 0).float()
    C.fill_diagonal_(0.0)
    W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)
    if arm == "control":
        P = b72.rebuild(stored, C, 0.30, 0.0785, gen)
        P.fill_diagonal_(0.0)
        W = (W0 + (P * S) * ((ltp - 1.0) * fd.REC_BASE)).fill_diagonal_(0.0)
    else:
        T = float(arm)
        co = ((stored.T @ stored) > 0).float()
        P = (co * C).fill_diagonal_(0.0)
        W = (W0 + (co * S) * (T * fd.REC_BASE)).fill_diagonal_(0.0)
    return W, P, C


def capture_list_3400(cond, split, seed, idx, cfg, g, name, pairs, dg_gain):
    """Run 3,400-cell study + capture recall calls, mossy_raw, pp, stored, thorny, factor."""
    orig_dg = fd.dg_responses
    fd.dg_responses = lambda s, ds, dt, gains, cfg_: (
        e93.lamellar_dg_inhibition(ds, dg_gain, N_LAM, 0),
        e93.lamellar_dg_inhibition(dt, dg_gain, N_LAM, 0),
    )
    e81.CAP.clear()
    e81.KEEP.clear()
    e82.e78.CALLS["start"] = 0
    cap_extra = {}
    orig_rec = pr.ci._recall

    def rec_cap(mem, codes, condition, study, a_, W, block=128, pp_codes=None):
        if a_ == "intact":
            s = fd.SETTINGS[condition]
            pp = fd.perforant_input(mem.pp, codes if pp_codes is None else pp_codes, s["naive"], s["pp_ltp"])
            cap_extra["pp"] = pp.detach().cpu()
            cap_extra["dg_pattern"] = (study.dg_pattern > 0).float().detach().cpu()
            cap_extra["mossy_raw"] = study.mossy_raw.detach().cpu()
            cap_extra["k0"] = int(study.k)
        return orig_rec(mem, codes, condition, study, a_, W, block=block, pp_codes=pp_codes)

    pr.ci._recall = rec_cap
    try:
        pr.e34.ARMS[:] = ["intact"]
        out = pr.e34.one_list(cond, split, seed, idx, cfg, g, name, pairs)
    finally:
        fd.dg_responses = orig_dg
        pr.ci._recall = orig_rec

    assert e82.e78.CALLS["start"] > 0 and e81.KEEP, "silent start or capture missing"
    mem = e81.CAP["mem"]
    Wcap = e81.CAP["W"].float()
    Wrec = e81.KEEP[0][1].W.float()
    nz = Wcap > 0
    factor = (Wrec[nz] / Wcap[nz]).mean().item()
    return {
        "out": out,
        "n0": mem.S.shape[0],
        "stored0": (mem.stored > 0).float().detach().cpu(),
        "thorny0": e81.CAP["study"].thorny.bool().reshape(-1).detach().cpu(),
        "factor": factor,
        "pp0": cap_extra["pp"],
        "dg_pat0": cap_extra["dg_pattern"],
        "k0": cap_extra["k0"],
        "keep_calls": list(e81.KEEP),
    }


def make_fullscale_calls(keep_calls, lift_idx, n0):
    """Lift captured 3,400-cell recall calls to N=21,500 (no dense W needed on CPU)."""
    calls = []
    for ext, _, fire, n, kw in keep_calls:
        cells = copy.copy(fire.cells)
        for k, v in list(vars(cells).items()):
            setattr(cells, k, e81.cols(v, lift_idx, n0))
        f2 = fd.Fire(gain=fire.gain, cells=cells, k=fire.k)
        calls.append((e81.cols(ext, lift_idx, n0), None, f2, n,
                      {k: e81.cols(v, lift_idx, n0) for k, v in kw.items()}))
    return calls


def apply_lamellar_lesion(calls, n_les):
    """Return a shallow copy of calls with mossy, mossy_single, and ffi zeroed on silenced lamellae."""
    if n_les == 0:
        return calls
    cut = (N_LAM - n_les) * (N_FULL // N_LAM)
    out = []
    for ext, rec, fire, n, kw in calls:
        kw2 = dict(kw)
        for key in ("mossy", "mossy_single", "ffi"):
            if kw2.get(key) is not None:
                t = kw2[key].clone()
                t[:, cut:] = 0.0
                kw2[key] = t
        out.append((ext, rec, fire, n, kw2))
    return out


def variant_kw(variant):
    if variant == "burst_only":
        return dict(n_steps=None, count_from=0, ach_rec=False, start_lo=0.60)
    elif variant == "burst_win150":
        return dict(n_steps=fd.steps_of(150.0), count_from=fd.steps_of(94.0), ach_rec=False, start_lo=0.80)
    raise ValueError(f"Unknown variant {variant}")


def build_full_list_state(cap, arm, ltp, split, seed, idx, dev):
    """Lift one captured list to N=21,500, build Watson S, W, P, C, lifted calls, and A_dict."""
    seed_net = rc.derive("e94 lift", split, seed, idx)
    gen_lift = torch.Generator().manual_seed(seed_net)
    lift_idx = lamellar_lift_idx(cap["n0"], N_FULL, N_LAM, gen_lift)
    thorny = cap["thorny0"][lift_idx]
    stored = cap["stored0"][:, lift_idx]

    s_seed = rc.derive("e94 S", split, seed, idx)
    S = fd.recurrent_scale(N_FULL, thorny, fd.WATSON_RATES, s_seed).float()
    gen_w = torch.Generator().manual_seed(rc.derive("e94 W", split, seed, idx, arm))
    W, P, C = build_weights_and_P(arm, S, stored, gen_w, ltp)

    calls = make_fullscale_calls(cap["keep_calls"], lift_idx, cap["n0"])
    e82.set_s(calls, thorny, e82.S_MODEL)
    # Note: e93 runs with pr.patched({"mossy_recall": 1.0}) so captured calls already have mossy x 1.0!

    # Build feedforward-selected assemblies A for all 6 lamellar lesion arms
    pp_N = cap["pp0"][:, lift_idx]
    A_in = cap["dg_pat0"][:, lift_idx]
    k_N = int(round(cap["k0"] * N_FULL / cap["n0"]))
    A_dict = {"intact": A_in}
    for arm_name, n_les in LESION_ARMS:
        if n_les == 0:
            continue
        if n_les == N_LAM:
            A_dict[arm_name] = (modules.kwta(pp_N.float(), k_N) > 0).float()
        else:
            cut = (N_LAM - n_les) * (N_FULL // N_LAM)
            k_les = int(round(k_N * n_les / N_LAM))
            A_p = torch.zeros_like(A_in)
            A_p[:, :cut] = A_in[:, :cut]
            if k_les > 0:
                A_p[:, cut:] = (modules.kwta(pp_N[:, cut:].float(), k_les) > 0).float()
            A_dict[arm_name] = A_p

    sups = support_mps(P, C, A_dict, dev)
    del S, P, C, A_dict, pp_N, A_in

    rec_mps = mps_accel.MPSRecurrent(W * cap["factor"], dev=dev)
    del W
    return {
        "thorny": thorny,
        "stored": stored,
        "calls": calls,
        "sups": sups,
        "rec_mps": rec_mps,
    }


def auc_score(pos, neg):
    """Exact Mann-Whitney U / ROC AUC of pos > neg."""
    if not pos or not neg:
        return float("nan")
    # Sort combined for O((n+m) log(n+m))
    s_neg = sorted(neg)
    import bisect
    wins = 0.0
    for x in pos:
        lo = bisect.bisect_left(s_neg, x)
        hi = bisect.bisect_right(s_neg, x)
        wins += lo + 0.5 * (hi - lo)
    return round(wins / (len(pos) * len(neg)), 4)


def score_lists_full(bg_lists, ev_lists):
    """Exact E52/E71/E93 unseen scoring + criterion-free AUC & athorny diagnostics."""
    res = e93.score_lists(bg_lists, ev_lists)
    for arm, _ in LESION_ARMS:
        B_rep, B_lure, B_foil, fc_all, ath_all = [], [], [], [], []
        for L in ev_lists:
            ad = L[arm]
            fc_all.extend(ad["final_cells"])
            ath_all.append(ad["athorny_share"])
            for i, t in enumerate(L["types"]):
                b = ad["best_overlap"][i]
                if t == 0:
                    B_rep.append(b)
                elif t == 1:
                    B_lure.append(b)
                else:
                    B_foil.append(b)
        res[arm]["auc_rep_vs_foil"] = auc_score(B_rep, B_foil)
        res[arm]["auc_lure_vs_foil"] = auc_score(B_lure, B_foil)
        res[arm]["mean_final_cells"] = round(sum(fc_all) / max(len(fc_all), 1), 1)
        res[arm]["mean_athorny_share"] = round(sum(ath_all) / max(len(ath_all), 1), 4)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cond", required=True, choices=["u0.07_T0.68", "u0.19_T0.68"])
    ap.add_argument("--r", type=float, default=0.8)
    ap.add_argument("--variant", required=True, choices=["burst_only", "burst_win150"])
    ap.add_argument("--arm", required=True, choices=["control", "0.74"])
    ap.add_argument("--bg-seeds", type=int, default=4)
    ap.add_argument("--ev-seeds", type=int, default=10)
    ap.add_argument("--lists-per-seed", type=int, default=4)
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--out-suffix", default="")
    a = ap.parse_args()

    dev = mps_accel.get_device()
    print(f"E94 starting: {a.cond} R={a.r} {a.variant}_{a.arm} on device={dev}", flush=True)

    torch.set_num_threads(a.threads)
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e82.e78.install()

    # Install drive-determined 65% bursting calling the LIVE fd.dg_responses
    # (so lamellar_dg_inhibition sees all 600 active GCs -> 390 bursting GCs, exact 65%).
    orig_study_init = fd.Study.__init__

    def drive_burst_mask(drive, active):
        out = torch.zeros_like(active, dtype=torch.bool)
        for i in range(active.shape[0]):
            on = (active[i] > 0).nonzero().flatten()
            if len(on) == 0:
                continue
            n_burst = max(1, int(round(fd.GRANULE_BURST_SHARE * len(on))))
            top = drive[i, on].topk(n_burst).indices
            out[i, on[top]] = True
        return out

    def study_init_live_drive_bursts(self, shared, condition, cfg, gains, keep_weights=False):
        s_ = fd.SETTINGS[condition]
        dg_s, dg_t = fd.dg_responses(s_, shared.drive_study, shared.drive_test, gains, cfg)
        old_bs, old_bt = shared.bursts_study, shared.bursts_test
        shared.bursts_study = drive_burst_mask(shared.drive_study, dg_s)
        shared.bursts_test = drive_burst_mask(shared.drive_test, dg_t)
        try:
            orig_study_init(self, shared, condition, cfg, gains, keep_weights=keep_weights)
        finally:
            shared.bursts_study, shared.bursts_test = old_bs, old_bt

    fd.Study.__init__ = study_init_live_drive_bursts

    e92.N_COLS_EC = 2048
    e92.ColumnarInputs.R_VALUE = a.r
    inp.ListInputs = e92.ColumnarInputs
    rc.MossyFibres = e93.LamellarMossyFibres

    def make_dale_dg(in_dim, units, k, gamma=0.95, knockout=0.25, seed=0, block=512):
        return e92.DaleConvergentDG(in_dim, units, k, gamma, knockout, seed=seed, block=block,
                                    d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)

    rc.StreamDG = make_dale_dg

    li0 = e92.ColumnarInputs(a.cond, "background", 0, 0)
    dg_cal = make_dale_dg(inp.N_UNITS, 30000, 600, seed=0)
    dg_gain, dg_mean, _ = e93.calibrate_lamellar_dg_gain(dg_cal, li0.study, N_LAM)
    print(f"E94 calibrated lamellar DG gain = {dg_gain:.6g} (active {dg_mean:.1f})", flush=True)

    cfg, base = pr.e34.setup(a.threads)
    u = a.cond.split("_")[0][1:]
    gz = json.loads(r47.gpath(u).read_text())
    pairs = inp.mst_pairs()
    vkw = variant_kw(a.variant)

    tag = f"e94_mst_N21500_{a.cond}_R{a.r}_{a.variant}_{a.arm}{a.out_suffix}.json"
    path = RES / tag
    if path.is_file():
        rec = json.loads(path.read_text())
        m_cal = rec["m_cal"]
        print(f"E94 resuming {tag} with m_cal={m_cal}", flush=True)
    else:
        rec = None
        m_cal = None

    with pr.patched({"mossy_recall": 1.0}), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(r47.OVER)
        s["rates"] = fd.WATSON_RATES
        ltp = s["rec_ltp"]
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = dg_gain
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": gz["study"]["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}

        # Calibrate recall gain multiplier m_cal on background s0 l0 (zero behavior fit!)
        if m_cal is None:
            t0 = time.time()
            cap0 = capture_list_3400(a.cond, "background", 0, 0, cfg, g, name, pairs, dg_gain)
            st0 = build_full_list_state(cap0, a.arm, ltp, "background", 0, 0, dev)
            target_k = st0["stored"].sum(1).mean().item()
            m_cal, trace = mps_accel.fit_mps(st0["calls"], st0["rec_mps"], target_k, **vkw)
            m_cal = round(m_cal, 4)
            print(f"E94 calibrated m_cal={m_cal} (target={target_k:.1f}, trace={trace[-1]}) in {time.time()-t0:.1f}s", flush=True)
            del st0["rec_mps"]
            if dev.type == "mps":
                torch.mps.empty_cache()
            rec = {
                "experiment": "e94_fullscale_mst",
                "N": N_FULL,
                "cond": a.cond,
                "R": a.r,
                "variant": a.variant,
                "arm": a.arm,
                "dg_spec": "dg_4x10_s1.0_D2048_lamellar10",
                "dg_gain": dg_gain,
                "m_cal": m_cal,
                "m_trace": trace,
                "target_k": round(target_k, 1),
                "backend": str(dev),
                "background": [],
                "evaluation": [],
            }
            path.write_text(json.dumps(rec, indent=1))

        for split, seeds in [("background", list(range(0, a.bg_seeds))),
                             ("evaluation", list(range(600, 600 + a.ev_seeds)))]:
            done = {(x["seed"], x["list"]) for x in rec[split]}
            for seed in seeds:
                for i in range(a.lists_per_seed):
                    if (seed, i) in done:
                        continue
                    t0 = time.time()
                    cap = capture_list_3400(a.cond, split, seed, i, cfg, g, name, pairs, dg_gain)
                    st = build_full_list_state(cap, a.arm, ltp, split, seed, i, dev)
                    stored = st["stored"]
                    S_sum = stored.sum(1)[None, :].clamp_min(1.0)
                    ath_mask = (~st["thorny"])[None, :].float()

                    row = {
                        "seed": seed, "list": i,
                        "types": cap["out"]["types"],
                        "bins": cap["out"]["bins"],
                        "T": cap["out"]["T"],
                    }
                    for arm_name, n_les in LESION_ARMS:
                        calls_l = apply_lamellar_lesion(st["calls"], n_les)
                        J = mps_accel.window_mps(calls_l, st["rec_mps"], m_cal,
                                                 vkw["n_steps"], vkw["count_from"], vkw["ach_rec"])
                        B = ((J @ stored.T) / S_sum).max(1).values.tolist()
                        fc = J.sum(1).int().tolist()
                        ath = ((J * ath_mask).sum() / J.sum().clamp_min(1.0)).item()
                        row[arm_name] = {
                            "support": st["sups"][arm_name],
                            "best_overlap": B,
                            "final_cells": fc,
                            "athorny_share": round(ath, 4),
                        }
                    row["seconds"] = round(time.time() - t0, 1)
                    del st["rec_mps"]
                    if dev.type == "mps":
                        torch.mps.empty_cache()

                    rec[split].append(row)
                    tmp = path.with_suffix(".tmp")
                    tmp.write_text(json.dumps(rec))
                    tmp.replace(path)
                    intact_b = row["intact"]["best_overlap"]
                    ty = row["types"]
                    bf = sum(b for b, t in zip(intact_b, ty) if t == 2) / 64.0
                    bl = sum(b for b, t in zip(intact_b, ty) if t == 1) / 64.0
                    br = sum(b for b, t in zip(intact_b, ty) if t == 0) / 64.0
                    print(f"E94 {a.cond} {a.variant}_{a.arm} {split} s{seed} l{i} "
                          f"({row['seconds']}s) B=[r:{br:.3f} l:{bl:.3f} f:{bf:.3f}] "
                          f"fc={sum(row['intact']['final_cells'])/192:.0f} ath={row['intact']['athorny_share']}",
                          flush=True)

    summary = score_lists_full(rec["background"], rec["evaluation"])
    rec["summary"] = summary
    path.write_text(json.dumps(rec, indent=1))
    print(f"\n=== E94 SUMMARY: {a.cond} R={a.r} {a.variant}_{a.arm} ===")
    print(json.dumps(summary, indent=1))
    print("PEOPLE:", PEOPLE)
    print("PATIENT BL:", BL)


if __name__ == "__main__":
    main()
