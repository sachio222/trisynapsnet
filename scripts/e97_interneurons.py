"""E97 (docs/e97_protocol.md, pre-registered commit 436eea5):
Explicit subtype-specific biophysical CA3 interneurons (PV_T, PV_A, OLM) on 100%
zero-copying N=21,500 CA3 cells — waking recall, emergent athorny participation,
and genuine offline sharp-wave ripples.

    python -I scripts/e97_interneurons.py partA
    python -I scripts/e97_interneurons.py partB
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
TAU_PV_MS = 9.0          # Miles 1990 (9 +- 3 ms, 37 C CA3 slices)
TAU_IPSC_PV_MS = fd.IPSC_DECAY_MS  # 6.9 ms (Bazelot 2010)
TAU_OLM_MS = 20.0        # Slow dendritic O-LM (Hajos 2013: 88.1% of SWRs)
TAU_IPSC_OLM_MS = 18.0   # Dendritic GABA-A decay
TAU_FAC_OLM_MS = 150.0   # Facilitating PC->OLM (Pouille & Scanziani 2004)
U0_OLM = 0.15
U_INC_OLM = 0.08
W_TA_CROSS = 0.105       # Watson 2025: across-type 0.62% / deep-deep 5.92%
MORSE_MORA_RATIO = 1.92  # Morse-Mora 2026: -2.5 mV onto T / -1.3 mV onto A
U0_REC_STD = 0.25        # CA3-CA3 recurrent STD (Guzman 2016 / Romani & Tsodyks 2015)
TAU_REC_STD_MS = 600.0


@torch.no_grad()
def step_dynamics_e97_mps(
    ext, rec_mps, cells, g_pv, n_steps,
    r_inh=0.91, w_olm_rel=0.0, std_rec=False,
    mossy=None, facilitation=None, ffi=None, ffi_from=1, mossy_single=None,
    count_from=0, ablate_athorny=False,
):
    """Explicit subtype-specific PV_T, PV_A, and facilitating O-LM interneurons on MPS fp32."""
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

    # Interneuron states (per item in batch)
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
    f_T = float(thorny_d.float().mean().item())
    f_A = max(1e-6, 1.0 - f_T)

    theta = mps_accel._to(c.theta.float() if torch.is_tensor(c.theta) else float(c.theta), dev)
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

    w_AT = MORSE_MORA_RATIO * r_inh
    g_pv_t = float(g_pv)
    g_pv_a = float(r_inh * g_pv)
    g_olm = float(w_olm_rel * g_pv)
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
        # Excitatory drive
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

        # 1-step disynaptic transmission: IPSC reads V_PV(t), V_OLM(t) before updating them to t+dt
        inh_pv_t = keep_ipsc_pv * inh_pv_t + (1.0 - keep_ipsc_pv) * g_pv_t * V_pv_t
        inh_pv_a = keep_ipsc_pv * inh_pv_a + (1.0 - keep_ipsc_pv) * g_pv_a * V_pv_a
        if g_olm > 0.0:
            inh_olm = keep_ipsc_olm * inh_olm + (1.0 - keep_ipsc_olm) * g_olm * V_olm

        # Update interneuron membranes from current pyramidal outputs
        a_T = (out * t_mask).sum(dim=1, keepdim=True) / f_T
        a_A = (out * a_mask).sum(dim=1, keepdim=True) / f_A
        E_pv_t = a_T + w_AT * a_A
        E_pv_a = a_A + W_TA_CROSS * a_T
        V_pv_t = keep_pv * V_pv_t + (1.0 - keep_pv) * E_pv_t
        V_pv_a = keep_pv * V_pv_a + (1.0 - keep_pv) * E_pv_a
        if g_olm > 0.0:
            out_tot = out.sum(dim=1, keepdim=True)
            V_olm = keep_olm * V_olm + (1.0 - keep_olm) * (u_olm * out_tot)
            a_pop = out_tot / pop_norm
            u_olm = (U0_OLM + (u_olm - U0_OLM) * keep_fac_olm
                     + U_INC_OLM * (1.0 - u_olm) * a_pop * (dt / 10.0)).clamp(U0_OLM, 1.0)

        # Membrane update with subtype-specific perisomatic + dendritic inhibition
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

    joined = (spikes >= fd.SPIKES_TO_JOIN).cpu()
    return joined


def build_network_e97(cond, R_val, rates_name, r_inh, w_olm_rel, arm, s_set, pairs, dev,
                      study_gain=None):
    """Build 100% genuine zero-copying N=21,500 CA3 with explicit PV_T, PV_A, OLM interneurons."""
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

    act_s = (li.study > 0)
    act_t = (li.test > 0)
    f_st = fd.ach_at(s_set, "study")
    pp_s = e96.compute_perforant_drive(act_s, pp_idx, pp_pot=None, dev=dev) * f_st["pp"]

    cells_st = fd.make_cells(s_set, theta, thorny, phase="study")
    n_study_steps = fd.steps_of(fd.STUDY_WINDOW_MS)
    rec_st = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)

    def run_study(g_st):
        return step_dynamics_e97_mps(
            pp_s, rec_st, cells_st, g_st, n_study_steps,
            r_inh=r_inh, w_olm_rel=w_olm_rel, std_rec=False,
            mossy=exc_s, facilitation=fd.FACILITATION,
            ffi=ffi_s, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=single_s,
        ).float()

    target_k = round(0.02 * N_FULL)
    if study_gain is None:
        lo, hi = 0.01, 2.0
        while run_study(lo).sum(1).mean().item() < target_k and lo > 1e-6:
            lo *= 0.25
        while run_study(hi).sum(1).mean().item() > target_k and hi < 100.0:
            hi *= 2.0
        mid = 0.5 * (lo + hi)
        for _ in range(14):
            mid = 0.5 * (lo + hi)
            m_act = run_study(mid).sum(1).mean().item()
            if abs(m_act - target_k) <= max(1.0, 0.015 * target_k):
                break
            lo, hi = (lo, mid) if m_act < target_k else (mid, hi)
        study_gain = round(mid, 6)

    stored = run_study(study_gain)
    ath_study = round(((stored * (~thorny)[None, :].float()).sum() / stored.sum().clamp_min(1)).item(), 4)
    del rec_st, pp_s, exc_s, single_s, ffi_s
    if dev.type == "mps":
        torch.mps.empty_cache()

    gen_w = torch.Generator().manual_seed(rc.derive("e97 W", net_seed, rates_name, arm))
    W, P, C = e94.build_weights_and_P(arm, S, stored, gen_w, e96.REC_LTP)
    del S, W0
    pp_pot = e96.potentiate_perforant_plateau(stored, act_s, pp_idx, net_seed, p=e96.PLATEAU_P, f=e96.EVENT_F)
    pp_t = e96.compute_perforant_drive(act_t, pp_idx, pp_pot=pp_pot, pp_ltp=e96.PP_LTP, dev=dev)
    del pp_idx, pp_pot

    mask = thorny.float()[None, :]
    exc_t, single_t = fd.mossy_excitation(mossy, dg_t, bursts_t, s_set["mossy"] * 1.0, mask)
    ffi_t = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t) * mask, s_set["ffi"] * 1.0,
                                      s_set["spread"], thorny)
    cells_rec = fd.make_cells(s_set, theta, thorny, phase="recall")

    return {
        "li": li, "N": N_FULL, "study_gain": study_gain, "athorny_share_study": ath_study,
        "stored": stored, "thorny": thorny, "theta": theta, "W": W,
        "pp_t": pp_t, "exc_t": exc_t, "single_t": single_t, "ffi_t": ffi_t,
        "cells_rec": cells_rec,
    }


def bisect_recall_e97(st, rec_mps, r_inh, w_olm_rel, variant="burst_win150"):
    tgt = st["stored"].sum(1).mean().item()
    n_steps = fd.steps_of(150.0) if variant == "burst_win150" else fd.steps_of(fd.RECALL_WINDOW_MS)
    cf = fd.steps_of(94.0) if variant == "burst_win150" else 0

    def run_g(g):
        return step_dynamics_e97_mps(
            st["pp_t"], rec_mps, st["cells_rec"], g, n_steps,
            r_inh=r_inh, w_olm_rel=w_olm_rel, std_rec=False,
            mossy=st["exc_t"], facilitation=fd.FACILITATION,
            ffi=st["ffi_t"], ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=st["single_t"], count_from=cf,
        ).float()

    lo, hi = 0.01, 2.0
    while run_g(lo).sum(1).mean().item() < tgt and lo > 1e-6:
        lo *= 0.25
    while run_g(hi).sum(1).mean().item() > tgt and hi < 100.0:
        hi *= 2.0
    mid = 0.5 * (lo + hi)
    n = tgt
    for _ in range(14):
        mid = 0.5 * (lo + hi)
        n = run_g(mid).sum(1).mean().item()
        if abs(n - tgt) <= max(1.0, 0.015 * tgt):
            break
        lo, hi = (lo, mid) if n < tgt else (mid, hi)
    J = run_g(mid)
    return round(mid, 6), J


@torch.no_grad()
def run_offline_swr_bouts(
    st, rec_mps, g_pv, r_inh, w_olm_rel, std_rec, ablate_athorny,
    sigma_n, n_bouts=8, dur_ms=6000.0, burn_ms=200.0, seed=97,
):
    """Run n_bouts parallel 6-second offline NREM bouts under strictly subthreshold OU noise."""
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
    f_T = float(thorny_d.float().mean().item())
    f_A = max(1e-6, 1.0 - f_T)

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

    w_AT = MORSE_MORA_RATIO * r_inh
    g_pv_t = float(g_pv)
    g_pv_a = float(r_inh * g_pv)
    g_olm = float(w_olm_rel * g_pv)
    pop_norm = 0.02 * N

    # Stored memories on MPS for overlap readout every 5 steps (10 ms)
    stored_d = st["stored"].to(dev, dtype=torch.float32)  # (128, N)
    stored_norm = stored_d.sum(dim=1).clamp_min(1.0)[None, :]  # (1, 128)
    stored_T = stored_d.T.contiguous()  # (N, 128)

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

    # Trace buffers on CPU (post burn-in)
    T_trace = n_steps - burn_steps
    act_T_tr = torch.zeros((B, T_trace), dtype=torch.int32)
    act_A_tr = torch.zeros((B, T_trace), dtype=torch.int32)
    # Sample memory overlap every 5 steps (10 ms)
    n_ov = (T_trace + 4) // 5
    o1_tr = torch.zeros((B, n_ov), dtype=torch.float32)
    o2_tr = torch.zeros((B, n_ov), dtype=torch.float32)
    id1_tr = torch.zeros((B, n_ov), dtype=torch.int32)

    for k in range(n_steps):
        # Strictly zero-mean subthreshold OU noise
        z = torch.randn((B, N), device=dev, dtype=torch.float32, generator=gen)
        noise = keep_n * noise + noise_step_sd * z
        E = R + noise
        syn = keep_e * syn + (1.0 - keep_e) * E

        inh_pv_t = keep_ipsc_pv * inh_pv_t + (1.0 - keep_ipsc_pv) * g_pv_t * V_pv_t
        inh_pv_a = keep_ipsc_pv * inh_pv_a + (1.0 - keep_ipsc_pv) * g_pv_a * V_pv_a
        if g_olm > 0.0:
            inh_olm = keep_ipsc_olm * inh_olm + (1.0 - keep_ipsc_olm) * g_olm * V_olm

        a_T = (out * t_mask).sum(dim=1, keepdim=True) / f_T
        a_A = (out * a_mask).sum(dim=1, keepdim=True) / f_A
        V_pv_t = keep_pv * V_pv_t + (1.0 - keep_pv) * (a_T + w_AT * a_A)
        V_pv_a = keep_pv * V_pv_a + (1.0 - keep_pv) * (a_A + W_TA_CROSS * a_T)
        if g_olm > 0.0:
            out_tot = out.sum(dim=1, keepdim=True)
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
                ov = (act_bin @ stored_T) / stored_norm  # (B, 128)
                top2 = ov.topk(2, dim=1)
                o1_tr[:, oi] = top2.values[:, 0].cpu()
                o2_tr[:, oi] = top2.values[:, 1].cpu()
                id1_tr[:, oi] = top2.indices[:, 0].to("cpu", dtype=torch.int32)

    del stored_d, stored_T
    if dev.type == "mps":
        torch.mps.empty_cache()

    # Score SWR events across the B bouts using exact pre-registered criteria:
    # Upward crossing >= 0.5% (108 cells), return below 0.2% (43 cells)
    hi_thr = round(0.005 * N)   # 108
    lo_thr = round(0.002 * N)   # 43

    all_durs = []
    all_peaks_tot = []
    all_peaks_T = []
    all_peaks_A = []
    all_o1 = []
    all_iris = []
    bout_events = []
    bout_distinct_mems = []
    bout_transitions = []
    n_locked_end = 0
    max_T_all = int(act_T_tr.max().item())
    max_A_all = int(act_A_tr.max().item())
    max_tot_all = int((act_T_tr + act_A_tr).max().item())
    mean_T_all = round(act_T_tr.float().mean().item(), 1)
    mean_A_all = round(act_A_tr.float().mean().item(), 1)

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
                dur = (ev_end - ev_start) * dt
                all_durs.append(dur)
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
            dur = (len(tot) - ev_start) * dt
            all_durs.append(dur)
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
        trans = sum(1 for j in range(1, len(mems_this_bout)) if mems_this_bout[j] != mems_this_bout[j - 1])
        bout_transitions.append(trans)

    def pct(vals, q):
        if not vals:
            return None
        sv = sorted(vals)
        k_i = max(0, min(len(sv) - 1, int(round(q * (len(sv) - 1)))))
        return round(sv[k_i], 1)

    return {
        "n_bouts": B,
        "dur_post_burn_ms": dur_ms - burn_ms,
        "sigma_n": sigma_n,
        "g_pv": g_pv,
        "r_inh": r_inh,
        "w_olm_rel": w_olm_rel,
        "std_rec": std_rec,
        "ablate_athorny": ablate_athorny,
        "total_events": sum(bout_events),
        "events_per_bout": round(sum(bout_events) / B, 2),
        "events_per_sec": round(sum(bout_events) / (B * (dur_ms - burn_ms) / 1000.0), 3),
        "locked_at_end_bouts": n_locked_end,
        "dur_med_ms": pct(all_durs, 0.5),
        "dur_iqr_ms": [pct(all_durs, 0.25), pct(all_durs, 0.75)],
        "iri_med_ms": pct(all_iris, 0.5),
        "peak_tot_med": pct(all_peaks_tot, 0.5),
        "peak_T_med": pct(all_peaks_T, 0.5),
        "peak_A_med": pct(all_peaks_A, 0.5),
        "peak_o1_med": round(statistics.median(all_o1), 3) if all_o1 else None,
        "distinct_mems_per_bout": round(sum(bout_distinct_mems) / B, 2),
        "transitions_per_bout": round(sum(bout_transitions) / B, 2),
        "max_tot_cells": max_tot_all,
        "max_T_cells": max_T_all,
        "max_A_cells": max_A_all,
        "max_tot_frac": round(max_tot_all / N, 4),
        "mean_T_cells": mean_T_all,
        "mean_A_cells": mean_A_all,
    }


def run_partA(dev):
    s_set = e96.get_base_setting()
    pairs = inp.mst_pairs()
    out_path = RES / "e97_partA_interneurons_N21500.json"
    res = json.loads(out_path.read_text()) if out_path.is_file() else {
        "experiment": "e97_partA", "N": N_FULL, "zero_copying": True,
        "sweep_u007_R08": {}, "corners_watson_r091": {}
    }

    # 1. Primary sweep: {watson, sammons} x {0.91, 1.00, 1.83} x {OLM off, on} x {control, 0.74} at u0.07 R0.8
    sw = res["sweep_u007_R08"]
    study_cache = {}
    for rates_name in ["watson", "sammons"]:
        for r_inh in [0.91, 1.00, 1.83]:
            for w_olm in [0.0, 0.35]:
                for arm in ["control", "0.74"]:
                    key = f"{rates_name}_r{r_inh:.2f}_olm{w_olm:.2f}_{arm}"
                    if key in sw:
                        print("Part A skip (done):", key, flush=True)
                        continue
                    t0 = time.time()
                    sg_key = (rates_name, r_inh, w_olm)
                    st = build_network_e97("u0.07_T0.68", 0.8, rates_name, r_inh, w_olm, arm,
                                           s_set, pairs, dev, study_gain=study_cache.get(sg_key))
                    study_cache[sg_key] = st["study_gain"]
                    d_val = round(e81.separation(st["W"], st["stored"], st["thorny"]), 2)
                    rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
                    g_rec, J = bisect_recall_e97(st, rec_mps, r_inh, w_olm, variant="burst_win150")
                    m = e96.phys_metrics(st["li"], J, st["stored"], st["thorny"], "u0.07_T0.68")
                    m.update({
                        "rates": rates_name, "r_inh": r_inh, "w_olm_rel": w_olm, "arm": arm,
                        "d_measured": d_val, "study_gain": st["study_gain"],
                        "recall_gain": g_rec, "athorny_share_study": st["athorny_share_study"],
                        "seconds": round(time.time() - t0, 1),
                    })
                    sw[key] = m
                    print(f"E97A {key}: ath_st={m['athorny_share_study']:.3f} ath_rec={m['athorny_share']:.3f} rep={m['exact_copy_overlap']:.3f} keepN={m['keep_ratio_nom']:.3f} keepA={m['keep_ratio_act']:.3f} foil={m['foil_best_overlap']:.3f} d'={d_val} ({m['seconds']}s)", flush=True)
                    del rec_mps, st
                    if dev.type == "mps":
                        torch.mps.empty_cache()
                    out_path.write_text(json.dumps(res, indent=1))

    # 2. Full 4-corner (u, R) check at WATSON_RATES, r_inh=0.91, OLM off & on
    co = res["corners_watson_r091"]
    for cond in ["u0.07_T0.68", "u0.19_T0.68"]:
        u_tag = cond.split("_")[0]
        for R_val in [0.8, 0.67]:
            for w_olm in [0.0, 0.35]:
                for arm in ["control", "0.74"]:
                    key = f"{u_tag}_R{R_val}_olm{w_olm:.2f}_{arm}"
                    if key in co:
                        print("Part A corner skip (done):", key, flush=True)
                        continue
                    t0 = time.time()
                    sg_key = ("watson", 0.91, w_olm, cond)
                    st = build_network_e97(cond, R_val, "watson", 0.91, w_olm, arm,
                                           s_set, pairs, dev, study_gain=study_cache.get(sg_key))
                    study_cache[sg_key] = st["study_gain"]
                    d_val = round(e81.separation(st["W"], st["stored"], st["thorny"]), 2)
                    rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
                    g_rec, J = bisect_recall_e97(st, rec_mps, 0.91, w_olm, variant="burst_win150")
                    m = e96.phys_metrics(st["li"], J, st["stored"], st["thorny"], cond)
                    m.update({
                        "cond": cond, "R": R_val, "rates": "watson", "r_inh": 0.91,
                        "w_olm_rel": w_olm, "arm": arm, "d_measured": d_val,
                        "study_gain": st["study_gain"], "recall_gain": g_rec,
                        "athorny_share_study": st["athorny_share_study"],
                        "seconds": round(time.time() - t0, 1),
                    })
                    co[key] = m
                    print(f"E97A corner {key}: ath_st={m['athorny_share_study']:.3f} ath_rec={m['athorny_share']:.3f} rep={m['exact_copy_overlap']:.3f} keepN={m['keep_ratio_nom']:.3f} keepA={m['keep_ratio_act']:.3f} foil={m['foil_best_overlap']:.3f} ({m['seconds']}s)", flush=True)
                    del rec_mps, st
                    if dev.type == "mps":
                        torch.mps.empty_cache()
                    out_path.write_text(json.dumps(res, indent=1))
    print("E97 Part A COMPLETE ->", out_path, flush=True)


def run_partB(dev):
    s_set = e96.get_base_setting()
    pairs = inp.mst_pairs()
    pa = json.loads((RES / "e97_partA_interneurons_N21500.json").read_text())["sweep_u007_R08"]
    out_path = RES / "e97_partB_swr_N21500.json"
    res = json.loads(out_path.read_text()) if out_path.is_file() else {
        "experiment": "e97_partB", "N": N_FULL, "zero_copying": True, "runs": {}
    }
    runs = res["runs"]

    # Primary factorial on WATSON_RATES (r_inh=0.91, u0.07 R0.8), control & 0.74, plus SAMMONS_RATES 0.74
    configs = [
        ("watson", 0.91, "0.74"),
        ("watson", 0.91, "control"),
        ("sammons", 0.91, "0.74"),
    ]
    for rates_name, r_inh, arm in configs:
        for w_olm in [0.0, 0.35]:
            pa_key = f"{rates_name}_r{r_inh:.2f}_olm{w_olm:.2f}_{arm}"
            g_st = pa[pa_key]["study_gain"]
            g_rec = pa[pa_key]["recall_gain"]
            need_any = any(
                f"{pa_key}_std{int(std)}_ath{int(not abl)}_sig{sig:.2f}" not in runs
                for std in [False, True]
                for abl in [False, True]
                for sig in [0.35, 0.55]
            )
            if not need_any:
                continue
            st = build_network_e97("u0.07_T0.68", 0.8, rates_name, r_inh, w_olm, arm,
                                   s_set, pairs, dev, study_gain=g_st)
            rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
            for std_rec in [False, True]:
                for ablate_ath in [False, True]:
                    for sig in [0.35, 0.55]:
                        rkey = f"{pa_key}_std{int(std_rec)}_ath{int(not ablate_ath)}_sig{sig:.2f}"
                        if rkey in runs:
                            continue
                        t0 = time.time()
                        m = run_offline_swr_bouts(
                            st, rec_mps, g_rec, r_inh, w_olm, std_rec, ablate_ath,
                            sigma_n=sig, n_bouts=8, dur_ms=6000.0, burn_ms=200.0, seed=97,
                        )
                        m["rates"] = rates_name
                        m["arm"] = arm
                        m["seconds"] = round(time.time() - t0, 1)
                        runs[rkey] = m
                        print(f"E97B {rkey}: ev/b={m['events_per_bout']} dur={m['dur_med_ms']}ms iqr={m['dur_iqr_ms']} pk={m['peak_tot_med']}(T:{m['peak_T_med']},A:{m['peak_A_med']}) o1={m['peak_o1_med']} mems={m['distinct_mems_per_bout']} maxFrac={m['max_tot_frac']} lock={m['locked_at_end_bouts']} ({m['seconds']}s)", flush=True)
                        out_path.write_text(json.dumps(res, indent=1))
            del rec_mps, st
            if dev.type == "mps":
                torch.mps.empty_cache()
    print("E97 Part B COMPLETE ->", out_path, flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["partA", "partB", "all"])
    ap.add_argument("--threads", type=int, default=6)
    a = ap.parse_args()
    torch.set_num_threads(a.threads)
    dev = mps_accel.get_device()
    print(f"E97 starting ({a.mode}, TRUE zero-copying N={N_FULL}) on device={dev}", flush=True)
    if a.mode in ("partA", "all"):
        run_partA(dev)
    if a.mode in ("partB", "all"):
        run_partB(dev)


if __name__ == "__main__":
    main()
