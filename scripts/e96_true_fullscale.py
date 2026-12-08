"""E96 (docs/e96_protocol.md, pre-registered commit e5f3cfa):
True zero-copying N=21,500 CA3 vs. live-burst N=3,400 CA3 on Apple Silicon MPS fp32.

Eliminates E81's 6.3x cell-copying shortcut completely: every one of the N CA3 cells has
independent subtype assignment (76% thorny / 24% athorny), independent log-normal rheobase,
independent lamellar mossy inputs (280/cell from its own 3,000-GC lamella), independent
perforant-path inputs (3,750/cell from 20,449 EC units), independent Watson (2025) recurrent
wiring, and direct N-cell cholinergic study + recall dynamics on MPS fp32.

    python -I scripts/e96_true_fullscale.py partA
    python -I scripts/e96_true_fullscale.py mst --N 3400  --cond u0.19_T0.68 --arm control
    python -I scripts/e96_true_fullscale.py mst --N 3400  --cond u0.19_T0.68 --arm 0.74
    python -I scripts/e96_true_fullscale.py mst --N 3400  --cond u0.07_T0.68 --arm control
    python -I scripts/e96_true_fullscale.py mst --N 21500 --cond u0.07_T0.68 --arm control
    python -I scripts/e96_true_fullscale.py mst --N 21500 --cond u0.07_T0.68 --arm 0.74
    python -I scripts/e96_true_fullscale.py mst --N 21500 --cond u0.19_T0.68 --arm control
    python -I scripts/e96_true_fullscale.py mst --N 21500 --cond u0.19_T0.68 --arm 0.74
"""
import argparse
import bisect
import json
import math
import statistics
import sys
import time
from pathlib import Path
from statistics import NormalDist

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e94_fullscale_mst as e94   # noqa: E402
import e93_mst_lesion as e93      # noqa: E402
import e92_dale_dg as e92         # noqa: E402
import e91_mps as mps_accel       # noqa: E402
import e81_dynamics as e81        # noqa: E402
import e72_binding as b72         # noqa: E402

torch, fd, inp, rc = e94.torch, e94.fd, e94.inp, e94.rc
pr, qk, sc, ci = e94.pr, e94.qk, e94.sc, e94.ci
r47, r37 = e94.r47, e94.r37
modules = fd.modules
RES = r37.RESULTS

N_LAM = 10
PP_DEGREE = 3750
PP_LTP = 1.567
REC_LTP = 1.78
PLATEAU_P = 0.30
EVENT_F = 0.0785
C_FAM = e93.C_FAM
A_REP = e93.A_REP
N_NORM = NormalDist()
LESION_ARMS_E96 = [("intact", 0), ("lesion_20", 2), ("half_dg", 5), ("no_dg", 10)]


def drive_burst_mask(drive, active):
    """Top 65% most strongly driven active granule cells burst (exact Pernia-Andrade & Jonas 2014 share)."""
    out = torch.zeros_like(active, dtype=torch.bool)
    for i in range(active.shape[0]):
        on = (active[i] > 0).nonzero().flatten()
        if len(on) == 0:
            continue
        n_burst = max(1, int(round(fd.GRANULE_BURST_SHARE * len(on))))
        top = drive[i, on].topk(n_burst).indices
        out[i, on[top]] = True
    return out


def wire_perforant_idx(n_ca3, ec_dim, seed, in_degree=PP_DEGREE, block=256):
    """Draw (n_ca3, in_degree) int16 EC indices matching rc.wire_perforant without 440MB dense bool."""
    g = torch.Generator().manual_seed(rc.derive("perforant", seed, "wiring"))
    idx = torch.empty((n_ca3, in_degree), dtype=torch.int16)
    for start in range(0, n_ca3, block):
        stop = min(start + block, n_ca3)
        sub = torch.rand(stop - start, ec_dim, generator=g).topk(in_degree, dim=1, largest=False).indices
        idx[start:stop] = sub.to(torch.int16)
    return idx


@torch.no_grad()
def compute_perforant_drive(act_bool, pp_idx, pp_pot=None, pp_ltp=PP_LTP, dev=None, block=256):
    """Compute exact fd.perforant_input = PP_BASE * (counts + (pp_ltp - 1) * pot_hits) in blocks."""
    B = act_bool.shape[0]
    N = pp_idx.shape[0]
    use_mps = dev is not None and dev.type == "mps"
    act_f = act_bool.float().to(dev if use_mps else "cpu")
    out = torch.empty((B, N), dtype=torch.float32)
    for a in range(0, N, block):
        b = min(a + block, N)
        idx_b = pp_idx[a:b].long().to(dev if use_mps else "cpu")
        hits = act_f[:, idx_b]  # (B, b-a, deg)
        cnt = hits.sum(dim=2)
        if pp_pot is not None:
            pot_b = pp_pot[a:b].to(dev if use_mps else "cpu", dtype=torch.float32)
            ph = (hits * pot_b[None]).sum(dim=2)
            val = fd.PP_BASE * (cnt + (pp_ltp - 1.0) * ph)
        else:
            val = fd.PP_BASE * cnt
        out[:, a:b] = val.cpu()
        del idx_b, hits
    if use_mps:
        del act_f
        torch.mps.empty_cache()
    return out


def potentiate_perforant_plateau(stored, act_bool, pp_idx, seed, p=PLATEAU_P, f=EVENT_F):
    """Exact plateau/per-event perforant potentiation matching cand_p0.30 (p=0.30, f=0.0785)."""
    n, deg = pp_idx.shape
    pp_pot = torch.zeros((n, deg), dtype=torch.bool)
    g = torch.Generator().manual_seed(rc.derive("e96 pp_pot", seed))
    for i in range(stored.shape[0]):
        on = (stored[i] > 0).nonzero().flatten()
        k = len(on)
        if k == 0:
            continue
        plateau = torch.rand(k, generator=g) < p
        elig = act_bool[i][pp_idx[on].long()]  # (k, deg) bool
        keep = torch.rand((k, deg), generator=g) < f
        keep[plateau] = True
        pp_pot[on] |= (elig & keep)
    return pp_pot


def get_base_setting():
    """Return exact cand_p0.30 / E47 / Watson setting dictionary."""
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    ci.adapted_rule_unpatched(fd.ADAPT, fd.REARM_MS)
    with pr.patched({"mossy_recall": 1.0}), sc.registered(pr.e34.ARM_INDEX) as (_, s):
        s_copy = dict(s)
        s_copy.update(r47.OVER)
        s_copy["rates"] = fd.WATSON_RATES
        s_copy["mossy_recall"] = 1.0
        return s_copy


def build_list_true_N(cond, R_val, split, seed, lst_idx, N, dg_gain, s_set, pairs, dev,
                      study_gain=None, arm="control"):
    """Build a 100% genuine zero-copying N-cell CA3 list from EC -> DG -> Study -> Potentiation."""
    e92.N_COLS_EC = 2048
    e92.ColumnarInputs.R_VALUE = R_val
    li = e92.ColumnarInputs(cond, split, seed, lst_idx, pairs)
    net_seed = seed * 1000 + lst_idx

    dg = e92.DaleConvergentDG(inp.N_UNITS, 30000, 600, seed=net_seed,
                              d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)
    dr_s = dg.drive(li.study)
    dr_t = dg.drive(li.test)
    dg_s = e93.lamellar_dg_inhibition(dr_s, dg_gain, N_LAM, 0)
    dg_t = e93.lamellar_dg_inhibition(dr_t, dg_gain, N_LAM, 0)
    bursts_s = drive_burst_mask(dr_s, dg_s)
    bursts_t = drive_burst_mask(dr_t, dg_t)

    # True N independent CA3 cells across 10 lamellae!
    mossy = e93.LamellarMossyFibres(30000, N, in_degree=280, seed=net_seed, n_lam=N_LAM)
    pp_idx = wire_perforant_idx(N, inp.N_UNITS, net_seed, in_degree=PP_DEGREE)

    # Exact foundations.study_parts for N independent cells
    exc_s, single_s, ffi_s, thorny, theta = fd.study_parts(s_set, N, mossy, dg_s, net_seed, bursts_s)
    S = fd.recurrent_scale(N, thorny, fd.WATSON_RATES, net_seed).float()
    W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)

    # Perforant input at study (cholinergic suppression x 0.645, unpotentiated)
    act_s = (li.study > 0)
    act_t = (li.test > 0)
    f_st = fd.ach_at(s_set, "study")
    pp_s = compute_perforant_drive(act_s, pp_idx, pp_pot=None, dev=dev) * f_st["pp"]

    # Study dynamics on MPS fp32 (56 ms, ACh on: rec x 0.424, thorny onset burst, no adapt)
    cells_st = fd.make_cells(s_set, theta, thorny, phase="study")
    n_study_steps = fd.steps_of(fd.STUDY_WINDOW_MS)
    rec_st = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)

    def run_study(g_st):
        fire_st = fd.Fire(gain=g_st, cells=cells_st)
        st0 = fd.State(torch.zeros_like(pp_s))
        _, _, _, joined = mps_accel.step_dynamics_mps(
            st0, pp_s, rec_st, fire_st, n_study_steps,
            mossy=exc_s, facilitation=fd.FACILITATION,
            ffi=ffi_s, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=single_s,
        )
        return joined.float()

    target_k = round(0.02 * N)
    if study_gain is None:
        # Bisect scalar study_gain on s0 l0 so mean stored cells == 2.0% of N
        lo, hi = 0.001, 0.5
        while run_study(lo).sum(1).mean().item() < target_k and lo > 1e-6:
            lo *= 0.25
        while run_study(hi).sum(1).mean().item() > target_k and hi < 50.0:
            hi *= 2.0
        for _ in range(14):
            mid = 0.5 * (lo + hi)
            m_act = run_study(mid).sum(1).mean().item()
            if abs(m_act - target_k) <= max(1.0, 0.015 * target_k):
                break
            lo, hi = (lo, mid) if m_act < target_k else (mid, hi)
        study_gain = round(mid, 6)

    stored = run_study(study_gain)
    del rec_st, pp_s, exc_s, single_s, ffi_s
    if dev.type == "mps":
        torch.mps.empty_cache()

    # Potentiate recurrents and perforant synapses from TRUE N-cell stored patterns!
    gen_w = torch.Generator().manual_seed(rc.derive("e96 W", net_seed, arm))
    W, P, C = e94.build_weights_and_P(arm, S, stored, gen_w, REC_LTP)
    del S, W0
    pp_pot = potentiate_perforant_plateau(stored, act_s, pp_idx, net_seed, p=PLATEAU_P, f=EVENT_F)
    pp_t = compute_perforant_drive(act_t, pp_idx, pp_pot=pp_pot, pp_ltp=PP_LTP, dev=dev)
    del pp_idx, pp_pot

    # Recall mossy & FFI at mossy_recall = 1.0
    mask = thorny.float()[None, :]
    exc_t, single_t = fd.mossy_excitation(mossy, dg_t, bursts_t, s_set["mossy"] * 1.0, mask)
    ffi_t = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t) * mask, s_set["ffi"] * 1.0,
                                      s_set["spread"], thorny)
    mossy_raw_t = mossy.drive(dg_t) * mask
    cells_rec = fd.make_cells(s_set, theta, thorny, phase="recall")
    cells_rec.inh_scale = torch.where(thorny, torch.tensor(1.0), torch.tensor(float(fd.ATHORNY_INHIBITION)))

    return {
        "li": li,
        "N": N,
        "study_gain": study_gain,
        "stored": stored,
        "thorny": thorny,
        "W": W,
        "P": P,
        "C": C,
        "pp_t": pp_t,
        "exc_t": exc_t,
        "single_t": single_t,
        "ffi_t": ffi_t,
        "mossy_raw_t": mossy_raw_t,
        "cells_rec": cells_rec,
        "target_k": target_k,
    }


def run_recall_mps(st, rec_mps, g_rec, variant="burst_win150", n_les=0):
    """Run recall on MPS fp32 with optional lamellar silencing of n_les / 10 lamellae."""
    N = st["N"]
    exc = st["exc_t"]
    sgl = st["single_t"]
    ffi = st["ffi_t"]
    if n_les > 0:
        cut = (N_LAM - n_les) * (N // N_LAM)
        exc = exc.clone(); exc[:, cut:] = 0.0
        sgl = sgl.clone(); sgl[:, cut:] = 0.0
        ffi = ffi.clone(); ffi[:, cut:] = 0.0

    fire = fd.Fire(gain=g_rec, cells=st["cells_rec"])
    if variant == "burst_only":
        n_steps, cf = fd.steps_of(fd.RECALL_WINDOW_MS), 0
    else:
        n_steps, cf = fd.steps_of(150.0), fd.steps_of(94.0)

    _, _, _, joined = mps_accel.step_dynamics_mps(
        fd.State(torch.zeros_like(st["pp_t"])), st["pp_t"], rec_mps, fire, n_steps,
        mossy=exc, facilitation=fd.FACILITATION,
        ffi=ffi, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
        mossy_single=sgl, count_from=cf,
    )
    return joined.float()


def bisect_recall_gain(st, rec_mps, variant="burst_win150"):
    tgt = st["stored"].sum(1).mean().item()
    lo, hi = 0.001, 0.5
    while run_recall_mps(st, rec_mps, lo, variant, 0).sum(1).mean().item() < tgt and lo > 1e-6:
        lo *= 0.25
    while run_recall_mps(st, rec_mps, hi, variant, 0).sum(1).mean().item() > tgt and hi < 50.0:
        hi *= 2.0
    mid = 0.5 * (lo + hi)
    for _ in range(14):
        mid = 0.5 * (lo + hi)
        n = run_recall_mps(st, rec_mps, mid, variant, 0).sum(1).mean().item()
        if abs(n - tgt) <= max(1.0, 0.015 * tgt):
            break
        lo, hi = (lo, mid) if n < tgt else (mid, hi)
    return round(mid, 6), round(n, 1)


def phys_metrics(li, J, stored, thorny, cond):
    from trisynapsnet.model import entorhinal as ec
    ty = li.lst["types"]
    src = li.lst["paired"]
    rep = (ty == 0) & (src >= 0)
    lure = (ty == 1) & (src >= 0)
    foil = (ty == 2)
    nj = J.sum(1)
    exact = ((J[rep] * stored[src[rep]]).sum(1) / stored[src[rep]].sum(1).clamp_min(1)).mean().item()
    share = ((J[rep] * stored[src[rep]]).sum(1) / nj[rep].clamp_min(1)).mean().item()
    foil_best = ((J[foil] @ stored.T) / stored.sum(1)[None, :].clamp_min(1)).max(1).values.mean().item()
    ath = ((J * (~thorny)[None, :].float()).sum() / J.sum().clamp_min(1)).item()

    n_st = stored.shape[0]
    def avg_phi(mask, use_src=True):
        idxs = torch.nonzero(mask).flatten().tolist()
        return sum(ec.pair_score(J[k], stored[int(src[k])] if use_src else stored[k % n_st]) for k in idxs) / max(1, len(idxs))
    p_rep = avg_phi(rep, True)
    p_lure = avg_phi(lure, True)
    p_foil = avg_phi(foil, False)
    ca3_keep = (p_lure - p_foil) / max(p_rep - p_foil, 1e-6)

    # Actual EC keep on this list
    def ec_phi(mask, use_src=True):
        idxs = torch.nonzero(mask).flatten().tolist()
        return sum(ec.pair_score(li.test[k], li.study[int(src[k])] if use_src else li.study[k % n_st]) for k in idxs) / max(1, len(idxs))
    ec_r, ec_l, ec_f = ec_phi(rep, True), ec_phi(lure, True), ec_phi(foil, False)
    ec_keep = (ec_l - ec_f) / max(ec_r - ec_f, 1e-6)

    return {
        "stored_mean": round(stored.sum(1).mean().item(), 1),
        "joined_all": round(nj.mean().item(), 1),
        "athorny_share": round(ath, 4),
        "exact_copy_overlap": round(exact, 3),
        "stored_share": round(share, 3),
        "foil_best_overlap": round(foil_best, 3),
        "phi_repeat": round(p_rep, 4),
        "phi_lure": round(p_lure, 4),
        "phi_foil": round(p_foil, 4),
        "ca3_keep": round(ca3_keep, 4),
        "keep_ratio_nom": round(ca3_keep / 0.6815, 3),
        "keep_ratio_act": round(ca3_keep / max(ec_keep, 1e-6), 3),
        "ec_keep_act": round(ec_keep, 4),
    }


def run_part_a(dev, threads=6):
    """Part A: True zero-copying N=21,500 physiological verification across all 4 (u, R) corners."""
    torch.set_num_threads(threads)
    s_set = get_base_setting()
    pairs = inp.mst_pairs()
    out_path = RES / "e96_partA_true_N21500.json"
    res = json.loads(out_path.read_text()) if out_path.is_file() else {"experiment": "e96_partA", "N": 21500, "zero_copying": True, "corners": {}}

    for u_str in ("0.07", "0.19"):
        cond = f"u{u_str}_T0.68"
        for R_val in (0.80, 0.67):
            ckey = f"u{u_str}_R{R_val}"
            crow = res["corners"].setdefault(ckey, {})
            # Calibrate lamellar DG gain once per corner
            e92.N_COLS_EC = 2048
            e92.ColumnarInputs.R_VALUE = R_val
            li0 = e92.ColumnarInputs(cond, "background", 0, 0, pairs)
            dg0 = e92.DaleConvergentDG(inp.N_UNITS, 30000, 600, seed=0,
                                       d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)
            dg_gain, dg_act, _ = e93.calibrate_lamellar_dg_gain(dg0, li0.study, N_LAM)
            study_gain_cached = None

            for arm in ("control", "0.74"):
                need = [v for v in ("burst_only", "burst_win150") if f"{v}_{arm}" not in crow]
                if not need:
                    continue
                t0 = time.time()
                st = build_list_true_N(cond, R_val, "background", 0, 0, 21500, dg_gain, s_set, pairs, dev,
                                       study_gain=study_gain_cached, arm=arm)
                study_gain_cached = st["study_gain"]
                d_val = round(e81.separation(st["W"], st["stored"], st["thorny"]), 2)
                rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
                del st["W"], st["P"], st["C"]

                for var in need:
                    t1 = time.time()
                    g_rec, fc = bisect_recall_gain(st, rec_mps, var)
                    J = run_recall_mps(st, rec_mps, g_rec, var, 0)
                    m = phys_metrics(st["li"], J, st["stored"], st["thorny"], cond)
                    m.update({"N": 21500, "zero_copying": True, "d_measured": d_val,
                              "dg_gain": dg_gain, "study_gain": study_gain_cached,
                              "recall_gain": g_rec, "seconds": round(time.time() - t1, 1)})
                    crow[f"{var}_{arm}"] = m
                    print(f"E96-PartA {ckey} {var}_{arm:7s} | d'={d_val:4.2f} st={m['stored_mean']:.0f} "
                          f"rep={m['exact_copy_overlap']:.3f} keep={m['keep_ratio_nom']:.3f}({m['keep_ratio_act']:.3f}) "
                          f"foil={m['foil_best_overlap']:.3f} ath={m['athorny_share']} ({m['seconds']}s)", flush=True)
                    out_path.write_text(json.dumps(res, indent=1))
                del rec_mps
                if dev.type == "mps":
                    torch.mps.empty_cache()


def score_lists_honest(bg_lists, ev_lists):
    """Exact E52/E93/E94 scoring + honest CA3-vs-familiarity attribution + 40-list spreads + bin monotonicity."""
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

    for arm, _ in LESION_ARMS_E96:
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

        # Exact CA3-vs-familiarity attribution
        lures = [x for x in it if x["t"] == 1]
        reps = [x for x in it if x["t"] == 0]
        l_new = sum(1 for x in lures if x["B"] <= n)
        l_sup = sum(1 for x in lures if x["B"] > n and x["sup"] > s)
        l_fam = sum(1 for x in lures if x["B"] > n and x["sup"] <= s)
        l_fam_old = sum(1.0 - N_NORM.cdf(C_FAM - 0.68 * x["T"] / mT) for x in lures if x["B"] > n and x["sup"] <= s)
        r_sup = sum(1 for x in reps if x["B"] > n and x["sup"] > s)
        ar["attribution"] = {
            "lure_ca3_new": round(l_new / max(1, len(lures)), 3),
            "lure_ca3_sup_old": round(l_sup / max(1, len(lures)), 3),
            "lure_fam_route": round(l_fam / max(1, len(lures)), 3),
            "lure_fam_old": round(l_fam_old / max(1, len(lures)), 3),
            "repeat_ca3_sup_old": round(r_sup / max(1, len(reps)), 3),
        }

        # Per-list LDI and REC spreads across the 40 unseen lists
        ldis, recs = [], []
        B_rep, B_lure, B_foil, fc_all, ath_all = [], [], [], [], []
        for L in ev_lists:
            ad = L[arm]
            fc_all.extend(ad["final_cells"])
            ath_all.append(ad["athorny_share"])
            lsim = fsim = rold = fold = lcnt = fcnt = rcnt = 0.0
            for i, t in enumerate(L["types"]):
                B, sup, T = ad["best_overlap"][i], ad["support"][i], L["T"][i]
                if t == 0:
                    B_rep.append(B); rcnt += 1
                    if B > n:
                        rold += 1.0 if sup > s else (1.0 - N_NORM.cdf(C_FAM - 1.42))
                elif t == 1:
                    B_lure.append(B); lcnt += 1
                    if B > n and sup <= s:
                        lsim += N_NORM.cdf(C_FAM - 0.68 * T / mT)
                else:
                    B_foil.append(B); fcnt += 1
                    if B > n:
                        p = 1.0 if sup > s else (1.0 - N_NORM.cdf(C_FAM - 0.0))
                        fold += p
                        fsim += (1.0 - p)
            ldis.append(lsim / max(1, lcnt) - fsim / max(1, fcnt))
            recs.append(rold / max(1, rcnt) - fold / max(1, fcnt))

        ar["ldi_spread"] = {
            "mean": round(statistics.mean(ldis), 3),
            "sd": round(statistics.stdev(ldis), 3) if len(ldis) > 1 else 0.0,
            "min": round(min(ldis), 3), "max": round(max(ldis), 3),
        }
        ar["rec_spread"] = {
            "mean": round(statistics.mean(recs), 3),
            "sd": round(statistics.stdev(recs), 3) if len(recs) > 1 else 0.0,
            "min": round(min(recs), 3), "max": round(max(recs), 3),
        }
        ar["auc_rep_vs_foil"] = e94.auc_score(B_rep, B_foil)
        ar["auc_lure_vs_foil"] = e94.auc_score(B_lure, B_foil)
        ar["mean_final_cells"] = round(sum(fc_all) / max(1, len(fc_all)), 1)
        ar["mean_athorny_share"] = round(sum(ath_all) / max(1, len(ath_all)), 4)

        by_bin = {}
        bin_olds = []
        for b in sorted({x["bin"] for x in it if x["t"] == 1}):
            xs_b = [x for x in it if x["t"] == 1 and x["bin"] == b]
            v = eval_set(xs_b, mus[1])
            by_bin[str(b)] = v
            bin_olds.append(v[0])
        ar["lure_by_bin"] = by_bin
        ar["bins_strictly_monotonic"] = all(bin_olds[k] > bin_olds[k + 1] for k in range(len(bin_olds) - 1)) if len(bin_olds) == 5 else False
        res[arm] = ar
    return res


def run_part_b_mst(N, cond, arm, variant="burst_win150", R_val=0.80,
                   bg_seeds=4, ev_seeds=10, lists_per_seed=4, threads=6, dev=None):
    """Part B: 16 bg + 40 unseen eval lists for TRUE N-cell CA3 (zero copying)."""
    torch.set_num_threads(threads)
    s_set = get_base_setting()
    pairs = inp.mst_pairs()

    e92.N_COLS_EC = 2048
    e92.ColumnarInputs.R_VALUE = R_val
    li0 = e92.ColumnarInputs(cond, "background", 0, 0, pairs)
    dg0 = e92.DaleConvergentDG(inp.N_UNITS, 30000, 600, seed=0,
                               d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)
    dg_gain, dg_act, _ = e93.calibrate_lamellar_dg_gain(dg0, li0.study, N_LAM)

    tag = f"e96_true_N{N}_{cond}_R{R_val}_{variant}_{arm}.json"
    path = RES / tag
    if path.is_file():
        rec = json.loads(path.read_text())
        study_gain = rec["study_gain"]
        recall_gain = rec["recall_gain"]
        print(f"E96 resuming {tag} (study_gain={study_gain}, recall_gain={recall_gain})", flush=True)
    else:
        t0 = time.time()
        st0 = build_list_true_N(cond, R_val, "background", 0, 0, N, dg_gain, s_set, pairs, dev,
                                study_gain=None, arm=arm)
        study_gain = st0["study_gain"]
        rec_mps0 = mps_accel.MPSRecurrent(st0["W"], dev=dev)
        recall_gain, fc0 = bisect_recall_gain(st0, rec_mps0, variant)
        d0 = round(e81.separation(st0["W"], st0["stored"], st0["thorny"]), 2)
        print(f"E96 calibrated TRUE N={N} {cond} {arm}: study_gain={study_gain} (stored={st0['stored'].sum(1).mean():.1f}) "
              f"recall_gain={recall_gain} (fc={fc0}) d'={d0} in {time.time()-t0:.1f}s", flush=True)
        del rec_mps0, st0
        if dev.type == "mps":
            torch.mps.empty_cache()
        rec = {
            "experiment": "e96_true_fullscale_mst",
            "protocol_commit": "e5f3cfa",
            "N": N, "zero_copying": True, "cond": cond, "R": R_val,
            "variant": variant, "arm": arm,
            "dg_gain": dg_gain, "study_gain": study_gain, "recall_gain": recall_gain,
            "d_cal": d0, "background": [], "evaluation": [],
        }
        path.write_text(json.dumps(rec, indent=1))

    for split, seeds in [("background", list(range(0, bg_seeds))),
                         ("evaluation", list(range(600, 600 + ev_seeds)))]:
        done = {(x["seed"], x["list"]) for x in rec[split]}
        for seed in seeds:
            for i in range(lists_per_seed):
                if (seed, i) in done:
                    continue
                t0 = time.time()
                st = build_list_true_N(cond, R_val, split, seed, i, N, dg_gain, s_set, pairs, dev,
                                       study_gain=study_gain, arm=arm)
                k_N = st["target_k"]
                # Feedforward assemblies A for support
                A_in = (modules.kwta(st["mossy_raw_t"], k_N) > 0).float()
                A_dict = {"intact": A_in}
                for arm_name, n_les in LESION_ARMS_E96:
                    if n_les == 0:
                        continue
                    if n_les == N_LAM:
                        A_dict[arm_name] = (modules.kwta(st["pp_t"].float(), k_N) > 0).float()
                    else:
                        cut = (N_LAM - n_les) * (N // N_LAM)
                        k_les = int(round(k_N * n_les / N_LAM))
                        A_p = torch.zeros_like(A_in)
                        A_p[:, :cut] = A_in[:, :cut]
                        if k_les > 0:
                            A_p[:, cut:] = (modules.kwta(st["pp_t"][:, cut:].float(), k_les) > 0).float()
                        A_dict[arm_name] = A_p
                sups = e94.support_mps(st["P"], st["C"], A_dict, dev)
                del st["P"], st["C"], A_dict, A_in

                rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
                del st["W"]
                stored = st["stored"]
                S_sum = stored.sum(1)[None, :].clamp_min(1.0)
                ath_mask = (~st["thorny"])[None, :].float()

                li = st["li"]
                row = {
                    "seed": seed, "list": i,
                    "types": li.lst["types"].tolist(),
                    "bins": li.bins, "T": li.Ts,
                }
                for arm_name, n_les in LESION_ARMS_E96:
                    J = run_recall_mps(st, rec_mps, recall_gain, variant, n_les)
                    B = ((J @ stored.T) / S_sum).max(1).values.tolist()
                    fc = J.sum(1).int().tolist()
                    ath = ((J * ath_mask).sum() / J.sum().clamp_min(1.0)).item()
                    row[arm_name] = {
                        "support": sups[arm_name], "best_overlap": B,
                        "final_cells": fc, "athorny_share": round(ath, 4),
                    }
                row["seconds"] = round(time.time() - t0, 1)
                del rec_mps, st
                if dev.type == "mps":
                    torch.mps.empty_cache()

                rec[split].append(row)
                tmp = path.with_suffix(".tmp")
                tmp.write_text(json.dumps(rec))
                tmp.replace(path)
                ib = row["intact"]["best_overlap"]
                ty = row["types"]
                br = sum(b for b, t in zip(ib, ty) if t == 0) / 64.0
                bl = sum(b for b, t in zip(ib, ty) if t == 1) / 64.0
                bf = sum(b for b, t in zip(ib, ty) if t == 2) / 64.0
                print(f"E96 TRUE N={N} {cond} {arm} {split} s{seed} l{i} ({row['seconds']}s) "
                      f"B=[r:{br:.3f} l:{bl:.3f} f:{bf:.3f}] fc={sum(row['intact']['final_cells'])/192:.0f} "
                      f"ath={row['intact']['athorny_share']}", flush=True)

    summary = score_lists_honest(rec["background"], rec["evaluation"])
    rec["summary"] = summary
    path.write_text(json.dumps(rec, indent=1))
    print(f"\n=== E96 TRUE N={N} SUMMARY: {cond} {variant}_{arm} ===")
    print(json.dumps(summary, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["partA", "mst"])
    ap.add_argument("--N", type=int, default=21500)
    ap.add_argument("--cond", default="u0.07_T0.68")
    ap.add_argument("--arm", default="control", choices=["control", "0.74"])
    ap.add_argument("--variant", default="burst_win150", choices=["burst_only", "burst_win150"])
    ap.add_argument("--r", type=float, default=0.80)
    ap.add_argument("--threads", type=int, default=6)
    a = ap.parse_args()

    dev = mps_accel.get_device()
    print(f"E96 starting ({a.cmd}) on device={dev}", flush=True)
    if a.cmd == "partA":
        run_part_a(dev, threads=a.threads)
    else:
        run_part_b_mst(a.N, a.cond, a.arm, a.variant, a.r, threads=a.threads, dev=dev)


if __name__ == "__main__":
    main()
