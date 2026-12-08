"""E101 (docs/e101_protocol.md, pre-registered commit 8cd770e):
Part A: Four-corner waking recall under exact offline settings (w_olm=0.35, STD_mod=on)
        on zero-copying N=21,500 Watson-segregated CA3 (A1 zero-refit + A2 unified calibration).
Part B: 5-seed x 3-g_scale (0.55, 0.60, 0.65) offline spontaneous replay robustness
        (B1 E100 baseline waking gains + B2 unified waking gains if A2 passes),
        saving full per-bout and per-seed distributions.

    python -I scripts/e101_unified_and_robustness.py --threads 6
"""
import argparse
import collections
import json
import math
import statistics
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e99_watson_segregated as e99  # noqa: E402
import e100_nrem_swr as e100         # noqa: E402

torch, fd, inp, rc = e99.torch, e99.fd, e99.inp, e99.rc
mps_accel = e99.mps_accel
e96, e94, e93, e92, e81 = e99.e96, e99.e94, e99.e93, e99.e92, e99.e81
RES = e99.RES
N_FULL = e99.N_FULL
N_LAM = e99.N_LAM

OUT_PATH = RES / "e101_unified_robustness_N21500.json"


def _med(xs):
    return round(statistics.median(xs), 3) if xs else None


def _iqr(xs):
    if len(xs) < 2:
        v = round(xs[0], 3) if xs else None
        return [v, v]
    s = sorted(xs)
    q1 = s[len(s) // 4]
    q3 = s[(3 * len(s)) // 4]
    return [round(q1, 3), round(q3, 3)]


def calibrate_two_pool_safe(run_fn, thorny, tgt_t=e99.TGT_TH, tgt_a=e99.TGT_ATH,
                            grid_gt=(0.30, 0.45, 0.60, 0.80, 1.05, 1.35, 1.75, 2.25, 3.00),
                            ga_ratio=0.85):
    """Monotone-safe grid-initialized alternating 1D bisection.
    Avoids low-g_t saturation cliffs if nt(g_t) is non-monotonic under OLM+STD."""
    t_f = thorny.float()[None, :]
    a_f = (~thorny).float()[None, :]

    scan = []
    for gt in grid_gt:
        ga = round(gt * ga_ratio, 6)
        J = run_fn(gt, ga)
        nt = (J * t_f).sum(1).mean().item()
        na = (J * a_f).sum(1).mean().item()
        scan.append((gt, ga, nt, na))

    # Pick highest-g_t crossing where nt drops across tgt_t (safe high-inhibition branch)
    gt_lo, gt_hi = grid_gt[0], grid_gt[-1]
    ga_init = round(0.5 * (gt_lo + gt_hi) * ga_ratio, 6)
    crossed = False
    for i in range(len(scan) - 1, 0, -1):
        g0, _, nt0, _ = scan[i - 1]
        g1, _, nt1, _ = scan[i]
        if nt0 >= tgt_t >= nt1 and nt0 < 4000.0:
            gt_lo, gt_hi = g0, g1
            ga_init = round(0.5 * (g0 + g1) * ga_ratio, 6)
            crossed = True
            break
    if not crossed:
        # Fallback: pick point closest to tgt_t with nt < 4000
        valid = [s for s in scan if s[2] < 4000.0]
        pick = min(valid, key=lambda s: abs(s[2] - tgt_t)) if valid else scan[-1]
        gt_lo = max(0.15, pick[0] * 0.70)
        gt_hi = pick[0] * 1.45
        ga_init = pick[1]

    g_t = 0.5 * (gt_lo + gt_hi)
    g_a = ga_init
    best = (1e9, g_t, g_a, -1.0, -1.0)

    for rnd in range(6):
        lo_t = gt_lo if rnd == 0 else max(0.15, g_t / 1.25)
        hi_t = gt_hi if rnd == 0 else min(10.0, g_t * 1.25)
        # Safe bounded 1D bisection for g_t
        for _ in range(11 if rnd < 2 else 9):
            mid = 0.5 * (lo_t + hi_t)
            nt = (run_fn(mid, g_a) * t_f).sum(1).mean().item()
            if abs(nt - tgt_t) <= 3.0:
                lo_t = hi_t = mid
                break
            if nt > tgt_t:
                lo_t = mid
            else:
                hi_t = mid
        g_t = 0.5 * (lo_t + hi_t)

        # Safe bounded 1D bisection for g_a
        lo_a = max(0.10, g_a / (1.8 if rnd == 0 else 1.3))
        hi_a = min(10.0, g_a * (1.8 if rnd == 0 else 1.3))
        # Expand bracket gently if needed
        for _ in range(3):
            if (run_fn(g_t, lo_a) * a_f).sum(1).mean().item() < tgt_a and lo_a > 0.05:
                lo_a *= 0.6
            else:
                break
        for _ in range(3):
            if (run_fn(g_t, hi_a) * a_f).sum(1).mean().item() > tgt_a and hi_a < 15.0:
                hi_a *= 1.6
            else:
                break
        for _ in range(11 if rnd < 2 else 9):
            mid = 0.5 * (lo_a + hi_a)
            na = (run_fn(g_t, mid) * a_f).sum(1).mean().item()
            if abs(na - tgt_a) <= 1.5:
                lo_a = hi_a = mid
                break
            if na > tgt_a:
                lo_a = mid
            else:
                hi_a = mid
        g_a = 0.5 * (lo_a + hi_a)

        J = run_fn(g_t, g_a)
        nt = (J * t_f).sum(1).mean().item()
        na = (J * a_f).sum(1).mean().item()
        if 80.0 <= nt <= 2000.0 and 5.0 <= na <= 1000.0:
            err = abs(nt - tgt_t) / tgt_t + abs(na - tgt_a) / tgt_a
            if err < best[0]:
                best = (err, g_t, g_a, nt, na)
        if abs(nt - tgt_t) <= 8.0 and abs(na - tgt_a) <= 4.0:
            break

    if best[0] < 1e8:
        return round(best[1], 6), round(best[2], 6), scan
    return round(g_t, 6), round(g_a, 6), scan


def build_network_e101(
    cond, R_val, arm, net_seed, w_olm_study, std_study,
    s_set, pairs, dev, study_gains=None,
):
    """Build a 100% zero-copying N=21,500 Watson-segregated CA3 network for net_seed."""
    e92.N_COLS_EC = 2048
    e92.ColumnarInputs.R_VALUE = R_val
    li = e92.ColumnarInputs(cond, "background", net_seed, 0, pairs)

    dg = e92.DaleConvergentDG(inp.N_UNITS, 30000, 600, seed=net_seed,
                              d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)
    dg_gain, _, _ = e93.calibrate_lamellar_dg_gain(dg, li.study, N_LAM)
    dr_s = dg.drive(li.study)
    dr_t = dg.drive(li.test)
    dg_s = e93.lamellar_dg_inhibition(dr_s, dg_gain, N_LAM, 0)
    dg_t = e93.lamellar_dg_inhibition(dr_t, dg_gain, N_LAM, 0)
    bursts_s = e96.drive_burst_mask(dr_s, dg_s)
    bursts_t = e96.drive_burst_mask(dr_t, dg_t)

    mossy = e93.LamellarMossyFibres(30000, N_FULL, in_degree=280, seed=net_seed, n_lam=N_LAM)
    pp_idx = e96.wire_perforant_idx(N_FULL, inp.N_UNITS, net_seed, in_degree=e96.PP_DEGREE)

    exc_s, single_s, ffi_s, thorny, theta = fd.study_parts(s_set, N_FULL, mossy, dg_s, net_seed, bursts_s)
    S = fd.recurrent_scale(N_FULL, thorny, fd.WATSON_RATES, net_seed).float()
    W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)

    pp_scale_vec = torch.where(thorny, torch.tensor(1.0), torch.tensor(e99.PP_ATH_CUI))[None, :]
    act_s = (li.study > 0)
    act_t = (li.test > 0)
    f_st = fd.ach_at(s_set, "study")
    pp_s = e96.compute_perforant_drive(act_s, pp_idx, pp_pot=None, dev=dev) * f_st["pp"] * pp_scale_vec

    cells_st = fd.make_cells(s_set, theta, thorny, phase="study")
    n_study_steps = fd.steps_of(fd.STUDY_WINDOW_MS)
    rec_st = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)

    def run_study(g_t, g_a):
        return e99.step_dynamics_e99_mps(
            pp_s, rec_st, cells_st, g_t, g_a, n_study_steps,
            w_olm_rel=w_olm_study, std_rec=std_study,
            mossy=exc_s, facilitation=fd.FACILITATION,
            ffi=ffi_s, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=single_s,
        ).float()

    study_scan = None
    if study_gains is None:
        if w_olm_study > 0.0 or std_study:
            g_st_t, g_st_a, study_scan = calibrate_two_pool_safe(
                run_study, thorny, e99.TGT_TH, e99.TGT_ATH,
                grid_gt=(0.30, 0.45, 0.60, 0.75, 0.95, 1.20, 1.50), ga_ratio=0.87,
            )
        else:
            g_st_t, g_st_a = e99.calibrate_two_pool_alternating(
                run_study, thorny, e99.TGT_TH, e99.TGT_ATH, 0.62, 0.54
            )
    else:
        g_st_t, g_st_a = study_gains

    stored = run_study(g_st_t, g_st_a)
    ath_st = round(((stored * (~thorny)[None, :].float()).sum() / stored.sum().clamp_min(1)).item(), 4)
    del rec_st, pp_s, exc_s, single_s, ffi_s
    if dev.type == "mps":
        torch.mps.empty_cache()

    gen_w = torch.Generator().manual_seed(rc.derive("e99 W", net_seed, "watson", arm))
    W, P, C = e94.build_weights_and_P(arm, S, stored, gen_w, e96.REC_LTP)
    del S, W0
    pp_pot = e96.potentiate_perforant_plateau(stored, act_s, pp_idx, net_seed, p=e96.PLATEAU_P, f=e96.EVENT_F)
    pp_t = e96.compute_perforant_drive(act_t, pp_idx, pp_pot=pp_pot, pp_ltp=e96.PP_LTP, dev=dev) * pp_scale_vec
    del pp_idx, pp_pot

    mask = thorny.float()[None, :]
    exc_t, single_t = fd.mossy_excitation(mossy, dg_t, bursts_t, s_set["mossy"] * 1.0, mask)
    ffi_t = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t) * mask, s_set["ffi"] * 1.0,
                                      s_set["spread"], thorny)
    cells_rec = fd.make_cells(s_set, theta, thorny, phase="recall")

    return {
        "li": li, "N": N_FULL, "study_gains": (g_st_t, g_st_a),
        "athorny_share_study": ath_st, "stored": stored, "thorny": thorny,
        "W": W, "pp_t": pp_t, "exc_t": exc_t, "single_t": single_t, "ffi_t": ffi_t,
        "cells_rec": cells_rec, "study_scan": study_scan,
    }


def eval_waking_recall(st, rec_mps, g_rec_t, g_rec_a, w_olm_rec, std_rec, cond):
    n_steps = fd.steps_of(150.0)
    cf = fd.steps_of(94.0)
    J = e99.step_dynamics_e99_mps(
        st["pp_t"], rec_mps, st["cells_rec"], g_rec_t, g_rec_a, n_steps,
        w_olm_rel=w_olm_rec, std_rec=std_rec,
        mossy=st["exc_t"], facilitation=fd.FACILITATION,
        ffi=st["ffi_t"], ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
        mossy_single=st["single_t"], count_from=cf,
    ).float()
    m = e99.subtype_recall_metrics(st["li"], J, st["stored"], st["thorny"], cond)
    m["study_gains"] = list(st["study_gains"])
    m["recall_gains"] = [round(g_rec_t, 6), round(g_rec_a, 6)]
    m["athorny_share_study"] = st["athorny_share_study"]
    d_val = e81.separation(st["W"], st["stored"], st["thorny"])
    m["d_measured"] = None if math.isnan(d_val) else round(d_val, 2)
    return m


def calibrate_waking_recall_e101(st, rec_mps, w_olm_rec, std_rec):
    n_steps = fd.steps_of(150.0)
    cf = fd.steps_of(94.0)

    def run_rec(g_t, g_a):
        return e99.step_dynamics_e99_mps(
            st["pp_t"], rec_mps, st["cells_rec"], g_t, g_a, n_steps,
            w_olm_rel=w_olm_rec, std_rec=std_rec,
            mossy=st["exc_t"], facilitation=fd.FACILITATION,
            ffi=st["ffi_t"], ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=st["single_t"], count_from=cf,
        ).float()

    if w_olm_rec > 0.0 or std_rec:
        g_t, g_a, scan = calibrate_two_pool_safe(
            run_rec, st["thorny"], e99.TGT_TH, e99.TGT_ATH,
            grid_gt=(0.30, 0.50, 0.70, 0.90, 1.15, 1.45, 1.80, 2.25, 2.80), ga_ratio=0.82,
        )
        return (g_t, g_a), scan
    g_t, g_a = e99.calibrate_two_pool_alternating(run_rec, st["thorny"], e99.TGT_TH, e99.TGT_ATH, 1.5, 1.2)
    return (g_t, g_a), None


@torch.no_grad()
def run_replay_bouts_e101(
    st, rec_mps, g_pv_t, g_pv_a, w_olm_rel, u0_std, tau_std_ms, ablate_athorny,
    sigma_n=0.85, n_bouts=8, dur_ms=6000.0, burn_ms=200.0, seed=1000,
):
    """Run n_bouts parallel 6-second offline bouts, returning both aggregate and full per-bout distributions."""
    dev = rec_mps.dev
    c = st["cells_rec"]
    N = st["N"]
    B = n_bouts
    n_steps = int(round(dur_ms / fd.DT_MS))
    burn_steps = int(round(burn_ms / fd.DT_MS))
    std_on = (u0_std > 0.0)

    V = torch.zeros((B, N), device=dev, dtype=torch.float32)
    age = torch.zeros((B, N), device=dev, dtype=torch.long)
    syn = torch.zeros((B, N), device=dev, dtype=torch.float32)
    w = torch.zeros((B, N), device=dev, dtype=torch.float32)
    ruled = c.has_rule_d
    since = torch.full((B, N), int(c.rearm_steps), device=dev, dtype=torch.long)
    left = torch.zeros((B, N), device=dev, dtype=torch.long)
    acc = torch.zeros((B, N), device=dev, dtype=torch.float32)

    inh_pv_t = torch.zeros((B, 1), device=dev, dtype=torch.float32)
    inh_pv_a = torch.zeros((B, 1), device=dev, dtype=torch.float32)
    V_olm = torch.zeros((B, 1), device=dev, dtype=torch.float32)
    inh_olm = torch.zeros((B, 1), device=dev, dtype=torch.float32)
    u_olm = torch.full((B, 1), e99.U0_OLM, device=dev, dtype=torch.float32)
    x_rec = torch.ones((B, N), device=dev, dtype=torch.float32) if std_on else None
    noise = torch.zeros((B, N), device=dev, dtype=torch.float32)

    thorny_d = c.thorny.to(dev, dtype=torch.bool)
    t_mask = thorny_d.float()[None, :]
    a_mask = (~thorny_d).float()[None, :]

    theta = mps_accel._to(c.theta.float(), dev)
    decay = mps_accel._to(c.decay, dev)
    rmax = mps_accel._to(c.rmax, dev)
    burst_hz = mps_accel._to(c.burst_hz, dev)
    fi_gain = mps_accel._to(c.fi_gain, dev)
    fi_c = mps_accel._to(c.fi_c, dev)
    beta = mps_accel._to(c.beta, dev) if c.beta is not None else None
    rule_d = mps_accel._to(c.rule_d, dev)
    out_win = float(c.out)
    burst_steps = int(c.burst_steps)
    rearm_steps = int(c.rearm_steps)
    adapt_keep = float(c.adapt_keep)

    dt = float(fd.DT_MS)
    per_step = dt / 1000.0
    keep_e = math.exp(-dt / fd.EPSC_DECAY_MS)
    keep_ipsc = math.exp(-dt / fd.IPSC_DECAY_MS)
    keep_olm = math.exp(-dt / e99.TAU_OLM_MS)
    keep_ipsc_olm = math.exp(-dt / e99.TAU_IPSC_OLM_MS)
    keep_fac_olm = math.exp(-dt / e99.TAU_FAC_OLM_MS)
    keep_rec_std = math.exp(-dt / tau_std_ms) if std_on else 1.0
    keep_n = math.exp(-dt / 10.0)
    noise_step_sd = float(sigma_n) * float(fd.THETA_IN_VIVO) * math.sqrt(1.0 - keep_n * keep_n)
    out_tol = float(fd.OUT_TOL)

    g_t = float(g_pv_t)
    g_a = float(g_pv_a)
    g_olm = float(w_olm_rel * g_t)
    pop_norm = 0.02 * N

    stored_d = st["stored"].to(dev, dtype=torch.float32)
    stored_norm = stored_d.sum(dim=1).clamp_min(1.0)[None, :]
    stored_T = stored_d.T.contiguous()

    gen = torch.Generator(device=dev)
    gen.manual_seed(seed)

    def calc_rate(net, w_cur):
        ratio = net / theta
        if w_cur is not None:
            ratio = ratio - w_cur
        ratio = (ratio / fi_c).clamp(min=1.0)
        return (fi_gain * torch.log(ratio)).clamp(max=rmax)

    def calc_firing(rates, age_cur, win_cur):
        bursting = (rates > 0) & (age_cur < burst_steps)
        if win_cur is not None:
            bursting = torch.where(rule_d, win_cur, bursting)
        return torch.where(bursting, torch.maximum(rates, burst_hz), rates)

    r = torch.zeros((B, N), device=dev, dtype=torch.float32)
    out = torch.zeros((B, N), device=dev, dtype=torch.float32)
    used = torch.zeros((B, N), device=dev, dtype=torch.float32)
    R = torch.zeros((B, N), device=dev, dtype=torch.float32)
    window = None

    T_trace = n_steps - burn_steps
    act_T_tr = torch.zeros((B, T_trace), dtype=torch.int32)
    act_A_tr = torch.zeros((B, T_trace), dtype=torch.int32)
    n_ov = (T_trace + 4) // 5
    o1_tr = torch.zeros((B, n_ov), dtype=torch.float32)
    o2_tr = torch.zeros((B, n_ov), dtype=torch.float32)
    id1_tr = torch.zeros((B, n_ov), dtype=torch.int32)

    for k in range(n_steps):
        z = torch.randn((B, N), device=dev, dtype=torch.float32, generator=gen)
        noise = keep_n * noise + noise_step_sd * z
        E = R + noise
        syn = keep_e * syn + (1.0 - keep_e) * E

        out_T = (out * t_mask).sum(dim=1, keepdim=True)
        out_A = (out * a_mask).sum(dim=1, keepdim=True)
        inh_pv_t = keep_ipsc * inh_pv_t + (1.0 - keep_ipsc) * g_t * (out_T + e99.W_AT_WATSON * out_A)
        inh_pv_a = keep_ipsc * inh_pv_a + (1.0 - keep_ipsc) * g_a * (out_A + e99.W_TA_WATSON * out_T)
        if g_olm > 0.0:
            inh_olm = keep_ipsc_olm * inh_olm + (1.0 - keep_ipsc_olm) * g_olm * V_olm
            out_tot = out_T + out_A
            V_olm = keep_olm * V_olm + (1.0 - keep_olm) * (u_olm * out_tot)
            a_pop = out_tot / pop_norm
            u_olm = (e99.U0_OLM + (u_olm - e99.U0_OLM) * keep_fac_olm
                     + e99.U_INC_OLM * (1.0 - u_olm) * a_pop * (dt / 10.0)).clamp(e99.U0_OLM, 1.0)

        inh_cell = torch.where(thorny_d[None, :], inh_pv_t, inh_pv_a)
        if g_olm > 0.0:
            inh_cell = inh_cell + inh_olm
        V = decay * V + (1.0 - decay) * (syn - inh_cell)

        new = calc_rate(V, w)
        if ablate_athorny:
            new = new * t_mask
        age = torch.where(new > 0, torch.where(r > 0, age + 1, torch.zeros_like(age)),
                          torch.zeros_like(age))
        if ruled:
            since = since + 1
            start = rule_d & (new > 0) & ~(r > 0) & (left == 0) & (since >= rearm_steps)
            left = torch.where(start, torch.full_like(left, burst_steps), left)
            window = rule_d & (left > 0) & (V > theta)
        rate_now = calc_firing(new, age, window)
        if ablate_athorny:
            rate_now = rate_now * t_mask
        if ruled:
            acc = acc + rate_now * per_step
            whole = torch.floor(acc + 1e-6)
            acc = acc - whole
            since = torch.where(whole >= 1, torch.zeros_like(since), since)
            left = (left - 1).clamp_min(0)
        out = rate_now * out_win
        if beta is not None:
            w = w * adapt_keep + beta * rate_now * per_step

        if x_rec is not None:
            eff_out = out * x_rec
            x_rec = (1.0 - (1.0 - x_rec) * keep_rec_std - u0_std * rate_now * per_step * x_rec).clamp(0.0, 1.0)
        else:
            eff_out = out

        diff = eff_out - used
        move = (diff.abs() > out_tol) | ((eff_out > 0) != (used > 0))
        if move.any():
            change = torch.where(move, diff, torch.zeros_like(diff))
            R = R + rec_mps.delta(change)
            used = used + change
        r = new

        if k >= burn_steps:
            idx = k - burn_steps
            act_bin = (rate_now > 0).float()
            act_T_tr[:, idx] = (act_bin * t_mask).sum(dim=1).to("cpu", dtype=torch.int32)
            act_A_tr[:, idx] = (act_bin * a_mask).sum(dim=1).to("cpu", dtype=torch.int32)
            if idx % 5 == 0:
                oi = idx // 5
                ov = (act_bin @ stored_T) / stored_norm
                top2 = ov.topk(2, dim=1)
                o1_tr[:, oi] = top2.values[:, 0].cpu()
                o2_tr[:, oi] = top2.values[:, 1].cpu()
                id1_tr[:, oi] = top2.indices[:, 0].to("cpu", dtype=torch.int32)

    del stored_d, stored_T
    if dev.type == "mps":
        torch.mps.empty_cache()

    hi_thr = round(0.005 * N)
    lo_thr = round(0.002 * N)

    all_durs, all_peaks_tot, all_peaks_T, all_peaks_A, all_o1, all_o2, all_iris = [], [], [], [], [], [], []
    all_clean_mems = []
    bout_details = []
    n_locked_end = 0
    max_T_all = int(act_T_tr.max().item())
    max_A_all = int(act_A_tr.max().item())
    max_tot_all = int((act_T_tr + act_A_tr).max().item())

    for b in range(B):
        tot = (act_T_tr[b] + act_A_tr[b]).tolist()
        t_arr = act_T_tr[b].tolist()
        a_arr = act_A_tr[b].tolist()
        in_ev = False
        ev_start = 0
        last_end = None
        mems_this_bout = []
        b_durs, b_iris, b_pks, b_o1, b_o2 = [], [], [], [], []
        ev_count = 0
        locked_b = False

        for t_i, val in enumerate(tot):
            if not in_ev and val >= hi_thr:
                in_ev = True
                ev_start = t_i
                if last_end is not None:
                    iri = (ev_start - last_end) * dt
                    all_iris.append(iri)
                    b_iris.append(iri)
            elif in_ev and val < lo_thr:
                in_ev = False
                ev_end = t_i
                dur = (ev_end - ev_start) * dt
                pk_tot = max(tot[ev_start:ev_end])
                pk_T = max(t_arr[ev_start:ev_end])
                pk_A = max(a_arr[ev_start:ev_end])
                all_durs.append(dur)
                all_peaks_tot.append(pk_tot)
                all_peaks_T.append(pk_T)
                all_peaks_A.append(pk_A)
                b_durs.append(dur)
                b_pks.append(pk_tot)
                oi0 = ev_start // 5
                oi1 = max(oi0 + 1, (ev_end + 4) // 5)
                sub_o1 = o1_tr[b, oi0:oi1]
                sub_o2 = o2_tr[b, oi0:oi1]
                sub_id = id1_tr[b, oi0:oi1]
                pk_idx = int(sub_o1.argmax().item())
                pk_o1 = round(float(sub_o1[pk_idx].item()), 3)
                pk_o2 = round(float(sub_o2[pk_idx].item()), 3)
                pk_id = int(sub_id[pk_idx].item())
                all_o1.append(pk_o1)
                all_o2.append(pk_o2)
                b_o1.append(pk_o1)
                b_o2.append(pk_o2)
                if pk_o1 >= 0.35:
                    mems_this_bout.append(pk_id)
                    all_clean_mems.append(pk_id)
                ev_count += 1
                last_end = ev_end

        if in_ev:
            locked_b = True
            n_locked_end += 1
            ev_end = len(tot)
            dur = (ev_end - ev_start) * dt
            pk_tot = max(tot[ev_start:ev_end])
            pk_T = max(t_arr[ev_start:ev_end])
            pk_A = max(a_arr[ev_start:ev_end])
            all_durs.append(dur)
            all_peaks_tot.append(pk_tot)
            all_peaks_T.append(pk_T)
            all_peaks_A.append(pk_A)
            b_durs.append(dur)
            b_pks.append(pk_tot)
            oi0 = ev_start // 5
            oi1 = max(oi0 + 1, (ev_end + 4) // 5)
            sub_o1 = o1_tr[b, oi0:oi1]
            sub_o2 = o2_tr[b, oi0:oi1]
            sub_id = id1_tr[b, oi0:oi1]
            pk_idx = int(sub_o1.argmax().item())
            pk_o1 = round(float(sub_o1[pk_idx].item()), 3)
            pk_o2 = round(float(sub_o2[pk_idx].item()), 3)
            pk_id = int(sub_id[pk_idx].item())
            all_o1.append(pk_o1)
            all_o2.append(pk_o2)
            b_o1.append(pk_o1)
            b_o2.append(pk_o2)
            if pk_o1 >= 0.35:
                mems_this_bout.append(pk_id)
                all_clean_mems.append(pk_id)
            ev_count += 1

        trans = sum(1 for i in range(1, len(mems_this_bout)) if mems_this_bout[i] != mems_this_bout[i - 1])
        bout_details.append({
            "bout": b,
            "events": ev_count,
            "dur_med_ms": _med(b_durs),
            "iri_med_ms": _med(b_iris),
            "peak_tot_med": _med(b_pks),
            "peak_o1_med": _med(b_o1),
            "peak_o2_med": _med(b_o2),
            "distinct_mems": len(set(mems_this_bout)),
            "transitions": trans,
            "max_tot_frac": round(max(tot) / N, 4),
            "locked": locked_b,
        })

    post_sec = (dur_ms - burn_ms) / 1000.0
    mems_per_bout = [bd["distinct_mems"] for bd in bout_details]
    tr_per_bout = [bd["transitions"] for bd in bout_details]
    ev_per_bout = [bd["events"] for bd in bout_details]

    top_mem_id, top_mem_cnt = (None, 0)
    if all_clean_mems:
        top_mem_id, top_mem_cnt = collections.Counter(all_clean_mems).most_common(1)[0]
    top_mem_share = round(top_mem_cnt / len(all_clean_mems), 3) if all_clean_mems else 0.0

    dur_med = _med(all_durs)
    iri_med = _med(all_iris)
    pk_med = _med(all_peaks_tot)
    o1_med = _med(all_o1)
    mems_mean = round(sum(mems_per_bout) / B, 3)
    tr_mean = round(sum(tr_per_bout) / B, 3)
    max_f = round(max_tot_all / N, 4)

    p1_pass = bool(
        len(all_durs) > 0
        and dur_med is not None and 25.0 <= dur_med <= 150.0
        and pk_med is not None and 108 <= pk_med <= 1075
        and max_f < 0.15
        and iri_med is not None and iri_med >= 100.0
        and mems_mean >= 3.0
        and o1_med is not None and o1_med >= 0.35
        and tr_mean >= 2.0
    )

    return {
        "n_bouts": B, "noise_seed": seed, "sigma_n": sigma_n,
        "g_pv_t": round(g_t, 5), "g_pv_a": round(g_a, 5),
        "w_olm_rel": w_olm_rel, "u0_std": u0_std, "tau_std_ms": tau_std_ms,
        "ablate_athorny": ablate_athorny,
        "total_events": len(all_durs),
        "events_per_bout": round(sum(ev_per_bout) / B, 2),
        "events_per_sec": round(sum(ev_per_bout) / (B * post_sec), 3),
        "locked_at_end_bouts": n_locked_end,
        "dur_med_ms": dur_med, "dur_iqr_ms": _iqr(all_durs),
        "iri_med_ms": iri_med,
        "peak_tot_med": pk_med,
        "peak_T_med": _med(all_peaks_T), "peak_A_med": _med(all_peaks_A),
        "peak_o1_med": o1_med, "peak_o2_med": _med(all_o2),
        "distinct_mems_per_bout": mems_mean,
        "distinct_mems_sd": round(statistics.stdev(mems_per_bout), 3) if B > 1 else 0.0,
        "transitions_per_bout": tr_mean,
        "distinct_mems_total_seed": len(set(all_clean_mems)),
        "top_mem_id": top_mem_id, "top_mem_share": top_mem_share,
        "max_tot_cells": max_tot_all, "max_T_cells": max_T_all, "max_A_cells": max_A_all,
        "max_tot_frac": max_f,
        "p1_pass": p1_pass,
        "bout_details": bout_details,
    }


def save_out(out):
    OUT_PATH.write_text(json.dumps(out, indent=2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--threads", type=int, default=6)
    ap.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    args = ap.parse_args()

    torch.set_num_threads(args.threads)
    dev = mps_accel.get_device()
    print(f"=== E101: Unified Awake+Asleep & 5-Seed Robustness (N={N_FULL}, dev={dev}) ===", flush=True)

    s_set = e96.get_base_setting()
    pairs = inp.mst_pairs()
    e99_data = json.loads((RES / "e99_partA_watson_seg_N21500.json").read_text())

    if OUT_PATH.is_file():
        out = json.loads(OUT_PATH.read_text())
        print(f"Resuming from existing {OUT_PATH}", flush=True)
    else:
        out = {
            "experiment": "e101_unified_and_robustness",
            "protocol_commit": "8cd770e",
            "N": N_FULL,
            "zero_copying": True,
            "part_A1_zero_refit": {},
            "part_A2_unified_cal": {},
            "part_A2_passed": False,
            "part_B1_baseline_5seed": {},
            "part_B2_unified_5seed": {},
        }

    corners = [
        ("u0.07_T0.68", 0.80, "u0.07_R0.8"),
        ("u0.07_T0.68", 0.67, "u0.07_R0.67"),
        ("u0.19_T0.68", 0.80, "u0.19_R0.8"),
        ("u0.19_T0.68", 0.67, "u0.19_R0.67"),
    ]

    # ------------------------------------------------------------------
    # PART A: Four-corner unified waking test (seed=0)
    # ------------------------------------------------------------------
    print("\n--- PART A1: Zero-refit transfer (E99 w_olm=0 gains + w_olm=0.35 & STD_mod=on) ---", flush=True)
    for cond, R_val, clabel in corners:
        for arm in ("0.74", "control"):
            key = f"{clabel}_{arm}"
            if key in out["part_A1_zero_refit"]:
                print(f"  A1 {key:18s} | skip (cached)", flush=True)
                continue
            t0 = time.time()
            e99_key = f"{clabel}_olm0.00_{arm}"
            e99_row = e99_data["partA2_two_pool_homeo"][e99_key]
            st_gains = tuple(e99_row["study_gains"])
            rec_gains = tuple(e99_row["recall_gains"])

            st = build_network_e101(cond, R_val, arm, 0, w_olm_study=0.0, std_study=False,
                                    s_set=s_set, pairs=pairs, dev=dev, study_gains=st_gains)
            rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
            m = eval_waking_recall(st, rec_mps, rec_gains[0], rec_gains[1],
                                   w_olm_rec=0.35, std_rec=True, cond=cond)
            m["e99_ref_exact_overlap"] = e99_row["exact_copy_overlap"]
            m["e99_ref_keep_ratio_act"] = e99_row["keep_ratio_act"]
            m["seconds"] = round(time.time() - t0, 1)
            key = f"{clabel}_{arm}"
            out["part_A1_zero_refit"][key] = m
            save_out(out)
            print(f"  A1 {key:18s} | T={m['joined_T']:6.1f} A={m['joined_A']:5.1f} ath={m['athorny_share']:.3f} "
                  f"rep={m['exact_copy_overlap']:.3f} (T:{m['exact_overlap_T']} A:{m['exact_overlap_A']}) "
                  f"keepA={m['keep_ratio_act']} foil={m['foil_best_overlap']:.3f} [{m['seconds']}s]", flush=True)
            del rec_mps, st
            if dev.type == "mps":
                torch.mps.empty_cache()

    print("\n--- PART A2: Unified calibration (w_olm=0.35 & STD_mod=on at BOTH study and recall) ---", flush=True)
    a2_074_pass_corners = 0
    a2_074_keep_ge72 = 0
    a2_074_u07_R08_ok = False
    for cond, R_val, clabel in corners:
        for arm in ("0.74", "control"):
            key = f"{clabel}_{arm}"
            if key in out["part_A2_unified_cal"]:
                m = out["part_A2_unified_cal"][key]
                print(f"  A2 {key:18s} | skip (cached rep={m['exact_copy_overlap']:.3f})", flush=True)
                if arm == "0.74":
                    c_ok = (
                        250.0 <= m["joined_T"] <= 500.0
                        and 0.10 <= m["athorny_share"] <= 0.22
                        and m["exact_copy_overlap"] >= 0.81
                        and m["foil_best_overlap"] <= 0.22
                    )
                    if c_ok:
                        a2_074_pass_corners += 1
                    if m["keep_ratio_act"] is not None and m["keep_ratio_act"] >= 0.72:
                        a2_074_keep_ge72 += 1
                    if clabel == "u0.07_R0.8" and c_ok:
                        a2_074_u07_R08_ok = True
                continue
            t0 = time.time()
            st = build_network_e101(cond, R_val, arm, 0, w_olm_study=0.35, std_study=True,
                                    s_set=s_set, pairs=pairs, dev=dev, study_gains=None)
            rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
            (gt, ga), rec_scan = calibrate_waking_recall_e101(st, rec_mps, w_olm_rec=0.35, std_rec=True)
            m = eval_waking_recall(st, rec_mps, gt, ga, w_olm_rec=0.35, std_rec=True, cond=cond)
            m["study_scan"] = [[round(x, 3) for x in row] for row in (st["study_scan"] or [])]
            m["recall_scan"] = [[round(x, 3) for x in row] for row in (rec_scan or [])]
            m["seconds"] = round(time.time() - t0, 1)
            key = f"{clabel}_{arm}"
            out["part_A2_unified_cal"][key] = m
            save_out(out)
            print(f"  A2 {key:18s} | st_g={m['study_gains']} rec_g={m['recall_gains']} "
                  f"T={m['joined_T']:6.1f} A={m['joined_A']:5.1f} ath={m['athorny_share']:.3f} "
                  f"rep={m['exact_copy_overlap']:.3f} (T:{m['exact_overlap_T']} A:{m['exact_overlap_A']}) "
                  f"keepA={m['keep_ratio_act']} foil={m['foil_best_overlap']:.3f} d'={m['d_measured']} [{m['seconds']}s]", flush=True)

            if arm == "0.74":
                c_ok = (
                    250.0 <= m["joined_T"] <= 500.0
                    and 0.10 <= m["athorny_share"] <= 0.22
                    and m["exact_copy_overlap"] >= 0.81
                    and m["foil_best_overlap"] <= 0.22
                )
                if c_ok:
                    a2_074_pass_corners += 1
                if m["keep_ratio_act"] is not None and m["keep_ratio_act"] >= 0.72:
                    a2_074_keep_ge72 += 1
                if clabel == "u0.07_R0.8" and c_ok:
                    a2_074_u07_R08_ok = True

            del rec_mps, st
            if dev.type == "mps":
                torch.mps.empty_cache()

    out["part_A2_passed"] = bool(a2_074_pass_corners == 4 and a2_074_keep_ge72 >= 3)
    print(f"==> Part A2 verdict: pass_corners={a2_074_pass_corners}/4, keep>=0.72={a2_074_keep_ge72}/4, "
          f"A2_PASSED={out['part_A2_passed']}", flush=True)
    save_out(out)

    # ------------------------------------------------------------------
    # PART B1: 5-seed x 3-g_scale robustness on E100 baseline waking gains
    # ------------------------------------------------------------------
    print("\n--- PART B1: 5-seed x 3-g_scale offline replay (E100 baseline waking gains, u0.07_R0.8_0.74) ---", flush=True)
    b1_specs = [
        ("gs0.55_std_mod_ath1", 0.55, 0.25, 600.0, False),
        ("gs0.60_std_mod_ath1", 0.60, 0.25, 600.0, False),
        ("gs0.65_std_mod_ath1", 0.65, 0.25, 600.0, False),
        ("gs0.60_std_off_ath1", 0.60, 0.00, 600.0, False),
        ("gs0.60_std_mod_ath0", 0.60, 0.25, 600.0, True),
    ]

    for net_seed in args.seeds:
        seed_key = f"seed_{net_seed}"
        existing_runs = out["part_B1_baseline_5seed"].get(seed_key, {}).get("runs", {})
        if all(cname in existing_runs for cname, _, _, _, _ in b1_specs):
            print(f"\n[B1 {seed_key}] skip (all {len(b1_specs)} runs cached)", flush=True)
            continue
        t_seed = time.time()
        st = build_network_e101("u0.07_T0.68", 0.80, "0.74", net_seed,
                                w_olm_study=0.0, std_study=False,
                                s_set=s_set, pairs=pairs, dev=dev, study_gains=None)
        rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
        (g_rec_t, g_rec_a), _ = calibrate_waking_recall_e101(st, rec_mps, w_olm_rec=0.0, std_rec=False)
        wake_m = eval_waking_recall(st, rec_mps, g_rec_t, g_rec_a, w_olm_rec=0.0, std_rec=False, cond="u0.07_T0.68")

        out["part_B1_baseline_5seed"][seed_key] = {
            "net_seed": net_seed,
            "waking_metrics": wake_m,
            "runs": dict(existing_runs),
        }
        print(f"\n[B1 {seed_key}] wake: T={wake_m['joined_T']} A={wake_m['joined_A']} "
              f"rep={wake_m['exact_copy_overlap']:.3f} keepA={wake_m['keep_ratio_act']} "
              f"d'={wake_m['d_measured']} rec_g={wake_m['recall_gains']} (build {time.time()-t_seed:.1f}s)", flush=True)

        for ci, (cname, gs, u0, tau, abl) in enumerate(b1_specs):
            if cname in out["part_B1_baseline_5seed"][seed_key]["runs"]:
                print(f"  B1 {seed_key} {cname:20s} | skip (cached)", flush=True)
                continue
            t0 = time.time()
            nseed = 1000 + 100 * net_seed + ci
            res = run_replay_bouts_e101(
                st, rec_mps, g_rec_t * gs, g_rec_a * gs,
                w_olm_rel=0.35, u0_std=u0, tau_std_ms=tau, ablate_athorny=abl,
                sigma_n=0.85, n_bouts=8, dur_ms=6000.0, burn_ms=200.0, seed=nseed,
            )
            res["g_scale"] = gs
            res["seconds"] = round(time.time() - t0, 1)
            out["part_B1_baseline_5seed"][seed_key]["runs"][cname] = res
            save_out(out)
            print(f"  B1 {seed_key} {cname:20s} | ev/b={res['events_per_bout']:5.2f} "
                  f"dur={str(res['dur_med_ms']):>6s} iri={str(res['iri_med_ms']):>6s} "
                  f"pk={str(res['peak_tot_med']):>5s} o1={str(res['peak_o1_med']):>5s} "
                  f"mems={res['distinct_mems_per_bout']:4.2f} (sd={res['distinct_mems_sd']:.2f}, tot={res['distinct_mems_total_seed']}, top={res['top_mem_share']:.2f}) "
                  f"tr={res['transitions_per_bout']:4.2f} maxF={res['max_tot_frac']:.4f} lock={res['locked_at_end_bouts']}/8 "
                  f"PASS={res['p1_pass']} [{res['seconds']}s]", flush=True)

        del rec_mps, st
        if dev.type == "mps":
            torch.mps.empty_cache()

    # ------------------------------------------------------------------
    # PART B2: 5-seed x 3-g_scale robustness on UNIFIED (w_olm=0.35, STD=on) gains
    # ------------------------------------------------------------------
    if a2_074_u07_R08_ok:
        print("\n--- PART B2: 5-seed x 3-g_scale offline replay on UNIFIED (w_olm=0.35, STD_mod=on) waking gains ---", flush=True)
        b2_specs = [
            ("gs0.55_std_mod_ath1", 0.55, 0.25, 600.0, False),
            ("gs0.60_std_mod_ath1", 0.60, 0.25, 600.0, False),
            ("gs0.65_std_mod_ath1", 0.65, 0.25, 600.0, False),
            ("gs0.60_std_off_ath1", 0.60, 0.00, 600.0, False),
        ]
        for net_seed in args.seeds:
            t_seed = time.time()
            st = build_network_e101("u0.07_T0.68", 0.80, "0.74", net_seed,
                                    w_olm_study=0.35, std_study=True,
                                    s_set=s_set, pairs=pairs, dev=dev, study_gains=None)
            rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
            (g_rec_t, g_rec_a), _ = calibrate_waking_recall_e101(st, rec_mps, w_olm_rec=0.35, std_rec=True)
            wake_m = eval_waking_recall(st, rec_mps, g_rec_t, g_rec_a, w_olm_rec=0.35, std_rec=True, cond="u0.07_T0.68")

            seed_key = f"seed_{net_seed}"
            out["part_B2_unified_5seed"][seed_key] = {
                "net_seed": net_seed,
                "waking_metrics": wake_m,
                "runs": {},
            }
            print(f"\n[B2 {seed_key}] unified wake: T={wake_m['joined_T']} A={wake_m['joined_A']} "
                  f"rep={wake_m['exact_copy_overlap']:.3f} keepA={wake_m['keep_ratio_act']} "
                  f"d'={wake_m['d_measured']} rec_g={wake_m['recall_gains']} (build {time.time()-t_seed:.1f}s)", flush=True)

            for ci, (cname, gs, u0, tau, abl) in enumerate(b2_specs):
                t0 = time.time()
                nseed = 2000 + 100 * net_seed + ci
                res = run_replay_bouts_e101(
                    st, rec_mps, g_rec_t * gs, g_rec_a * gs,
                    w_olm_rel=0.35, u0_std=u0, tau_std_ms=tau, ablate_athorny=abl,
                    sigma_n=0.85, n_bouts=8, dur_ms=6000.0, burn_ms=200.0, seed=nseed,
                )
                res["g_scale"] = gs
                res["seconds"] = round(time.time() - t0, 1)
                out["part_B2_unified_5seed"][seed_key]["runs"][cname] = res
                save_out(out)
                print(f"  B2 {seed_key} {cname:20s} | ev/b={res['events_per_bout']:5.2f} "
                      f"dur={str(res['dur_med_ms']):>6s} iri={str(res['iri_med_ms']):>6s} "
                      f"pk={str(res['peak_tot_med']):>5s} o1={str(res['peak_o1_med']):>5s} "
                      f"mems={res['distinct_mems_per_bout']:4.2f} (sd={res['distinct_mems_sd']:.2f}, tot={res['distinct_mems_total_seed']}, top={res['top_mem_share']:.2f}) "
                      f"tr={res['transitions_per_bout']:4.2f} maxF={res['max_tot_frac']:.4f} lock={res['locked_at_end_bouts']}/8 "
                      f"PASS={res['p1_pass']} [{res['seconds']}s]", flush=True)

            del rec_mps, st
            if dev.type == "mps":
                torch.mps.empty_cache()
    else:
        print("\n--- PART B2 SKIPPED: Part A2 did not converge cleanly on u0.07_R0.8_0.74 ---", flush=True)

    print(f"\nSaved E101 results -> {OUT_PATH}", flush=True)


if __name__ == "__main__":
    main()
