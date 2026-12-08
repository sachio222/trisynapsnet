"""E98 (docs/e98_protocol.md, pre-registered commit a26a259):
Biophysical two-layer CA3 (PV_T, PV_A, OLM, recorded 0.56x athorny dendritic
perforant scaling, no 1/0.24 amplification) on 100% zero-copying N=21,500 cells.

    python -I scripts/e98_two_layer_ca3.py partA1
    python -I scripts/e98_two_layer_ca3.py partA2
    python -I scripts/e98_two_layer_ca3.py partB
    python -I scripts/e98_two_layer_ca3.py all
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
TAU_PV_MS = 9.0          # Miles 1990 (9 +- 3 ms)
TAU_IPSC_PV_MS = fd.IPSC_DECAY_MS  # 6.9 ms (Bazelot 2010)
TAU_OLM_MS = 20.0        # Slow dendritic O-LM (Hajos 2013)
TAU_IPSC_OLM_MS = 18.0
TAU_FAC_OLM_MS = 150.0   # Pouille & Scanziani 2004
U0_OLM = 0.15
U_INC_OLM = 0.08
W_TA_CROSS = 0.105       # Watson 2025: 0.62% / 5.92%
MORSE_MORA_RATIO = 1.92  # Morse-Mora 2026: -2.5 mV / -1.3 mV
U0_REC_STD = 0.25        # CA3-CA3 recurrent STD (Guzman 2016 / Romani & Tsodyks 2015)
TAU_REC_STD_MS = 600.0
TGT_TOTAL = round(0.02 * N_FULL)   # 430
TGT_ATH = round(0.154 * TGT_TOTAL) # 66 (Hunt et al. 2018 in vivo share)
TGT_TH = TGT_TOTAL - TGT_ATH       # 364


@torch.no_grad()
def step_dynamics_e98_mps(
    ext, rec_mps, cells, g_pv_t, g_pv_a, n_steps,
    w_olm_rel=0.0, std_rec=False,
    mossy=None, facilitation=None, ffi=None, ffi_from=1, mossy_single=None,
    count_from=0, ablate_athorny=False,
):
    """Explicit subtype-segregated PV_T, PV_A, OLM on MPS fp32 (raw out_T, out_A — no 1/f_A bug)."""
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

    V_pv_t = torch.zeros((B, 1), device=dev, dtype=torch.float32)
    V_pv_a = torch.zeros((B, 1), device=dev, dtype=torch.float32)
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
    keep_pv = math.exp(-dt / TAU_PV_MS)
    keep_ipsc_pv = math.exp(-dt / TAU_IPSC_PV_MS)
    keep_olm = math.exp(-dt / TAU_OLM_MS)
    keep_ipsc_olm = math.exp(-dt / TAU_IPSC_OLM_MS)
    keep_fac_olm = math.exp(-dt / TAU_FAC_OLM_MS)
    keep_rec_std = math.exp(-dt / TAU_REC_STD_MS)
    out_tol = float(fd.OUT_TOL)

    g_t = float(g_pv_t)
    g_a = float(g_pv_a)
    w_AT = MORSE_MORA_RATIO * (g_a / max(g_t, 1e-8))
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

        # 1-step disynaptic transmission
        inh_pv_t = keep_ipsc_pv * inh_pv_t + (1.0 - keep_ipsc_pv) * g_t * V_pv_t
        inh_pv_a = keep_ipsc_pv * inh_pv_a + (1.0 - keep_ipsc_pv) * g_a * V_pv_a
        if g_olm > 0.0:
            inh_olm = keep_ipsc_olm * inh_olm + (1.0 - keep_ipsc_olm) * g_olm * V_olm

        # Raw subtype outputs (no 1/f_A amplification)
        out_T = (out * t_mask).sum(dim=1, keepdim=True)
        out_A = (out * a_mask).sum(dim=1, keepdim=True)
        V_pv_t = keep_pv * V_pv_t + (1.0 - keep_pv) * (out_T + w_AT * out_A)
        V_pv_a = keep_pv * V_pv_a + (1.0 - keep_pv) * (out_A + W_TA_CROSS * out_T)
        if g_olm > 0.0:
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


def calibrate_single_g(run_fn, r_inh, target_tot=TGT_TOTAL):
    """Mode 1: bisect ONE scalar g_t with g_a = r_inh * g_t to hit target total active cells."""
    lo, hi = 0.05, 4.0
    while run_fn(lo, lo * r_inh).sum(1).mean().item() < target_tot and lo > 1e-5:
        lo *= 0.25
    while run_fn(hi, hi * r_inh).sum(1).mean().item() > target_tot and hi < 200.0:
        hi *= 2.0
    mid = 0.5 * (lo + hi)
    for _ in range(14):
        mid = 0.5 * (lo + hi)
        n = run_fn(mid, mid * r_inh).sum(1).mean().item()
        if abs(n - target_tot) <= max(2.0, 0.015 * target_tot):
            break
        lo, hi = (lo, mid) if n < target_tot else (mid, hi)
    return round(mid, 6), round(mid * r_inh, 6)


def calibrate_two_pool_homeo(run_fn, thorny, tgt_t=TGT_TH, tgt_a=TGT_ATH, g_t0=0.8, g_a0=1.2):
    """Mode 2 (explicitly disclosed): two segregated interneuron subnetworks (PV_T, PV_A)
    each independently balance their own pyramidal population to (tgt_t=364, tgt_a=66)."""
    t_f = thorny.float()[None, :]
    a_f = (~thorny).float()[None, :]
    g_t, g_a = float(g_t0), float(g_a0)
    best = (1e9, g_t, g_a)
    for it in range(26):
        J = run_fn(g_t, g_a)
        n_t = (J * t_f).sum(1).mean().item()
        n_a = (J * a_f).sum(1).mean().item()
        err = abs(n_t - tgt_t) / tgt_t + abs(n_a - tgt_a) / tgt_a
        if err < best[0]:
            best = (err, g_t, g_a)
        if abs(n_t - tgt_t) <= 8.0 and abs(n_a - tgt_a) <= 4.0:
            break
        # Damped multiplicative homeostatic update
        step_exp = 0.65 if it < 12 else 0.45
        if n_t < 1.0:
            g_t *= 0.45
        else:
            ratio_t = max(0.35, min(2.8, (n_t / tgt_t) ** step_exp))
            g_t *= ratio_t
        if n_a < 1.0:
            g_a *= 0.45
        else:
            ratio_a = max(0.35, min(2.8, (n_a / tgt_a) ** step_exp))
            g_a *= ratio_a
        g_t = max(1e-4, min(200.0, g_t))
        g_a = max(1e-4, min(200.0, g_a))
    _, g_t_b, g_a_b = best
    return round(g_t_b, 6), round(g_a_b, 6)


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


def build_network_e98(
    cond, R_val, rates_name, pp_ath_scale, w_olm_rel, arm, mode, r_inh,
    s_set, pairs, dev, study_gains=None,
):
    """Build 100% genuine zero-copying N=21,500 two-layer CA3."""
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

    # Recorded dendritic arbor scaling of perforant drive onto athorny cells (Cui 2026: 0.56x)
    pp_scale_vec = torch.where(thorny, torch.tensor(1.0), torch.tensor(float(pp_ath_scale)))[None, :]

    act_s = (li.study > 0)
    act_t = (li.test > 0)
    f_st = fd.ach_at(s_set, "study")
    pp_s = e96.compute_perforant_drive(act_s, pp_idx, pp_pot=None, dev=dev) * f_st["pp"] * pp_scale_vec

    cells_st = fd.make_cells(s_set, theta, thorny, phase="study")
    n_study_steps = fd.steps_of(fd.STUDY_WINDOW_MS)
    rec_st = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)

    def run_study(g_t, g_a):
        return step_dynamics_e98_mps(
            pp_s, rec_st, cells_st, g_t, g_a, n_study_steps,
            w_olm_rel=w_olm_rel, std_rec=False,
            mossy=exc_s, facilitation=fd.FACILITATION,
            ffi=ffi_s, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=single_s,
        ).float()

    if study_gains is None:
        if mode == "single_g":
            g_st_t, g_st_a = calibrate_single_g(run_study, r_inh, TGT_TOTAL)
        else:
            g_st_t, g_st_a = calibrate_two_pool_homeo(run_study, thorny, TGT_TH, TGT_ATH, 0.7, 1.5)
    else:
        g_st_t, g_st_a = study_gains

    stored = run_study(g_st_t, g_st_a)
    ath_st = round(((stored * (~thorny)[None, :].float()).sum() / stored.sum().clamp_min(1)).item(), 4)
    del rec_st, pp_s, exc_s, single_s, ffi_s
    if dev.type == "mps":
        torch.mps.empty_cache()

    gen_w = torch.Generator().manual_seed(rc.derive("e98 W", net_seed, rates_name, arm))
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


def calibrate_and_run_recall(st, rec_mps, mode, r_inh, w_olm_rel, variant="burst_win150"):
    n_steps = fd.steps_of(150.0) if variant == "burst_win150" else fd.steps_of(fd.RECALL_WINDOW_MS)
    cf = fd.steps_of(94.0) if variant == "burst_win150" else 0
    tgt_tot = st["stored"].sum(1).mean().item()

    def run_rec(g_t, g_a):
        return step_dynamics_e98_mps(
            st["pp_t"], rec_mps, st["cells_rec"], g_t, g_a, n_steps,
            w_olm_rel=w_olm_rel, std_rec=False,
            mossy=st["exc_t"], facilitation=fd.FACILITATION,
            ffi=st["ffi_t"], ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=st["single_t"], count_from=cf,
        ).float()

    if mode == "single_g":
        g_t, g_a = calibrate_single_g(run_rec, r_inh, tgt_tot)
    else:
        g_t, g_a = calibrate_two_pool_homeo(run_rec, st["thorny"], TGT_TH, TGT_ATH, 1.5, 2.5)
    J = run_rec(g_t, g_a)
    return (g_t, g_a), J


@torch.no_grad()
def run_offline_swr_bouts_e98(
    st, rec_mps, g_pv_t, g_pv_a, w_olm_rel, std_rec, ablate_athorny,
    sigma_n, n_bouts=8, dur_ms=6000.0, burn_ms=200.0, seed=98,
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

    V_pv_t = torch.zeros((B, 1), device=dev, dtype=torch.float32)
    V_pv_a = torch.zeros((B, 1), device=dev, dtype=torch.float32)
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
    keep_pv = math.exp(-dt / TAU_PV_MS)
    keep_ipsc_pv = math.exp(-dt / TAU_IPSC_PV_MS)
    keep_olm = math.exp(-dt / TAU_OLM_MS)
    keep_ipsc_olm = math.exp(-dt / TAU_IPSC_OLM_MS)
    keep_fac_olm = math.exp(-dt / TAU_FAC_OLM_MS)
    keep_rec_std = math.exp(-dt / TAU_REC_STD_MS)
    keep_n = math.exp(-dt / 10.0)
    noise_step_sd = float(sigma_n) * float(fd.THETA_IN_VIVO) * math.sqrt(1.0 - keep_n * keep_n)
    out_tol = float(fd.OUT_TOL)

    g_t = float(g_pv_t)
    g_a = float(g_pv_a)
    w_AT = MORSE_MORA_RATIO * (g_a / max(g_t, 1e-8))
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

        inh_pv_t = keep_ipsc_pv * inh_pv_t + (1.0 - keep_ipsc_pv) * g_t * V_pv_t
        inh_pv_a = keep_ipsc_pv * inh_pv_a + (1.0 - keep_ipsc_pv) * g_a * V_pv_a
        if g_olm > 0.0:
            inh_olm = keep_ipsc_olm * inh_olm + (1.0 - keep_ipsc_olm) * g_olm * V_olm

        out_T = (out * t_mask).sum(dim=1, keepdim=True)
        out_A = (out * a_mask).sum(dim=1, keepdim=True)
        V_pv_t = keep_pv * V_pv_t + (1.0 - keep_pv) * (out_T + w_AT * out_A)
        V_pv_a = keep_pv * V_pv_a + (1.0 - keep_pv) * (out_A + W_TA_CROSS * out_T)
        if g_olm > 0.0:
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
        for pp_sc in [0.56, 1.00]:
            for r_inh in [0.91, 1.00, 1.83]:
                key = f"{rates_name}_pp{pp_sc:.2f}_r{r_inh:.2f}_0.74"
                if key in sw:
                    print("A1 skip:", key, flush=True)
                    continue
                t0 = time.time()
                st = build_network_e98("u0.07_T0.68", 0.8, rates_name, pp_sc, 0.0, "0.74",
                                       "single_g", r_inh, s_set, pairs, dev)
                d_val = e81.separation(st["W"], st["stored"], st["thorny"])
                d_val = None if math.isnan(d_val) else round(d_val, 2)
                rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
                g_rec, J = calibrate_and_run_recall(st, rec_mps, "single_g", r_inh, 0.0, "burst_win150")
                m = subtype_recall_metrics(st["li"], J, st["stored"], st["thorny"], "u0.07_T0.68")
                m.update({
                    "mode": "single_g", "rates": rates_name, "pp_ath_scale": pp_sc, "r_inh": r_inh,
                    "d_measured": d_val, "study_gains": st["study_gains"], "recall_gains": g_rec,
                    "athorny_share_study": st["athorny_share_study"], "seconds": round(time.time() - t0, 1),
                })
                sw[key] = m
                print(f"E98A1 {key}: ath_st={m['athorny_share_study']:.3f} ath_rec={m['athorny_share']:.3f} (T:{m['joined_T']},A:{m['joined_A']}) rep={m['exact_copy_overlap']:.3f}(T:{m['exact_overlap_T']},A:{m['exact_overlap_A']}) keepA={m['keep_ratio_act']:.3f} foil={m['foil_best_overlap']:.3f} d'={d_val} ({m['seconds']}s)", flush=True)
                del rec_mps, st
                if dev.type == "mps":
                    torch.mps.empty_cache()
                out_path.write_text(json.dumps(res, indent=1))


def run_partA2(dev, res, out_path, s_set, pairs):
    co = res.setdefault("partA2_two_pool_homeo", {})
    study_cache = {}
    for cond in ["u0.07_T0.68", "u0.19_T0.68"]:
        u_tag = cond.split("_")[0]
        for R_val in [0.8, 0.67]:
            for w_olm in [0.0, 0.35]:
                for arm in ["control", "0.74"]:
                    key = f"{u_tag}_R{R_val}_olm{w_olm:.2f}_{arm}"
                    if key in co:
                        print("A2 skip:", key, flush=True)
                        continue
                    t0 = time.time()
                    sg_key = (cond, w_olm)
                    st = build_network_e98(cond, R_val, "watson", 0.56, w_olm, arm,
                                           "two_pool_homeo", 1.0, s_set, pairs, dev,
                                           study_gains=study_cache.get(sg_key))
                    study_cache[sg_key] = st["study_gains"]
                    d_val = e81.separation(st["W"], st["stored"], st["thorny"])
                    d_val = None if math.isnan(d_val) else round(d_val, 2)
                    rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
                    g_rec, J = calibrate_and_run_recall(st, rec_mps, "two_pool_homeo", 1.0, w_olm, "burst_win150")
                    m = subtype_recall_metrics(st["li"], J, st["stored"], st["thorny"], cond)
                    m.update({
                        "mode": "two_pool_homeo", "cond": cond, "R": R_val, "rates": "watson",
                        "pp_ath_scale": 0.56, "w_olm_rel": w_olm, "arm": arm, "d_measured": d_val,
                        "study_gains": st["study_gains"], "recall_gains": g_rec,
                        "athorny_share_study": st["athorny_share_study"], "seconds": round(time.time() - t0, 1),
                    })
                    co[key] = m
                    print(f"E98A2 {key}: ath_st={m['athorny_share_study']:.3f} ath_rec={m['athorny_share']:.3f} (T:{m['joined_T']},A:{m['joined_A']}) rep={m['exact_copy_overlap']:.3f}(T:{m['exact_overlap_T']},A:{m['exact_overlap_A']}) keepN={m['keep_ratio_nom']:.3f} keepA={m['keep_ratio_act']:.3f} foil={m['foil_best_overlap']:.3f} g_rec={g_rec} ({m['seconds']}s)", flush=True)
                    del rec_mps, st
                    if dev.type == "mps":
                        torch.mps.empty_cache()
                    out_path.write_text(json.dumps(res, indent=1))


def run_partB(dev, s_set, pairs):
    pa = json.loads((RES / "e98_partA_two_layer_N21500.json").read_text())["partA2_two_pool_homeo"]
    out_path = RES / "e98_partB_swr_N21500.json"
    res = json.loads(out_path.read_text()) if out_path.is_file() else {
        "experiment": "e98_partB", "N": N_FULL, "zero_copying": True, "runs": {}
    }
    runs = res["runs"]

    for arm in ["0.74", "control"]:
        for w_olm in [0.0, 0.35]:
            pa_key = f"u0.07_R0.8_olm{w_olm:.2f}_{arm}"
            g_st = tuple(pa[pa_key]["study_gains"])
            g_rec_t, g_rec_a = pa[pa_key]["recall_gains"]
            need_any = any(
                f"{arm}_olm{w_olm:.2f}_gs{gs:.2f}_std{int(std)}_ath{int(not abl)}_sig{sig:.2f}" not in runs
                for gs in [1.00, 0.85]
                for std in [False, True]
                for abl in [False, True]
                for sig in [0.55, 0.85, 1.20]
            )
            if not need_any:
                continue
            st = build_network_e98("u0.07_T0.68", 0.8, "watson", 0.56, w_olm, arm,
                                   "two_pool_homeo", 1.0, s_set, pairs, dev, study_gains=g_st)
            rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
            for gs in [1.00, 0.85]:
                for std_rec in [False, True]:
                    for abl in [False, True]:
                        for sig in [0.55, 0.85, 1.20]:
                            rkey = f"{arm}_olm{w_olm:.2f}_gs{gs:.2f}_std{int(std_rec)}_ath{int(not abl)}_sig{sig:.2f}"
                            if rkey in runs:
                                continue
                            t0 = time.time()
                            m = run_offline_swr_bouts_e98(
                                st, rec_mps, g_rec_t * gs, g_rec_a * gs, w_olm, std_rec, abl,
                                sigma_n=sig, n_bouts=8, dur_ms=6000.0, burn_ms=200.0, seed=98,
                            )
                            m["arm"] = arm
                            m["g_scale"] = gs
                            m["seconds"] = round(time.time() - t0, 1)
                            runs[rkey] = m
                            print(f"E98B {rkey}: ev/b={m['events_per_bout']} dur={m['dur_med_ms']}ms iqr={m['dur_iqr_ms']} pk={m['peak_tot_med']}(T:{m['peak_T_med']},A:{m['peak_A_med']}) o1={m['peak_o1_med']} mems={m['distinct_mems_per_bout']} maxF={m['max_tot_frac']} lock={m['locked_at_end_bouts']} ({m['seconds']}s)", flush=True)
                            out_path.write_text(json.dumps(res, indent=1))
            del rec_mps, st
            if dev.type == "mps":
                torch.mps.empty_cache()
    print("E98 Part B COMPLETE ->", out_path, flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["partA1", "partA2", "partB", "all"])
    ap.add_argument("--threads", type=int, default=6)
    a = ap.parse_args()
    torch.set_num_threads(a.threads)
    dev = mps_accel.get_device()
    print(f"E98 starting ({a.mode}, TRUE zero-copying N={N_FULL}) on device={dev}", flush=True)
    s_set = e96.get_base_setting()
    pairs = inp.mst_pairs()
    out_a = RES / "e98_partA_two_layer_N21500.json"
    res_a = json.loads(out_a.read_text()) if out_a.is_file() else {
        "experiment": "e98_partA", "N": N_FULL, "zero_copying": True,
    }
    if a.mode in ("partA1", "all"):
        run_partA1(dev, res_a, out_a, s_set, pairs)
    if a.mode in ("partA2", "all"):
        run_partA2(dev, res_a, out_a, s_set, pairs)
    if a.mode in ("partB", "all"):
        run_partB(dev, s_set, pairs)
    print("E98 ALL DONE!", flush=True)


if __name__ == "__main__":
    main()
