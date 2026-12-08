"""E103 (docs/e103_protocol.md, pre-registered commit 45a8149):
Pre-paper adversarial checks (Points 1, 2, 3, 4, 8 of review of 23732a4) on
100% zero-copying N=21,500 networks across 5 independent seeds (0..4):
  Part 1: 4-step DG attribution ladder (1A StreamDG on ColumnarInputs, 1B DaleConvergentDG global on ColumnarInputs)
  Part 2: Thorny-only phi/keepA_T + zero-refit held-out eval list 0 (single-pool & 4-corner two-layer)
  Part 3: Full recorded r_inh sweep in single_g (0.52 & 0.82 Morse-Mora for watson+sammons; 1.83 Zheng for watson)
  Part 4: Cross-pool inhibition sensitivity in two_pool_homeo (independent pools w=0; Morse-Mora -2.5/-1.3 mV)

    python -I scripts/e103_adversarial_checks.py --threads 6
"""
import argparse
import json
import math
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e99_watson_segregated as e99  # noqa: E402
import e102_paper1_5seed as e102     # noqa: E402

torch, fd, inp, rc = e99.torch, e99.fd, e99.inp, e99.rc
mps_accel = e99.mps_accel
e96, e94, e93, e92, e81 = e99.e96, e99.e94, e99.e93, e99.e92, e99.e81
RES = e99.RES
N_FULL = e99.N_FULL
N_LAM = e99.N_LAM

OUT_PATH = RES / "e103_adversarial_checks_N21500.json"


def save_out(out):
    OUT_PATH.write_text(json.dumps(out, indent=1))


def calibrate_global_dg_gain(dr_s, target=600.0):
    """Bisect global fd.dg_inhibition gain to target 2% (600/30,000) active granule cells."""
    lo, hi = 1e-4, 2.0
    while fd.dg_inhibition(dr_s, lo).sum(1).mean().item() < target and lo > 1e-7:
        lo *= 0.25
    while fd.dg_inhibition(dr_s, hi).sum(1).mean().item() > target and hi < 100.0:
        hi *= 2.0
    mid = 0.5 * (lo + hi)
    for _ in range(16):
        mid = 0.5 * (lo + hi)
        act = fd.dg_inhibition(dr_s, mid).sum(1).mean().item()
        if abs(act - target) <= 3.0:
            break
        lo, hi = (lo, mid) if act < target else (mid, hi)
    return round(mid, 6)


def thorny_and_full_metrics(li, J, stored, thorny, cond):
    """Exact e99 subtype metrics PLUS thorny-only phi_repeat_T, phi_lure_T, phi_foil_T, ca3_keep_T, keep_ratio_act_T."""
    from trisynapsnet.model import entorhinal as ec
    m = e99.subtype_recall_metrics(li, J, stored, thorny, cond)
    ty = li.lst["types"]
    src = li.lst["paired"]
    rep = (ty == 0) & (src >= 0)
    lure = (ty == 1) & (src >= 0)
    foil = (ty == 2)

    J_T = J[:, thorny]
    st_T = stored[:, thorny]
    n_st = st_T.shape[0]

    def avg_phi_T(mask, use_src=True):
        idxs = torch.nonzero(mask).flatten().tolist()
        return sum(ec.pair_score(J_T[k], st_T[int(src[k])] if use_src else st_T[k % n_st]) for k in idxs) / max(1, len(idxs))

    p_rep_T = avg_phi_T(rep, True)
    p_lure_T = avg_phi_T(lure, True)
    p_foil_T = avg_phi_T(foil, False)
    ca3_keep_T = (p_lure_T - p_foil_T) / max(p_rep_T - p_foil_T, 1e-6)
    ec_keep = m["ec_keep_act"]
    m.update({
        "phi_repeat_T": round(p_rep_T, 4),
        "phi_lure_T": round(p_lure_T, 4),
        "phi_foil_T": round(p_foil_T, 4),
        "ca3_keep_T": round(ca3_keep_T, 4),
        "keep_ratio_act_T": round(ca3_keep_T / max(ec_keep, 1e-6), 3),
    })
    return m


@torch.no_grad()
def step_dynamics_xpool_mps(
    ext, rec_mps, cells, g_pv_t, g_pv_a, n_steps,
    w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON, mm_asymm=False,
    mossy=None, facilitation=None, ffi=None, ffi_from=1, mossy_single=None,
    count_from=0,
):
    """Exact 1-pole Bazelot PV_T / PV_A dynamics with configurable cross-pool weights (Part 4)."""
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
    out_tol = float(fd.OUT_TOL)

    g_t = float(g_pv_t)
    g_a = float(g_pv_a)
    mm_ratio = 2.5 / 1.3  # 1.9231 (Morse-Mora 2026 mean -2.5 vs -1.3 mV)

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
        if mm_asymm:
            drive_t = g_t * out_T + (mm_ratio * g_a) * out_A
        else:
            drive_t = g_t * (out_T + w_at * out_A)
        drive_a = g_a * (out_A + w_ta * out_T)
        inh_pv_t = keep_ipsc * inh_pv_t + (1.0 - keep_ipsc) * drive_t
        inh_pv_a = keep_ipsc * inh_pv_a + (1.0 - keep_ipsc) * drive_a

        inh_cell = torch.where(thorny_d[None, :], inh_pv_t, inh_pv_a)
        V = decay * V + (1.0 - decay) * (syn - inh_cell)

        new = calc_rate(V, w)
        age = torch.where(new > 0, torch.where(r > 0, age + 1, torch.zeros_like(age)),
                          torch.zeros_like(age))
        if ruled:
            since = since + 1
            start = rule_d & (new > 0) & ~(r > 0) & (left == 0) & (since >= rearm_steps)
            left = torch.where(start, torch.full_like(left, burst_steps), left)
            window = rule_d & (left > 0) & (V > theta)
        rate_now = calc_firing(new, age, window)
        if ruled:
            acc = acc + rate_now * per_step
            whole = torch.floor(acc + 1e-6)
            acc = acc - whole
            since = torch.where(whole >= 1, torch.zeros_like(since), since)
            left = (left - 1).clamp_min(0)
        out = rate_now * out_win
        if beta is not None:
            w = w * adapt_keep + beta * rate_now * per_step

        diff = out - used
        move = (diff.abs() > out_tol) | ((out > 0) != (used > 0))
        if move.any():
            change = torch.where(move, diff, torch.zeros_like(diff))
            R = R + rec_mps.delta(change)
            used = used + change
        if k >= count_from:
            spikes = spikes + rate_now * per_step
        r = new

    return (spikes >= fd.SPIKES_TO_JOIN).cpu()


def run_part1_arm(cond, R_val, mode, net_seed, s_set, pairs, dev):
    """Part 1: 1A StreamDG on ColumnarInputs (global), 1B DaleConvergentDG on ColumnarInputs (global)."""
    e92.N_COLS_EC = 2048
    e92.ColumnarInputs.R_VALUE = R_val
    li = e92.ColumnarInputs(cond, "background", net_seed, 0, pairs)

    if mode == "StreamDG_col":
        dg = rc.StreamDG(inp.N_UNITS, 30000, 600, seed=net_seed)
    elif mode == "DaleGlobal_col":
        dg = e92.DaleConvergentDG(inp.N_UNITS, 30000, 600, seed=net_seed,
                                  d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)
    else:
        raise ValueError(mode)

    dr_s = dg.drive(li.study)
    dr_t = dg.drive(li.test)
    dg_gain = calibrate_global_dg_gain(dr_s, target=600.0)
    dg_s = fd.dg_inhibition(dr_s, dg_gain)
    dg_t = fd.dg_inhibition(dr_t, dg_gain)
    bursts_s = e96.drive_burst_mask(dr_s, dg_s)
    bursts_t = e96.drive_burst_mask(dr_t, dg_t)
    mossy = rc.MossyFibres(30000, N_FULL, in_degree=280, seed=net_seed)

    dg_m = e102.dg_transfer_metrics(li, dg_s, dg_t)
    pp_idx = e96.wire_perforant_idx(N_FULL, inp.N_UNITS, net_seed, in_degree=e96.PP_DEGREE)
    exc_s, single_s, ffi_s, thorny, theta = fd.study_parts(s_set, N_FULL, mossy, dg_s, net_seed, bursts_s)
    S = fd.recurrent_scale(N_FULL, thorny, fd.WATSON_RATES, net_seed).float()
    W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)

    act_s = (li.study > 0)
    act_t = (li.test > 0)
    f_st = fd.ach_at(s_set, "study")
    pp_s = e96.compute_perforant_drive(act_s, pp_idx, pp_pot=None, dev=dev) * f_st["pp"]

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

    target_k = round(0.02 * N_FULL)
    lo, hi = 0.001, 0.5
    while run_study(lo).sum(1).mean().item() < target_k and lo > 1e-6:
        lo *= 0.25
    while run_study(hi).sum(1).mean().item() > target_k and hi < 50.0:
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
    del rec_st, pp_s, exc_s, single_s, ffi_s
    if dev.type == "mps":
        torch.mps.empty_cache()

    gen_w = torch.Generator().manual_seed(rc.derive("e103P1 W", net_seed, mode, cond))
    W, P, C = e94.build_weights_and_P("0.74", S, stored, gen_w, e96.REC_LTP)
    del S, W0
    pp_pot = e96.potentiate_perforant_plateau(stored, act_s, pp_idx, net_seed, p=e96.PLATEAU_P, f=e96.EVENT_F)
    pp_t = e96.compute_perforant_drive(act_t, pp_idx, pp_pot=pp_pot, pp_ltp=e96.PP_LTP, dev=dev)
    del pp_idx, pp_pot

    mask = thorny.float()[None, :]
    exc_t, single_t = fd.mossy_excitation(mossy, dg_t, bursts_t, s_set["mossy"] * 1.0, mask)
    ffi_t = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t) * mask, s_set["ffi"] * 1.0,
                                      s_set["spread"], thorny)
    cells_rec = fd.make_cells(s_set, theta, thorny, phase="recall")
    cells_rec.inh_scale = torch.where(thorny, torch.tensor(1.0), torch.tensor(float(fd.ATHORNY_INHIBITION)))

    st = {
        "li": li, "N": N_FULL, "stored": stored, "thorny": thorny,
        "W": W, "pp_t": pp_t, "exc_t": exc_t, "single_t": single_t, "ffi_t": ffi_t,
        "cells_rec": cells_rec,
    }
    d_val = e81.separation(W, stored, thorny)
    d_val = None if math.isnan(d_val) else round(d_val, 2)
    rec_mps = mps_accel.MPSRecurrent(W, dev=dev)
    g_rec, _ = e96.bisect_recall_gain(st, rec_mps, variant="burst_win150")
    J = e96.run_recall_mps(st, rec_mps, g_rec, variant="burst_win150", n_les=0)
    m = thorny_and_full_metrics(li, J, stored, thorny, cond)
    m.update(dg_m)
    m.update({
        "net_seed": net_seed, "mode": mode, "cond": cond, "R": R_val, "arm": "0.74",
        "d_measured": d_val, "dg_gain": dg_gain, "study_gain": study_gain, "recall_gain": g_rec,
    })
    del rec_mps, st
    if dev.type == "mps":
        torch.mps.empty_cache()
    return m


def eval_frozen_list(dg, dg_gain, mossy, pp_idx, thorny, theta, S, cond, R_val,
                     split, net_seed, architecture, st_gains, rec_gains, s_set, pairs, dev):
    """Evaluate a frozen physical network + frozen gains on either background list 0 or held-out eval list 0."""
    e92.N_COLS_EC = 2048
    e92.ColumnarInputs.R_VALUE = R_val
    li = e92.ColumnarInputs(cond, split, net_seed, 0, pairs)

    dr_s = dg.drive(li.study)
    dr_t = dg.drive(li.test)
    dg_s = e93.lamellar_dg_inhibition(dr_s, dg_gain, N_LAM, 0)
    dg_t = e93.lamellar_dg_inhibition(dr_t, dg_gain, N_LAM, 0)
    bursts_s = e96.drive_burst_mask(dr_s, dg_s)
    bursts_t = e96.drive_burst_mask(dr_t, dg_t)

    mask = thorny.float()[None, :]
    f_st = fd.ach_at(s_set, "study")
    exc_s, single_s = fd.mossy_excitation(mossy, dg_s, bursts_s, s_set["mossy"] * f_st["mossy"], mask)
    ffi_s = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_s) * mask, s_set["ffi"] * f_st["ffi"],
                                      s_set["spread"], thorny)
    W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)
    act_s = (li.study > 0)
    act_t = (li.test > 0)
    cells_st = fd.make_cells(s_set, theta, thorny, phase="study")
    n_study_steps = fd.steps_of(fd.STUDY_WINDOW_MS)
    rec_st = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)

    if architecture == "single_pool":
        pp_s = e96.compute_perforant_drive(act_s, pp_idx, pp_pot=None, dev=dev) * f_st["pp"]
        fire_st = fd.Fire(gain=float(st_gains), cells=cells_st)
        st0 = fd.State(torch.zeros_like(pp_s))
        _, _, _, joined = mps_accel.step_dynamics_mps(
            st0, pp_s, rec_st, fire_st, n_study_steps,
            mossy=exc_s, facilitation=fd.FACILITATION,
            ffi=ffi_s, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=single_s,
        )
        stored = joined.float()
        w_tag = rc.derive("e102A W", net_seed, "DaleConvergentDG", cond) if split == "background" else rc.derive("e103eval W", net_seed, "single", cond, split)
    else:
        pp_scale_vec = torch.where(thorny, torch.tensor(1.0), torch.tensor(e99.PP_ATH_CUI))[None, :]
        pp_s = e96.compute_perforant_drive(act_s, pp_idx, pp_pot=None, dev=dev) * f_st["pp"] * pp_scale_vec
        stored = e99.step_dynamics_e99_mps(
            pp_s, rec_st, cells_st, st_gains[0], st_gains[1], n_study_steps,
            w_olm_rel=0.0, std_rec=False,
            mossy=exc_s, facilitation=fd.FACILITATION,
            ffi=ffi_s, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=single_s,
        ).float()
        w_tag = rc.derive("e99 W", net_seed, "watson", "0.74") if split == "background" else rc.derive("e103eval W", net_seed, "twolay", cond, R_val, split)

    del rec_st, pp_s, exc_s, single_s, ffi_s, W0
    if dev.type == "mps":
        torch.mps.empty_cache()

    gen_w = torch.Generator().manual_seed(w_tag)
    W, P, C = e94.build_weights_and_P("0.74", S, stored, gen_w, e96.REC_LTP)
    pp_pot = e96.potentiate_perforant_plateau(stored, act_s, pp_idx, net_seed, p=e96.PLATEAU_P, f=e96.EVENT_F)
    pp_t = e96.compute_perforant_drive(act_t, pp_idx, pp_pot=pp_pot, pp_ltp=e96.PP_LTP, dev=dev)
    if architecture != "single_pool":
        pp_t = pp_t * pp_scale_vec
    del pp_pot

    exc_t, single_t = fd.mossy_excitation(mossy, dg_t, bursts_t, s_set["mossy"] * 1.0, mask)
    ffi_t = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t) * mask, s_set["ffi"] * 1.0,
                                      s_set["spread"], thorny)
    cells_rec = fd.make_cells(s_set, theta, thorny, phase="recall")
    rec_mps = mps_accel.MPSRecurrent(W, dev=dev)

    if architecture == "single_pool":
        cells_rec.inh_scale = torch.where(thorny, torch.tensor(1.0), torch.tensor(float(fd.ATHORNY_INHIBITION)))
        st_tmp = {"N": N_FULL, "pp_t": pp_t, "exc_t": exc_t, "single_t": single_t, "ffi_t": ffi_t, "cells_rec": cells_rec}
        J = e96.run_recall_mps(st_tmp, rec_mps, float(rec_gains), variant="burst_win150", n_les=0)
    else:
        J = e99.step_dynamics_e99_mps(
            pp_t, rec_mps, cells_rec, rec_gains[0], rec_gains[1], fd.steps_of(150.0),
            w_olm_rel=0.0, std_rec=False,
            mossy=exc_t, facilitation=fd.FACILITATION,
            ffi=ffi_t, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=single_t, count_from=fd.steps_of(94.0),
        ).float()

    m = thorny_and_full_metrics(li, J, stored, thorny, cond)
    d_val = e81.separation(W, stored, thorny)
    m["d_measured"] = None if math.isnan(d_val) else round(d_val, 2)
    m["split"] = split
    del rec_mps, W, pp_t, exc_t, single_t, ffi_t
    if dev.type == "mps":
        torch.mps.empty_cache()
    return m


def run_part4_xpool(net_seed, variant, s_set, pairs, dev):
    """Part 4: two_pool_homeo sensitivity on u0.07_R0.8_0.74 for independent pools (w=0) and Morse-Mora -2.5/-1.3 mV."""
    cond, R_val = "u0.07_T0.68", 0.80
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

    if variant == "independent_w0":
        w_at, w_ta, mm_asymm = 0.0, 0.0, False
    elif variant == "morse_mora_asymm":
        w_at, w_ta, mm_asymm = 0.0, e99.W_TA_WATSON, True
    else:
        raise ValueError(variant)

    def run_study(g_t, g_a):
        return step_dynamics_xpool_mps(
            pp_s, rec_st, cells_st, g_t, g_a, n_study_steps,
            w_at=w_at, w_ta=w_ta, mm_asymm=mm_asymm,
            mossy=exc_s, facilitation=fd.FACILITATION,
            ffi=ffi_s, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=single_s,
        ).float()

    g_st_t, g_st_a = e99.calibrate_two_pool_alternating(run_study, thorny, e99.TGT_TH, e99.TGT_ATH, 0.62, 0.54)
    stored = run_study(g_st_t, g_st_a)
    ath_st = round(((stored * (~thorny)[None, :].float()).sum() / stored.sum().clamp_min(1)).item(), 4)
    del rec_st, pp_s, exc_s, single_s, ffi_s
    if dev.type == "mps":
        torch.mps.empty_cache()

    gen_w = torch.Generator().manual_seed(rc.derive("e103P4 W", net_seed, variant))
    W, P, C = e94.build_weights_and_P("0.74", S, stored, gen_w, e96.REC_LTP)
    del S, W0
    pp_pot = e96.potentiate_perforant_plateau(stored, act_s, pp_idx, net_seed, p=e96.PLATEAU_P, f=e96.EVENT_F)
    pp_t = e96.compute_perforant_drive(act_t, pp_idx, pp_pot=pp_pot, pp_ltp=e96.PP_LTP, dev=dev) * pp_scale_vec
    del pp_idx, pp_pot

    mask = thorny.float()[None, :]
    exc_t, single_t = fd.mossy_excitation(mossy, dg_t, bursts_t, s_set["mossy"] * 1.0, mask)
    ffi_t = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t) * mask, s_set["ffi"] * 1.0,
                                      s_set["spread"], thorny)
    cells_rec = fd.make_cells(s_set, theta, thorny, phase="recall")
    rec_mps = mps_accel.MPSRecurrent(W, dev=dev)

    def run_rec(g_t, g_a):
        return step_dynamics_xpool_mps(
            pp_t, rec_mps, cells_rec, g_t, g_a, fd.steps_of(150.0),
            w_at=w_at, w_ta=w_ta, mm_asymm=mm_asymm,
            mossy=exc_t, facilitation=fd.FACILITATION,
            ffi=ffi_t, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=single_t, count_from=fd.steps_of(94.0),
        ).float()

    g_rec_t, g_rec_a = e99.calibrate_two_pool_alternating(run_rec, thorny, e99.TGT_TH, e99.TGT_ATH, 1.5, 1.2)
    J = run_rec(g_rec_t, g_rec_a)
    m = thorny_and_full_metrics(li, J, stored, thorny, cond)
    d_val = e81.separation(W, stored, thorny)
    m.update({
        "net_seed": net_seed, "variant": variant,
        "d_measured": None if math.isnan(d_val) else round(d_val, 2),
        "study_gains": [g_st_t, g_st_a], "recall_gains": [g_rec_t, g_rec_a],
        "athorny_share_study": ath_st,
    })
    del rec_mps, W
    if dev.type == "mps":
        torch.mps.empty_cache()
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--threads", type=int, default=6)
    ap.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    args = ap.parse_args()

    torch.set_num_threads(args.threads)
    dev = mps_accel.get_device()
    print(f"=== E103: Pre-Paper Adversarial Checks (N={N_FULL}, 5 seeds, zero copying, dev={dev}) ===", flush=True)

    s_set = e96.get_base_setting()
    pairs = inp.mst_pairs()
    e102_data = json.loads((RES / "e102_paper1_5seed_N21500.json").read_text())

    if OUT_PATH.is_file():
        out = json.loads(OUT_PATH.read_text())
        print(f"Resuming from existing {OUT_PATH}", flush=True)
    else:
        out = {
            "experiment": "e103_adversarial_checks",
            "protocol_commit": "45a8149",
            "N": N_FULL,
            "zero_copying": True,
            "part1_dg_attribution": {},
            "part2_thorny_and_heldout": {},
            "part3_recorded_r_inh": {},
            "part4_xpool_sensitivity": {},
        }

    # ------------------------------------------------------------------
    # PART 1: DG Attribution Ladder (1A StreamDG on ColumnarInputs, 1B DaleConvergentDG global)
    # ------------------------------------------------------------------
    print("\n--- PART 1: DG Attribution (1A StreamDG on ColumnarInputs, 1B DaleGlobal on ColumnarInputs) ---", flush=True)
    for cond in ["u0.07_T0.68", "u0.19_T0.68"]:
        u_tag = cond.split("_")[0]
        for mode in ["StreamDG_col", "DaleGlobal_col"]:
            for net_seed in args.seeds:
                key = f"{u_tag}_{mode}_s{net_seed}"
                if key in out["part1_dg_attribution"]:
                    print(f"  P1 {key:26s} | skip (cached)", flush=True)
                    continue
                t0 = time.time()
                m = run_part1_arm(cond, 0.80, mode, net_seed, s_set, pairs, dev)
                m["seconds"] = round(time.time() - t0, 1)
                out["part1_dg_attribution"][key] = m
                save_out(out)
                print(f"  P1 {key:26s} | dg_rep={m['dg_rep_ov']:.3f} dg_keep={m['dg_lure_keep']:.3f} "
                      f"phi=({m['phi_repeat']:.3f}/{m['phi_lure']:.3f}/{m['phi_foil']:.3f}) "
                      f"rep={m['exact_copy_overlap']:.3f} keepA={m['keep_ratio_act']:.3f} foil={m['foil_best_overlap']:.3f} [{m['seconds']}s]", flush=True)

    # ------------------------------------------------------------------
    # PART 2: Thorny-only phi/keepA_T + Zero-Refit Held-Out Eval List 0
    # ------------------------------------------------------------------
    print("\n--- PART 2: Thorny-Only phi/keepA_T & Held-Out Eval List 0 (Zero-Refit from E102 Gains) ---", flush=True)
    for net_seed in args.seeds:
        # Build physical network once per seed
        dg = e92.DaleConvergentDG(inp.N_UNITS, 30000, 600, seed=net_seed,
                                  d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)
        mossy = e93.LamellarMossyFibres(30000, N_FULL, in_degree=280, seed=net_seed, n_lam=N_LAM)
        pp_idx = e96.wire_perforant_idx(N_FULL, inp.N_UNITS, net_seed, in_degree=e96.PP_DEGREE)
        # Get thorny, theta, S (depends only on net_seed & s_set, independent of list)
        e92.N_COLS_EC = 2048
        e92.ColumnarInputs.R_VALUE = 0.80
        li_tmp = e92.ColumnarInputs("u0.07_T0.68", "background", net_seed, 0, pairs)
        dg_gain_07, _, _ = e93.calibrate_lamellar_dg_gain(dg, li_tmp.study, N_LAM)
        dr_tmp = dg.drive(li_tmp.study)
        dgs_tmp = e93.lamellar_dg_inhibition(dr_tmp, dg_gain_07, N_LAM, 0)
        b_tmp = e96.drive_burst_mask(dr_tmp, dgs_tmp)
        _, _, _, thorny, theta = fd.study_parts(s_set, N_FULL, mossy, dgs_tmp, net_seed, b_tmp)
        S = fd.recurrent_scale(N_FULL, thorny, fd.WATSON_RATES, net_seed).float()

        li_tmp19 = e92.ColumnarInputs("u0.19_T0.68", "background", net_seed, 0, pairs)
        dg_gain_19, _, _ = e93.calibrate_lamellar_dg_gain(dg, li_tmp19.study, N_LAM)
        dg_gains = {"u0.07_T0.68": dg_gain_07, "u0.19_T0.68": dg_gain_19}

        # 2A: Single-pool DaleConvergentDG (u0.07, u0.19, R=0.80, 0.74) on bg0 & eval0
        for cond in ["u0.07_T0.68", "u0.19_T0.68"]:
            u_tag = cond.split("_")[0]
            ref = e102_data["partA_dg_5seed"][f"{u_tag}_DaleConvergentDG_s{net_seed}"]
            for split in ["background", "eval"]:
                key = f"single_{u_tag}_R0.8_{split}_s{net_seed}"
                if key in out["part2_thorny_and_heldout"]:
                    print(f"  P2 {key:32s} | skip (cached)", flush=True)
                    continue
                t0 = time.time()
                m = eval_frozen_list(dg, dg_gains[cond], mossy, pp_idx, thorny, theta, S,
                                     cond, 0.80, split, net_seed, "single_pool",
                                     ref["study_gain"], ref["recall_gain"], s_set, pairs, dev)
                m["seconds"] = round(time.time() - t0, 1)
                out["part2_thorny_and_heldout"][key] = m
                save_out(out)
                print(f"  P2 {key:32s} | J={m['joined_all']:5.1f} rep={m['exact_copy_overlap']:.3f} "
                      f"keepA={m['keep_ratio_act']:.3f} keepT={m['keep_ratio_act_T']:.3f} "
                      f"phiT=({m['phi_repeat_T']:.3f}/{m['phi_lure_T']:.3f}/{m['phi_foil_T']:.3f}) [{m['seconds']}s]", flush=True)

        # 2B: Two-layer two_pool_homeo (4 corners x 0.74) on bg0 & eval0
        for cond in ["u0.07_T0.68", "u0.19_T0.68"]:
            u_tag = cond.split("_")[0]
            for R_val in [0.80, 0.67]:
                ref = e102_data["partC_four_corner_5seed"][f"{u_tag}_R{R_val}_0.74_s{net_seed}"]
                for split in ["background", "eval"]:
                    key = f"twolay_{u_tag}_R{R_val}_{split}_s{net_seed}"
                    if key in out["part2_thorny_and_heldout"]:
                        print(f"  P2 {key:32s} | skip (cached)", flush=True)
                        continue
                    t0 = time.time()
                    m = eval_frozen_list(dg, dg_gains[cond], mossy, pp_idx, thorny, theta, S,
                                         cond, R_val, split, net_seed, "two_layer",
                                         ref["study_gains"], ref["recall_gains"], s_set, pairs, dev)
                    m["seconds"] = round(time.time() - t0, 1)
                    out["part2_thorny_and_heldout"][key] = m
                    save_out(out)
                    print(f"  P2 {key:32s} | J={m['joined_all']:5.1f} (T:{m['joined_T']:5.1f}/A:{m['joined_A']:4.1f}) "
                          f"rep={m['exact_copy_overlap']:.3f} (T:{m['exact_overlap_T']}/A:{m['exact_overlap_A']}) "
                          f"keepA={m['keep_ratio_act']:.3f} keepT={m['keep_ratio_act_T']:.3f} "
                          f"phiT=({m['phi_repeat_T']:.3f}/{m['phi_lure_T']:.3f}/{m['phi_foil_T']:.3f}) [{m['seconds']}s]", flush=True)
        del dg, mossy, pp_idx, S

    # ------------------------------------------------------------------
    # PART 3: Full recorded r_inh sweep in single_g (0.52, 0.82 both; 1.83 watson)
    # ------------------------------------------------------------------
    print("\n--- PART 3: Recorded r_inh Sweep in single_g (0.52 & 0.82 Morse-Mora; 1.83 Zheng) ---", flush=True)
    p3_specs = [
        ("watson", 0.52), ("sammons", 0.52),
        ("watson", 0.82), ("sammons", 0.82),
        ("watson", 1.83),
    ]
    for rates_name, r_inh in p3_specs:
        for net_seed in args.seeds:
            key = f"{rates_name}_r{r_inh:.2f}_s{net_seed}"
            if key in out["part3_recorded_r_inh"]:
                print(f"  P3 {key:22s} | skip (cached)", flush=True)
                continue
            t0 = time.time()
            st = e102.build_two_layer_e102("u0.07_T0.68", 0.80, rates_name, "0.74",
                                           "single_g", r_inh, net_seed, s_set, pairs, dev)
            d_val = e81.separation(st["W"], st["stored"], st["thorny"])
            d_val = None if math.isnan(d_val) else round(d_val, 2)
            rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
            g_rec, J = e99.calibrate_and_run_recall_e99(st, rec_mps, "single_g", r_inh, 0.0, "burst_win150")
            m = thorny_and_full_metrics(st["li"], J, st["stored"], st["thorny"], "u0.07_T0.68")
            m.update({
                "net_seed": net_seed, "rates": rates_name, "r_inh": r_inh, "mode": "single_g",
                "d_measured": d_val, "study_gains": list(st["study_gains"]),
                "recall_gains": list(g_rec), "athorny_share_study": st["athorny_share_study"],
                "seconds": round(time.time() - t0, 1),
            })
            out["part3_recorded_r_inh"][key] = m
            save_out(out)
            print(f"  P3 {key:22s} | ath_st={m['athorny_share_study']:.3f} ath_rec={m['athorny_share']:.3f} "
                  f"rep={m['exact_copy_overlap']:.3f} keepA={m['keep_ratio_act']:.3f} keepT={m['keep_ratio_act_T']:.3f} "
                  f"foil={m['foil_best_overlap']:.3f} d'={d_val} [{m['seconds']}s]", flush=True)
            del rec_mps, st
            if dev.type == "mps":
                torch.mps.empty_cache()

    # ------------------------------------------------------------------
    # PART 4: Cross-pool inhibition sensitivity in two_pool_homeo (u0.07_R0.8_0.74)
    # ------------------------------------------------------------------
    print("\n--- PART 4: Cross-Pool Inhibition Sensitivity (independent_w0 & morse_mora_asymm) ---", flush=True)
    for variant in ["independent_w0", "morse_mora_asymm"]:
        for net_seed in args.seeds:
            key = f"{variant}_s{net_seed}"
            if key in out["part4_xpool_sensitivity"]:
                print(f"  P4 {key:24s} | skip (cached)", flush=True)
                continue
            t0 = time.time()
            m = run_part4_xpool(net_seed, variant, s_set, pairs, dev)
            m["seconds"] = round(time.time() - t0, 1)
            out["part4_xpool_sensitivity"][key] = m
            save_out(out)
            print(f"  P4 {key:24s} | T={m['joined_T']:5.1f} A={m['joined_A']:4.1f} ath={m['athorny_share']:.3f} "
                  f"rep={m['exact_copy_overlap']:.3f} (T:{m['exact_overlap_T']}/A:{m['exact_overlap_A']}) "
                  f"keepA={m['keep_ratio_act']:.3f} keepT={m['keep_ratio_act_T']:.3f} foil={m['foil_best_overlap']:.3f} d'={m['d_measured']} [{m['seconds']}s]", flush=True)

    print(f"\nE103 COMPLETE -> {OUT_PATH}", flush=True)


if __name__ == "__main__":
    main()
