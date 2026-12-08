"""E99 (docs/e99_protocol.md, pre-registered commit 3553a0a):
Watson-segregated PV_T / PV_A (1-pole Bazelot 2ms / 6.9ms, w_AT=0.183, w_TA=0.105)
+ Cui 0.56x athorny dendritic PP scaling + slow OLM + recurrent STD on 100%
zero-copying N=21,500 CA3 cells.

    python -I scripts/e99_watson_segregated.py all --threads 6
"""
import argparse
import json
import math
import statistics
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e96_true_fullscale as e96  # noqa: E402

torch, fd, inp, rc = e96.torch, e96.fd, e96.inp, e96.rc
mps_accel = e96.mps_accel
e94, e93, e92, e81 = e96.e94, e96.e93, e96.e92, e96.e81
RES = e96.RES

N_FULL = 21500
N_LAM = 10
W_AT_WATSON = 0.62 / 3.38   # 0.1834: Watson 2025 Fig 5B across / sup-sup coincident sIPSCs
W_TA_WATSON = 0.62 / 5.92   # 0.1047: Watson 2025 Fig 5B across / deep-deep coincident sIPSCs
PP_ATH_CUI = 0.56           # Cui 2026 Fig 2M mouse St18+ / thorny dendritic length ratio
TAU_OLM_MS = 20.0
TAU_IPSC_OLM_MS = 18.0
TAU_FAC_OLM_MS = 150.0
U0_OLM = 0.15
U_INC_OLM = 0.08
U0_REC_STD = 0.25
TAU_REC_STD_MS = 600.0
TGT_TOTAL = round(0.02 * N_FULL)    # 430
TGT_ATH = round(0.154 * TGT_TOTAL)  # 66 (Hunt 2018 in vivo share)
TGT_TH = TGT_TOTAL - TGT_ATH        # 364


@torch.no_grad()
def step_dynamics_e99_mps(
    ext, rec_mps, cells, g_pv_t, g_pv_a, n_steps,
    w_olm_rel=0.0, std_rec=False,
    mossy=None, facilitation=None, ffi=None, ffi_from=1, mossy_single=None,
    count_from=0, ablate_athorny=False,
):
    """1-pole Bazelot (2ms step / 6.9ms IPSC) Watson-segregated PV_T / PV_A + slow OLM on MPS fp32."""
    dev = rec_mps.dev
    c = cells
    B, N = ext.shape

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
    u_olm = torch.full((B, 1), U0_OLM, device=dev, dtype=torch.float32)
    x_rec = torch.ones((B, N), device=dev, dtype=torch.float32) if std_rec else None

    ext_d = ext.to(dev, dtype=torch.float32)
    mossy_d = mossy.to(dev, dtype=torch.float32) if mossy is not None else None
    mossy_s_d = mossy_single.to(dev, dtype=torch.float32) if mossy_single is not None else None
    ffi_d = ffi.to(dev, dtype=torch.float32) if ffi is not None else None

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
    keep_olm = math.exp(-dt / TAU_OLM_MS)
    keep_ipsc_olm = math.exp(-dt / TAU_IPSC_OLM_MS)
    keep_fac_olm = math.exp(-dt / TAU_FAC_OLM_MS)
    keep_rec_std = math.exp(-dt / TAU_REC_STD_MS)
    out_tol = float(fd.OUT_TOL)

    g_t = float(g_pv_t)
    g_a = float(g_pv_a)
    g_olm = float(w_olm_rel * g_t)
    pop_norm = 0.02 * N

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
    spikes = torch.zeros((B, N), device=dev, dtype=torch.float32)
    window = None

    for k in range(n_steps):
        E = R + ext_d
        if mossy_d is not None:
            if facilitation is not None:
                fk = int((k * dt) // fd.GRANULE_BURST_ISI_MS)
                E = E + mossy_d * facilitation[min(fk, len(facilitation) - 1)]
            else:
                E = E + mossy_d
        if mossy_s_d is not None:
            E = E + mossy_s_d
        if ffi_d is not None and ffi_from <= k:
            E = E - ffi_d

        syn = keep_e * syn + (1.0 - keep_e) * E

        out_T = (out * t_mask).sum(dim=1, keepdim=True)
        out_A = (out * a_mask).sum(dim=1, keepdim=True)
        inh_pv_t = keep_ipsc * inh_pv_t + (1.0 - keep_ipsc) * g_t * (out_T + W_AT_WATSON * out_A)
        inh_pv_a = keep_ipsc * inh_pv_a + (1.0 - keep_ipsc) * g_a * (out_A + W_TA_WATSON * out_T)
        if g_olm > 0.0:
            inh_olm = keep_ipsc_olm * inh_olm + (1.0 - keep_ipsc_olm) * g_olm * V_olm
            out_tot = out_T + out_A
            V_olm = keep_olm * V_olm + (1.0 - keep_olm) * (u_olm * out_tot)
            a_pop = out_tot / pop_norm
            u_olm = (U0_OLM + (u_olm - U0_OLM) * keep_fac_olm
                     + U_INC_OLM * (1.0 - u_olm) * a_pop * (dt / 10.0)).clamp(U0_OLM, 1.0)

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
            x_rec = (1.0 - (1.0 - x_rec) * keep_rec_std - U0_REC_STD * rate_now * per_step * x_rec).clamp(0.0, 1.0)
        else:
            eff_out = out

        diff = eff_out - used
        move = (diff.abs() > out_tol) | ((eff_out > 0) != (used > 0))
        if move.any():
            change = torch.where(move, diff, torch.zeros_like(diff))
            R = R + rec_mps.delta(change)
            used = used + change
        if k >= count_from:
            spikes = spikes + rate_now * per_step
        r = new

    return (spikes >= fd.SPIKES_TO_JOIN).cpu()


def bisect_1d(fn, target, init_lo, init_hi, steps=11, tol=5.0):
    lo, hi = float(init_lo), float(init_hi)
    while fn(lo) < target and lo > 1e-5:
        hi = lo
        lo *= 0.4
    while fn(hi) > target and hi < 200.0:
        lo = hi
        hi *= 2.0
    mid = 0.5 * (lo + hi)
    for _ in range(steps):
        mid = 0.5 * (lo + hi)
        val = fn(mid)
        if abs(val - target) <= tol:
            break
        if val > target:
            lo = mid
        else:
            hi = mid
    return round(mid, 6)


def calibrate_single_g(run_fn, r_inh, target_tot=TGT_TOTAL, init_lo=0.25, init_hi=2.5):
    g_t = bisect_1d(lambda g: run_fn(g, g * r_inh).sum(1).mean().item(),
                    target_tot, init_lo, init_hi, steps=14, tol=6.0)
    return g_t, round(g_t * r_inh, 6)


def calibrate_two_pool_alternating(run_fn, thorny, tgt_t=TGT_TH, tgt_a=TGT_ATH,
                                   g_t0=0.60, g_a0=0.52):
    """Exact alternating 1D bisection with high-resolution bracket & best-active tracking."""
    t_f = thorny.float()[None, :]
    a_f = (~thorny).float()[None, :]
    g_t, g_a = float(g_t0), float(g_a0)
    best = (1e9, g_t, g_a)
    for rnd in range(6):
        span = 1.6 if rnd == 0 else 1.25
        g_t = bisect_1d(
            lambda gt: (run_fn(gt, g_a) * t_f).sum(1).mean().item(),
            tgt_t, g_t / span, g_t * span, steps=12 if rnd < 2 else 10, tol=3.0,
        )
        g_a = bisect_1d(
            lambda ga: (run_fn(g_t, ga) * a_f).sum(1).mean().item(),
            tgt_a, g_a / span, g_a * span, steps=12 if rnd < 2 else 10, tol=1.5,
        )
        J = run_fn(g_t, g_a)
        nt = (J * t_f).sum(1).mean().item()
        na = (J * a_f).sum(1).mean().item()
        if nt >= 100 and na >= 10:
            err = abs(nt - tgt_t) / tgt_t + abs(na - tgt_a) / tgt_a
            if err < best[0]:
                best = (err, g_t, g_a)
        if abs(nt - tgt_t) <= 8.0 and abs(na - tgt_a) <= 4.0:
            break
    _, gt_b, ga_b = best if best[0] < 1e8 else (0.0, g_t, g_a)
    return round(gt_b, 6), round(ga_b, 6)


def subtype_recall_metrics(li, J, stored, thorny, cond):
    m = e96.phys_metrics(li, J, stored, thorny, cond)
    ty = li.lst["types"]
    src = li.lst["paired"]
    rep = (ty == 0) & (src >= 0)
    t_f = thorny.float()[None, :]
    a_f = (~thorny).float()[None, :]
    st_r = stored[src[rep]]
    j_r = J[rep]
    st_t_cnt = (st_r * t_f).sum(1)
    st_a_cnt = (st_r * a_f).sum(1)
    ov_t = ((j_r * st_r * t_f).sum(1) / st_t_cnt.clamp_min(1)).mean().item() if (st_t_cnt > 0).any() else float("nan")
    ov_a = ((j_r * st_r * a_f).sum(1) / st_a_cnt.clamp_min(1)).mean().item() if (st_a_cnt > 0).any() else float("nan")
    m["exact_overlap_T"] = round(ov_t, 3) if not math.isnan(ov_t) else None
    m["exact_overlap_A"] = round(ov_a, 3) if not math.isnan(ov_a) else None
    m["joined_T"] = round((J * t_f).sum(1).mean().item(), 1)
    m["joined_A"] = round((J * a_f).sum(1).mean().item(), 1)
    m["stored_T"] = round((stored * t_f).sum(1).mean().item(), 1)
    m["stored_A"] = round((stored * a_f).sum(1).mean().item(), 1)
    return m


def build_network_e99(
    cond, R_val, rates_name, w_olm_rel, arm, mode, r_inh,
    s_set, pairs, dev, study_gains=None,
):
    e92.N_COLS_EC = 2048
    e92.ColumnarInputs.R_VALUE = R_val
    li = e92.ColumnarInputs(cond, "background", 0, 0, pairs)
    net_seed = 0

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

    rates_tup = fd.WATSON_RATES if rates_name == "watson" else fd.SAMMONS_RATES
    exc_s, single_s, ffi_s, thorny, theta = fd.study_parts(s_set, N_FULL, mossy, dg_s, net_seed, bursts_s)
    S = fd.recurrent_scale(N_FULL, thorny, rates_tup, net_seed).float()
    W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)

    pp_scale_vec = torch.where(thorny, torch.tensor(1.0), torch.tensor(PP_ATH_CUI))[None, :]
    act_s = (li.study > 0)
    act_t = (li.test > 0)
    f_st = fd.ach_at(s_set, "study")
    pp_s = e96.compute_perforant_drive(act_s, pp_idx, pp_pot=None, dev=dev) * f_st["pp"] * pp_scale_vec

    cells_st = fd.make_cells(s_set, theta, thorny, phase="study")
    n_study_steps = fd.steps_of(fd.STUDY_WINDOW_MS)
    rec_st = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)

    def run_study(g_t, g_a):
        return step_dynamics_e99_mps(
            pp_s, rec_st, cells_st, g_t, g_a, n_study_steps,
            w_olm_rel=0.0, std_rec=False,
            mossy=exc_s, facilitation=fd.FACILITATION,
            ffi=ffi_s, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=single_s,
        ).float()

    if study_gains is None:
        if mode == "single_g":
            g_st_t, g_st_a = calibrate_single_g(run_study, r_inh, TGT_TOTAL, 0.35, 1.5)
        else:
            g_st_t, g_st_a = calibrate_two_pool_alternating(run_study, thorny, TGT_TH, TGT_ATH, 0.62, 0.54)
    else:
        g_st_t, g_st_a = study_gains

    stored = run_study(g_st_t, g_st_a)
    ath_st = round(((stored * (~thorny)[None, :].float()).sum() / stored.sum().clamp_min(1)).item(), 4)
    del rec_st, pp_s, exc_s, single_s, ffi_s
    if dev.type == "mps":
        torch.mps.empty_cache()

    gen_w = torch.Generator().manual_seed(rc.derive("e99 W", net_seed, rates_name, arm))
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
        "cells_rec": cells_rec,
    }


def calibrate_and_run_recall_e99(st, rec_mps, mode, r_inh, w_olm_rel, variant="burst_win150"):
    n_steps = fd.steps_of(150.0) if variant == "burst_win150" else fd.steps_of(fd.RECALL_WINDOW_MS)
    cf = fd.steps_of(94.0) if variant == "burst_win150" else 0
    tgt_tot = st["stored"].sum(1).mean().item()

    def run_rec(g_t, g_a):
        return step_dynamics_e99_mps(
            st["pp_t"], rec_mps, st["cells_rec"], g_t, g_a, n_steps,
            w_olm_rel=w_olm_rel, std_rec=False,
            mossy=st["exc_t"], facilitation=fd.FACILITATION,
            ffi=st["ffi_t"], ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=st["single_t"], count_from=cf,
        ).float()

    if mode == "single_g":
        g_t, g_a = calibrate_single_g(run_rec, r_inh, tgt_tot, 0.5, 4.0)
    else:
        g_t, g_a = calibrate_two_pool_alternating(run_rec, st["thorny"], TGT_TH, TGT_ATH, 1.5, 1.2)
    J = run_rec(g_t, g_a)
    return (g_t, g_a), J


@torch.no_grad()
def run_offline_swr_bouts_e99(
    st, rec_mps, g_pv_t, g_pv_a, w_olm_rel, std_rec, ablate_athorny,
    sigma_n, n_bouts=8, dur_ms=6000.0, burn_ms=200.0, seed=99,
):
    """Run n_bouts parallel 6-second offline NREM bouts under strictly zero-mean OU noise."""
    dev = rec_mps.dev
    c = st["cells_rec"]
    N = st["N"]
    B = n_bouts
    n_steps = int(round(dur_ms / fd.DT_MS))
    burn_steps = int(round(burn_ms / fd.DT_MS))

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
    u_olm = torch.full((B, 1), U0_OLM, device=dev, dtype=torch.float32)
    x_rec = torch.ones((B, N), device=dev, dtype=torch.float32) if std_rec else None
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
    keep_olm = math.exp(-dt / TAU_OLM_MS)
    keep_ipsc_olm = math.exp(-dt / TAU_IPSC_OLM_MS)
    keep_fac_olm = math.exp(-dt / TAU_FAC_OLM_MS)
    keep_rec_std = math.exp(-dt / TAU_REC_STD_MS)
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
        inh_pv_t = keep_ipsc * inh_pv_t + (1.0 - keep_ipsc) * g_t * (out_T + W_AT_WATSON * out_A)
        inh_pv_a = keep_ipsc * inh_pv_a + (1.0 - keep_ipsc) * g_a * (out_A + W_TA_WATSON * out_T)
        if g_olm > 0.0:
            inh_olm = keep_ipsc_olm * inh_olm + (1.0 - keep_ipsc_olm) * g_olm * V_olm
            out_tot = out_T + out_A
            V_olm = keep_olm * V_olm + (1.0 - keep_olm) * (u_olm * out_tot)
            a_pop = out_tot / pop_norm
            u_olm = (U0_OLM + (u_olm - U0_OLM) * keep_fac_olm
                     + U_INC_OLM * (1.0 - u_olm) * a_pop * (dt / 10.0)).clamp(U0_OLM, 1.0)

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
            x_rec = (1.0 - (1.0 - x_rec) * keep_rec_std - U0_REC_STD * rate_now * per_step * x_rec).clamp(0.0, 1.0)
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

    hi_thr = round(0.005 * N)  # 108
    lo_thr = round(0.002 * N)  # 43

    all_durs, all_peaks_tot, all_peaks_T, all_peaks_A, all_o1, all_iris = [], [], [], [], [], []
    bout_events, bout_distinct_mems, bout_transitions = [], [], []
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
        ev_count = 0

        for t_i, val in enumerate(tot):
            if not in_ev and val >= hi_thr:
                in_ev = True
                ev_start = t_i
                if last_end is not None:
                    all_iris.append((ev_start - last_end) * dt)
            elif in_ev and val < lo_thr:
                in_ev = False
                ev_end = t_i
                all_durs.append((ev_end - ev_start) * dt)
                all_peaks_tot.append(max(tot[ev_start:ev_end]))
                all_peaks_T.append(max(t_arr[ev_start:ev_end]))
                all_peaks_A.append(max(a_arr[ev_start:ev_end]))
                oi0 = ev_start // 5
                oi1 = max(oi0 + 1, (ev_end + 4) // 5)
                sub_o1 = o1_tr[b, oi0:oi1]
                sub_id = id1_tr[b, oi0:oi1]
                pk_idx = int(sub_o1.argmax().item())
                pk_o1 = float(sub_o1[pk_idx].item())
                pk_id = int(sub_id[pk_idx].item())
                all_o1.append(pk_o1)
                if pk_o1 >= 0.35:
                    mems_this_bout.append(pk_id)
                ev_count += 1
                last_end = ev_end

        if in_ev:
            n_locked_end += 1
            all_durs.append((len(tot) - ev_start) * dt)
            all_peaks_tot.append(max(tot[ev_start:]))
            all_peaks_T.append(max(t_arr[ev_start:]))
            all_peaks_A.append(max(a_arr[ev_start:]))
            oi0 = ev_start // 5
            sub_o1 = o1_tr[b, oi0:]
            sub_id = id1_tr[b, oi0:]
            pk_idx = int(sub_o1.argmax().item())
            pk_o1 = float(sub_o1[pk_idx].item())
            pk_id = int(sub_id[pk_idx].item())
            all_o1.append(pk_o1)
            if pk_o1 >= 0.35:
                mems_this_bout.append(pk_id)
            ev_count += 1

        bout_events.append(ev_count)
        bout_distinct_mems.append(len(set(mems_this_bout)))
        bout_transitions.append(sum(1 for j in range(1, len(mems_this_bout)) if mems_this_bout[j] != mems_this_bout[j - 1]))

    def pct(vals, q):
        if not vals:
            return None
        sv = sorted(vals)
        return round(sv[max(0, min(len(sv) - 1, int(round(q * (len(sv) - 1)))))], 1)

    return {
        "n_bouts": B, "sigma_n": sigma_n, "g_pv_t": round(g_t, 5), "g_pv_a": round(g_a, 5),
        "w_olm_rel": w_olm_rel, "std_rec": std_rec, "ablate_athorny": ablate_athorny,
        "total_events": sum(bout_events), "events_per_bout": round(sum(bout_events) / B, 2),
        "events_per_sec": round(sum(bout_events) / (B * (dur_ms - burn_ms) / 1000.0), 3),
        "locked_at_end_bouts": n_locked_end,
        "dur_med_ms": pct(all_durs, 0.5), "dur_iqr_ms": [pct(all_durs, 0.25), pct(all_durs, 0.75)],
        "iri_med_ms": pct(all_iris, 0.5),
        "peak_tot_med": pct(all_peaks_tot, 0.5), "peak_T_med": pct(all_peaks_T, 0.5), "peak_A_med": pct(all_peaks_A, 0.5),
        "peak_o1_med": round(statistics.median(all_o1), 3) if all_o1 else None,
        "distinct_mems_per_bout": round(sum(bout_distinct_mems) / B, 2),
        "transitions_per_bout": round(sum(bout_transitions) / B, 2),
        "max_tot_cells": max_tot_all, "max_T_cells": max_T_all, "max_A_cells": max_A_all,
        "max_tot_frac": round(max_tot_all / N, 4),
        "mean_T_cells": round(act_T_tr.float().mean().item(), 1),
        "mean_A_cells": round(act_A_tr.float().mean().item(), 1),
    }


def run_partA1(dev, res, out_path, s_set, pairs):
    sw = res.setdefault("partA1_single_g", {})
    for rates_name in ["watson", "sammons"]:
        for r_inh in [0.82, 0.86, 0.91, 1.00]:
            key = f"{rates_name}_r{r_inh:.2f}_0.74"
            if key in sw:
                print("A1 skip:", key, flush=True)
                continue
            t0 = time.time()
            st = build_network_e99("u0.07_T0.68", 0.8, rates_name, 0.0, "0.74",
                                   "single_g", r_inh, s_set, pairs, dev)
            d_val = e81.separation(st["W"], st["stored"], st["thorny"])
            d_val = None if math.isnan(d_val) else round(d_val, 2)
            rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
            g_rec, J = calibrate_and_run_recall_e99(st, rec_mps, "single_g", r_inh, 0.0, "burst_win150")
            m = subtype_recall_metrics(st["li"], J, st["stored"], st["thorny"], "u0.07_T0.68")
            m.update({
                "mode": "single_g", "rates": rates_name, "r_inh": r_inh,
                "d_measured": d_val, "study_gains": st["study_gains"], "recall_gains": g_rec,
                "athorny_share_study": st["athorny_share_study"], "seconds": round(time.time() - t0, 1),
            })
            sw[key] = m
            print(f"E99A1 {key}: ath_st={m['athorny_share_study']:.3f}(T:{m['stored_T']},A:{m['stored_A']}) ath_rec={m['athorny_share']:.3f}(T:{m['joined_T']},A:{m['joined_A']}) rep={m['exact_copy_overlap']:.3f}(T:{m['exact_overlap_T']},A:{m['exact_overlap_A']}) keepA={m['keep_ratio_act']:.3f} foil={m['foil_best_overlap']:.3f} d'={d_val} ({m['seconds']}s)", flush=True)
            del rec_mps, st
            if dev.type == "mps":
                torch.mps.empty_cache()
            out_path.write_text(json.dumps(res, indent=1))


def run_partA2(dev, res, out_path, s_set, pairs):
    co = res.setdefault("partA2_two_pool_homeo", {})
    # Clear any un-converged entries where stored_T is outside [340, 390] or stored_A outside [50, 82]
    for k in list(co.keys()):
        st_t = co[k].get("stored_T", 0)
        st_a = co[k].get("stored_A", 0)
        if not (340 <= st_t <= 390 and 50 <= st_a <= 82) or "olm0.35" in k:
            del co[k]
    study_cache = {}
    for cond in ["u0.07_T0.68", "u0.19_T0.68"]:
        u_tag = cond.split("_")[0]
        for R_val in [0.8, 0.67]:
            for arm in ["control", "0.74"]:
                key = f"{u_tag}_R{R_val}_olm0.00_{arm}"
                if key in co:
                    print("A2 skip:", key, flush=True)
                    continue
                t0 = time.time()
                st = build_network_e99(cond, R_val, "watson", 0.0, arm,
                                       "two_pool_homeo", 1.0, s_set, pairs, dev,
                                       study_gains=study_cache.get(cond))
                study_cache[cond] = st["study_gains"]
                d_val = e81.separation(st["W"], st["stored"], st["thorny"])
                d_val = None if math.isnan(d_val) else round(d_val, 2)
                rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
                g_rec, J = calibrate_and_run_recall_e99(st, rec_mps, "two_pool_homeo", 1.0, 0.0, "burst_win150")
                m = subtype_recall_metrics(st["li"], J, st["stored"], st["thorny"], cond)
                m.update({
                    "mode": "two_pool_homeo", "cond": cond, "R": R_val, "rates": "watson",
                    "w_olm_rel": 0.0, "arm": arm, "d_measured": d_val,
                    "study_gains": st["study_gains"], "recall_gains": g_rec,
                    "athorny_share_study": st["athorny_share_study"], "seconds": round(time.time() - t0, 1),
                })
                co[key] = m
                print(f"E99A2 {key}: ath_st={m['athorny_share_study']:.3f}(T:{m['stored_T']},A:{m['stored_A']}) ath_rec={m['athorny_share']:.3f}(T:{m['joined_T']},A:{m['joined_A']}) rep={m['exact_copy_overlap']:.3f}(T:{m['exact_overlap_T']},A:{m['exact_overlap_A']}) keepN={m['keep_ratio_nom']:.3f} keepA={m['keep_ratio_act']:.3f} foil={m['foil_best_overlap']:.3f} d'={d_val} g_rec={g_rec} ({m['seconds']}s)", flush=True)
                out_path.write_text(json.dumps(res, indent=1))
                del rec_mps, st
                if dev.type == "mps":
                    torch.mps.empty_cache()


def run_partB(dev, s_set, pairs):
    pa = json.loads((RES / "e99_partA_watson_seg_N21500.json").read_text())["partA2_two_pool_homeo"]
    out_path = RES / "e99_partB_swr_N21500.json"
    res = json.loads(out_path.read_text()) if out_path.is_file() else {
        "experiment": "e99_partB", "N": N_FULL, "zero_copying": True, "runs": {}
    }
    runs = res["runs"]

    for arm in ["0.74", "control"]:
        pa_key = f"u0.07_R0.8_olm0.00_{arm}"
        g_st = tuple(pa[pa_key]["study_gains"])
        g_rec_t, g_rec_a = pa[pa_key]["recall_gains"]
        need_any = any(
            f"{arm}_olm{w_olm:.2f}_gs{gs:.2f}_std{int(std)}_ath{int(not abl)}_sig{sig:.2f}" not in runs
            for w_olm in [0.0, 0.35]
            for gs in [1.00, 0.85]
            for std in [False, True]
            for abl in [False, True]
            for sig in [0.55, 0.85, 1.20]
        )
        if not need_any:
            continue
        st = build_network_e99("u0.07_T0.68", 0.8, "watson", 0.0, arm,
                               "two_pool_homeo", 1.0, s_set, pairs, dev, study_gains=g_st)
        rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
        for w_olm in [0.0, 0.35]:
            for gs in [1.00, 0.85]:
                for std_rec in [False, True]:
                    for abl in [False, True]:
                        for sig in [0.55, 0.85, 1.20]:
                            rkey = f"{arm}_olm{w_olm:.2f}_gs{gs:.2f}_std{int(std_rec)}_ath{int(not abl)}_sig{sig:.2f}"
                            if rkey in runs:
                                continue
                            t0 = time.time()
                            m = run_offline_swr_bouts_e99(
                                st, rec_mps, g_rec_t * gs, g_rec_a * gs, w_olm, std_rec, abl,
                                sigma_n=sig, n_bouts=8, dur_ms=6000.0, burn_ms=200.0, seed=99,
                            )
                            m["arm"] = arm
                            m["g_scale"] = gs
                            m["seconds"] = round(time.time() - t0, 1)
                            runs[rkey] = m
                            print(f"E99B {rkey}: ev/b={m['events_per_bout']} dur={m['dur_med_ms']}ms iqr={m['dur_iqr_ms']} pk={m['peak_tot_med']}(T:{m['peak_T_med']},A:{m['peak_A_med']}) o1={m['peak_o1_med']} mems={m['distinct_mems_per_bout']} maxF={m['max_tot_frac']} lock={m['locked_at_end_bouts']} ({m['seconds']}s)", flush=True)
                            out_path.write_text(json.dumps(res, indent=1))
        del rec_mps, st
        if dev.type == "mps":
            torch.mps.empty_cache()
    print("E99 Part B COMPLETE ->", out_path, flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["partA1", "partA2", "partB", "all"])
    ap.add_argument("--threads", type=int, default=6)
    a = ap.parse_args()
    torch.set_num_threads(a.threads)
    dev = mps_accel.get_device()
    print(f"E99 starting ({a.mode}, TRUE zero-copying N={N_FULL}) on device={dev}", flush=True)
    s_set = e96.get_base_setting()
    pairs = inp.mst_pairs()
    out_a = RES / "e99_partA_watson_seg_N21500.json"
    res_a = json.loads(out_a.read_text()) if out_a.is_file() else {
        "experiment": "e99_partA", "N": N_FULL, "zero_copying": True,
    }
    if a.mode in ("partA1", "all"):
        run_partA1(dev, res_a, out_a, s_set, pairs)
    if a.mode in ("partA2", "all"):
        run_partA2(dev, res_a, out_a, s_set, pairs)
    if a.mode in ("partB", "all"):
        run_partB(dev, s_set, pairs)
    print("E99 ALL DONE!", flush=True)


if __name__ == "__main__":
    main()
