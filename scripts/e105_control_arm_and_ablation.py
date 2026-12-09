"""E105 (docs/e105_protocol.md, pre-registered commit d656033):
Pre-paper blockers 1 & 2 across 5 independent seeds (0..4) x u in {0.07, 0.19}
on zero-copying N=21,500 networks (R=0.80, drive_win150):
  Part 1:  Saved 5-seed ablate_athorny (tgt=364 & 430, bg0 + eval0) + independent_w0 (u0.19 + eval0) under 0.74
  Part 2A: Complete DG ladder (StreamDG_col_600, DaleRandom40_col, Dale4x10_global_col) under control arm
  Part 2B: Sparsity & inhibitory-insulation controls under control arm
           (single_pool_430, single_pool_364, ablate_athorny_364, and E102 two_layer thorny keepT, bg0 + eval0)

    python -I scripts/e105_control_arm_and_ablation.py --threads 6
"""
import argparse
import json
import math
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e99_watson_segregated as e99    # noqa: E402
import e102_paper1_5seed as e102       # noqa: E402
import e103_adversarial_checks as e103 # noqa: E402
import e104_controls as e104           # noqa: E402

torch, fd, inp, rc = e99.torch, e99.fd, e99.inp, e99.rc
mps_accel = e99.mps_accel
e96, e94, e93, e92, e81 = e99.e96, e99.e94, e99.e93, e99.e92, e99.e81
RES = e99.RES
N_FULL = e99.N_FULL
N_LAM = e99.N_LAM

OUT_PATH = RES / "e105_control_arm_and_ablation_N21500.json"


def save_out(out):
    OUT_PATH.write_text(json.dumps(out, indent=1))


def eval_ablate_or_single_eval0(dg, dg_gain, mossy, pp_idx, thorny, theta, S,
                                cond, arm, net_seed, mode, st_gain, rec_gain,
                                s_set, pairs, dev):
    """Zero-refit held-out eval list 0 evaluation for ablate_athorny or single_pool."""
    e92.N_COLS_EC = 2048
    e92.ColumnarInputs.R_VALUE = 0.80
    li = e92.ColumnarInputs(cond, "eval", net_seed, 0, pairs)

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
    pp_s = e96.compute_perforant_drive(act_s, pp_idx, pp_pot=None, dev=dev) * f_st["pp"]
    cells_st = fd.make_cells(s_set, theta, thorny, phase="study")
    n_study_steps = fd.steps_of(fd.STUDY_WINDOW_MS)
    rec_st = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)

    if mode == "ablate_ath":
        stored = e99.step_dynamics_e99_mps(
            pp_s, rec_st, cells_st, st_gain, st_gain, n_study_steps,
            w_olm_rel=0.0, std_rec=False,
            mossy=exc_s, facilitation=fd.FACILITATION,
            ffi=ffi_s, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=single_s, ablate_athorny=True,
        ).float()
    else:
        fire_st = fd.Fire(gain=float(st_gain), cells=cells_st)
        _, _, _, joined = mps_accel.step_dynamics_mps(
            fd.State(torch.zeros_like(pp_s)), pp_s, rec_st, fire_st, n_study_steps,
            mossy=exc_s, facilitation=fd.FACILITATION,
            ffi=ffi_s, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=single_s,
        )
        stored = joined.float()

    del rec_st, pp_s, exc_s, single_s, ffi_s, W0
    if dev.type == "mps":
        torch.mps.empty_cache()

    gen_w = torch.Generator().manual_seed(rc.derive("e105eval W", net_seed, mode, cond, arm))
    W, _, _ = e94.build_weights_and_P(arm, S, stored, gen_w, e96.REC_LTP)
    pp_pot = e96.potentiate_perforant_plateau(stored, act_s, pp_idx, net_seed, p=e96.PLATEAU_P, f=e96.EVENT_F)
    pp_t = e96.compute_perforant_drive(act_t, pp_idx, pp_pot=pp_pot, pp_ltp=e96.PP_LTP, dev=dev)
    del pp_pot

    exc_t, single_t = fd.mossy_excitation(mossy, dg_t, bursts_t, s_set["mossy"] * 1.0, mask)
    ffi_t = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t) * mask, s_set["ffi"] * 1.0,
                                      s_set["spread"], thorny)
    cells_rec = fd.make_cells(s_set, theta, thorny, phase="recall")
    rec_mps = mps_accel.MPSRecurrent(W, dev=dev)

    if mode == "ablate_ath":
        J = e99.step_dynamics_e99_mps(
            pp_t, rec_mps, cells_rec, rec_gain, rec_gain, fd.steps_of(150.0),
            w_olm_rel=0.0, std_rec=False,
            mossy=exc_t, facilitation=fd.FACILITATION,
            ffi=ffi_t, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=single_t, count_from=fd.steps_of(94.0), ablate_athorny=True,
        ).float()
    else:
        cells_rec.inh_scale = torch.where(thorny, torch.tensor(1.0), torch.tensor(float(fd.ATHORNY_INHIBITION)))
        st_tmp = {"N": N_FULL, "pp_t": pp_t, "exc_t": exc_t, "single_t": single_t, "ffi_t": ffi_t, "cells_rec": cells_rec}
        J = e96.run_recall_mps(st_tmp, rec_mps, float(rec_gain), variant="burst_win150", n_les=0)

    m = e103.thorny_and_full_metrics(li, J, stored, thorny, cond)
    d_val = e81.separation(W, stored, thorny)
    m.update({
        "net_seed": net_seed, "cond": cond, "arm": arm, "mode": mode, "split": "eval",
        "d_measured": None if math.isnan(d_val) else round(d_val, 2),
        "study_gain": st_gain, "recall_gain": rec_gain,
    })
    del rec_mps, W, pp_t, exc_t, single_t, ffi_t
    if dev.type == "mps":
        torch.mps.empty_cache()
    return m


def run_lamellar_arm(cond, arm, mode, target_k, net_seed, s_set, pairs, dev):
    """Run lamellar DaleConvergentDG + CA3 under mode in {'ablate_ath', 'single_pool'} for bg0 + eval0."""
    e92.N_COLS_EC = 2048
    e92.ColumnarInputs.R_VALUE = 0.80
    li_bg = e92.ColumnarInputs(cond, "background", net_seed, 0, pairs)

    dg = e92.DaleConvergentDG(inp.N_UNITS, 30000, 600, seed=net_seed,
                              d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)
    dg_gain, _, _ = e93.calibrate_lamellar_dg_gain(dg, li_bg.study, N_LAM)
    dr_s = dg.drive(li_bg.study)
    dr_t = dg.drive(li_bg.test)
    dg_s = e93.lamellar_dg_inhibition(dr_s, dg_gain, N_LAM, 0)
    dg_t = e93.lamellar_dg_inhibition(dr_t, dg_gain, N_LAM, 0)
    bursts_s = e96.drive_burst_mask(dr_s, dg_s)
    bursts_t = e96.drive_burst_mask(dr_t, dg_t)

    mossy = e93.LamellarMossyFibres(30000, N_FULL, in_degree=280, seed=net_seed, n_lam=N_LAM)
    pp_idx = e96.wire_perforant_idx(N_FULL, inp.N_UNITS, net_seed, in_degree=e96.PP_DEGREE)
    exc_s, single_s, ffi_s, thorny, theta = fd.study_parts(s_set, N_FULL, mossy, dg_s, net_seed, bursts_s)
    S = fd.recurrent_scale(N_FULL, thorny, fd.WATSON_RATES, net_seed).float()
    W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)

    act_s = (li_bg.study > 0)
    act_t = (li_bg.test > 0)
    f_st = fd.ach_at(s_set, "study")
    pp_s = e96.compute_perforant_drive(act_s, pp_idx, pp_pot=None, dev=dev) * f_st["pp"]
    cells_st = fd.make_cells(s_set, theta, thorny, phase="study")
    n_study_steps = fd.steps_of(fd.STUDY_WINDOW_MS)
    rec_st = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)

    if mode == "ablate_ath":
        def run_study(g):
            return e99.step_dynamics_e99_mps(
                pp_s, rec_st, cells_st, g, g, n_study_steps,
                w_olm_rel=0.0, std_rec=False,
                mossy=exc_s, facilitation=fd.FACILITATION,
                ffi=ffi_s, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
                mossy_single=single_s, ablate_athorny=True,
            ).float()
        study_gain = e99.bisect_1d(lambda g: run_study(g).sum(1).mean().item(), target_k, 0.35, 1.5, steps=15, tol=2.0)
        stored = run_study(study_gain)
    else:
        def run_study(g):
            fire_st = fd.Fire(gain=g, cells=cells_st)
            _, _, _, joined = mps_accel.step_dynamics_mps(
                fd.State(torch.zeros_like(pp_s)), pp_s, rec_st, fire_st, n_study_steps,
                mossy=exc_s, facilitation=fd.FACILITATION,
                ffi=ffi_s, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
                mossy_single=single_s,
            )
            return joined.float()
        study_gain = e99.bisect_1d(lambda g: run_study(g).sum(1).mean().item(), target_k, 0.35, 1.5, steps=15, tol=2.0)
        stored = run_study(study_gain)

    del rec_st, pp_s, exc_s, single_s, ffi_s, W0
    if dev.type == "mps":
        torch.mps.empty_cache()

    gen_w = torch.Generator().manual_seed(rc.derive("e105 W", net_seed, mode, cond, arm, target_k))
    W, _, _ = e94.build_weights_and_P(arm, S, stored, gen_w, e96.REC_LTP)
    pp_pot = e96.potentiate_perforant_plateau(stored, act_s, pp_idx, net_seed, p=e96.PLATEAU_P, f=e96.EVENT_F)
    pp_t = e96.compute_perforant_drive(act_t, pp_idx, pp_pot=pp_pot, pp_ltp=e96.PP_LTP, dev=dev)
    del pp_pot

    mask = thorny.float()[None, :]
    exc_t, single_t = fd.mossy_excitation(mossy, dg_t, bursts_t, s_set["mossy"] * 1.0, mask)
    ffi_t = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t) * mask, s_set["ffi"] * 1.0,
                                      s_set["spread"], thorny)
    cells_rec = fd.make_cells(s_set, theta, thorny, phase="recall")
    rec_mps = mps_accel.MPSRecurrent(W, dev=dev)

    if mode == "ablate_ath":
        def run_rec(g):
            return e99.step_dynamics_e99_mps(
                pp_t, rec_mps, cells_rec, g, g, fd.steps_of(150.0),
                w_olm_rel=0.0, std_rec=False,
                mossy=exc_t, facilitation=fd.FACILITATION,
                ffi=ffi_t, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
                mossy_single=single_t, count_from=fd.steps_of(94.0), ablate_athorny=True,
            ).float()
        recall_gain = e99.bisect_1d(lambda g: run_rec(g).sum(1).mean().item(), target_k, 0.8, 4.0, steps=15, tol=2.0)
        J = run_rec(recall_gain)
    else:
        cells_rec.inh_scale = torch.where(thorny, torch.tensor(1.0), torch.tensor(float(fd.ATHORNY_INHIBITION)))
        st_tmp = {"N": N_FULL, "pp_t": pp_t, "exc_t": exc_t, "single_t": single_t, "ffi_t": ffi_t, "cells_rec": cells_rec}
        recall_gain = e104.bisect_recall_gain_target(st_tmp, rec_mps, target_k=target_k, variant="burst_win150")
        J = e96.run_recall_mps(st_tmp, rec_mps, recall_gain, variant="burst_win150", n_les=0)

    m_bg = e103.thorny_and_full_metrics(li_bg, J, stored, thorny, cond)
    d_val = e81.separation(W, stored, thorny)
    m_bg.update({
        "net_seed": net_seed, "cond": cond, "arm": arm, "mode": mode, "target_k": target_k, "split": "background",
        "d_measured": None if math.isnan(d_val) else round(d_val, 2),
        "dg_gain": dg_gain, "study_gain": study_gain, "recall_gain": recall_gain,
    })
    del rec_mps, W, pp_t, exc_t, single_t, ffi_t
    if dev.type == "mps":
        torch.mps.empty_cache()

    m_ev = eval_ablate_or_single_eval0(
        dg, dg_gain, mossy, pp_idx, thorny, theta, S,
        cond, arm, net_seed, mode, study_gain, recall_gain, s_set, pairs, dev,
    )
    m_ev["target_k"] = target_k
    del dg, mossy, pp_idx, S
    return m_bg, m_ev


def run_independent_w0_with_eval(cond, net_seed, s_set, pairs, dev, saved_gains=None):
    """Run independent_w0 (w_AT=w_TA=0.0, two_pool_homeo, 0.74) on bg0 + held-out eval0."""
    e92.N_COLS_EC = 2048
    e92.ColumnarInputs.R_VALUE = 0.80
    li_bg = e92.ColumnarInputs(cond, "background", net_seed, 0, pairs)

    dg = e92.DaleConvergentDG(inp.N_UNITS, 30000, 600, seed=net_seed,
                              d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)
    dg_gain, _, _ = e93.calibrate_lamellar_dg_gain(dg, li_bg.study, N_LAM)
    dr_s = dg.drive(li_bg.study)
    dr_t = dg.drive(li_bg.test)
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
    act_s = (li_bg.study > 0)
    act_t = (li_bg.test > 0)
    f_st = fd.ach_at(s_set, "study")
    pp_s = e96.compute_perforant_drive(act_s, pp_idx, pp_pot=None, dev=dev) * f_st["pp"] * pp_scale_vec
    cells_st = fd.make_cells(s_set, theta, thorny, phase="study")
    n_study_steps = fd.steps_of(fd.STUDY_WINDOW_MS)
    rec_st = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)

    def run_study(g_t, g_a):
        return e103.step_dynamics_xpool_mps(
            pp_s, rec_st, cells_st, g_t, g_a, n_study_steps,
            w_at=0.0, w_ta=0.0, mm_asymm=False,
            mossy=exc_s, facilitation=fd.FACILITATION,
            ffi=ffi_s, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=single_s,
        ).float()

    if saved_gains is None:
        g_st_t, g_st_a = e99.calibrate_two_pool_alternating(run_study, thorny, e99.TGT_TH, e99.TGT_ATH, 0.72, 0.75)
    else:
        g_st_t, g_st_a = saved_gains["study_gains"]
    stored = run_study(g_st_t, g_st_a)
    del rec_st, pp_s, exc_s, single_s, ffi_s, W0
    if dev.type == "mps":
        torch.mps.empty_cache()

    gen_w = torch.Generator().manual_seed(rc.derive("e105ind W", net_seed, cond))
    W, _, _ = e94.build_weights_and_P("0.74", S, stored, gen_w, e96.REC_LTP)
    pp_pot = e96.potentiate_perforant_plateau(stored, act_s, pp_idx, net_seed, p=e96.PLATEAU_P, f=e96.EVENT_F)
    pp_t = e96.compute_perforant_drive(act_t, pp_idx, pp_pot=pp_pot, pp_ltp=e96.PP_LTP, dev=dev) * pp_scale_vec
    del pp_pot

    mask = thorny.float()[None, :]
    exc_t, single_t = fd.mossy_excitation(mossy, dg_t, bursts_t, s_set["mossy"] * 1.0, mask)
    ffi_t = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t) * mask, s_set["ffi"] * 1.0,
                                      s_set["spread"], thorny)
    cells_rec = fd.make_cells(s_set, theta, thorny, phase="recall")
    rec_mps = mps_accel.MPSRecurrent(W, dev=dev)

    def run_rec(g_t, g_a):
        return e103.step_dynamics_xpool_mps(
            pp_t, rec_mps, cells_rec, g_t, g_a, fd.steps_of(150.0),
            w_at=0.0, w_ta=0.0, mm_asymm=False,
            mossy=exc_t, facilitation=fd.FACILITATION,
            ffi=ffi_t, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=single_t, count_from=fd.steps_of(94.0),
        ).float()

    if saved_gains is None:
        g_rec_t, g_rec_a = e99.calibrate_two_pool_alternating(run_rec, thorny, e99.TGT_TH, e99.TGT_ATH, 1.9, 6.0)
    else:
        g_rec_t, g_rec_a = saved_gains["recall_gains"]
    J_bg = run_rec(g_rec_t, g_rec_a)
    m_bg = e103.thorny_and_full_metrics(li_bg, J_bg, stored, thorny, cond)
    d_val = e81.separation(W, stored, thorny)
    m_bg.update({
        "net_seed": net_seed, "cond": cond, "arm": "0.74", "variant": "independent_w0", "split": "background",
        "d_measured": None if math.isnan(d_val) else round(d_val, 2),
        "study_gains": [g_st_t, g_st_a], "recall_gains": [g_rec_t, g_rec_a],
    })
    del rec_mps, W, pp_t, exc_t, single_t, ffi_t
    if dev.type == "mps":
        torch.mps.empty_cache()

    # Zero-refit held-out eval list 0
    li_ev = e92.ColumnarInputs(cond, "eval", net_seed, 0, pairs)
    dr_s = dg.drive(li_ev.study); dr_t = dg.drive(li_ev.test)
    dg_s = e93.lamellar_dg_inhibition(dr_s, dg_gain, N_LAM, 0)
    dg_t = e93.lamellar_dg_inhibition(dr_t, dg_gain, N_LAM, 0)
    bs = e96.drive_burst_mask(dr_s, dg_s); bt = e96.drive_burst_mask(dr_t, dg_t)
    exc_s, single_s = fd.mossy_excitation(mossy, dg_s, bs, s_set["mossy"] * f_st["mossy"], mask)
    ffi_s = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_s) * mask, s_set["ffi"] * f_st["ffi"], s_set["spread"], thorny)
    W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)
    pp_s = e96.compute_perforant_drive(li_ev.study > 0, pp_idx, pp_pot=None, dev=dev) * f_st["pp"] * pp_scale_vec
    rec_st = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)
    st_ev = e103.step_dynamics_xpool_mps(
        pp_s, rec_st, cells_st, g_st_t, g_st_a, n_study_steps,
        w_at=0.0, w_ta=0.0, mm_asymm=False,
        mossy=exc_s, facilitation=fd.FACILITATION, ffi=ffi_s, ffi_from=fd.steps_of(fd.FFI_DELAY_MS), mossy_single=single_s,
    ).float()
    del rec_st, pp_s, exc_s, single_s, ffi_s, W0
    if dev.type == "mps":
        torch.mps.empty_cache()
    gen_we = torch.Generator().manual_seed(rc.derive("e105ind_ev W", net_seed, cond))
    W_ev, _, _ = e94.build_weights_and_P("0.74", S, st_ev, gen_we, e96.REC_LTP)
    pp_pot = e96.potentiate_perforant_plateau(st_ev, li_ev.study > 0, pp_idx, net_seed, p=e96.PLATEAU_P, f=e96.EVENT_F)
    pp_t = e96.compute_perforant_drive(li_ev.test > 0, pp_idx, pp_pot=pp_pot, pp_ltp=e96.PP_LTP, dev=dev) * pp_scale_vec
    del pp_pot
    exc_t, single_t = fd.mossy_excitation(mossy, dg_t, bt, s_set["mossy"] * 1.0, mask)
    ffi_t = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t) * mask, s_set["ffi"] * 1.0, s_set["spread"], thorny)
    rec_mps = mps_accel.MPSRecurrent(W_ev, dev=dev)
    J_ev = e103.step_dynamics_xpool_mps(
        pp_t, rec_mps, cells_rec, g_rec_t, g_rec_a, fd.steps_of(150.0),
        w_at=0.0, w_ta=0.0, mm_asymm=False,
        mossy=exc_t, facilitation=fd.FACILITATION, ffi=ffi_t, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
        mossy_single=single_t, count_from=fd.steps_of(94.0),
    ).float()
    m_ev = e103.thorny_and_full_metrics(li_ev, J_ev, st_ev, thorny, cond)
    d_ev = e81.separation(W_ev, st_ev, thorny)
    m_ev.update({
        "net_seed": net_seed, "cond": cond, "arm": "0.74", "variant": "independent_w0", "split": "eval",
        "d_measured": None if math.isnan(d_ev) else round(d_ev, 2),
        "study_gains": [g_st_t, g_st_a], "recall_gains": [g_rec_t, g_rec_a],
    })
    del rec_mps, W_ev, pp_t, exc_t, single_t, ffi_t, dg, mossy, pp_idx, S
    if dev.type == "mps":
        torch.mps.empty_cache()
    return m_bg, m_ev


def run_control_dg_step(cond, dg_kind, net_seed, s_set, pairs, dev):
    """Part 2A: Complete global DG ladder under the control arm (p=0.30, f=0.0785), strict 600 GCs."""
    e92.N_COLS_EC = 2048
    e92.ColumnarInputs.R_VALUE = 0.80
    li = e92.ColumnarInputs(cond, "background", net_seed, 0, pairs)

    if dg_kind == "StreamDG_col_600":
        dg = rc.StreamDG(inp.N_UNITS, 30000, 600, seed=net_seed)
    elif dg_kind == "DaleRandom40_col":
        dg = e104.DaleRandom40DG(inp.N_UNITS, 30000, deg=40, log_sd=1.0, seed=net_seed)
    elif dg_kind == "Dale4x10_global_col":
        dg = e92.DaleConvergentDG(inp.N_UNITS, 30000, 600, seed=net_seed,
                                  d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)
    else:
        raise ValueError(dg_kind)

    dr_s = dg.drive(li.study)
    dr_t = dg.drive(li.test)
    dg_gain = e104.calibrate_global_dg_gain_log(dr_s, target=600.0)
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

    def run_study(g):
        fire_st = fd.Fire(gain=g, cells=cells_st)
        _, _, _, joined = mps_accel.step_dynamics_mps(
            fd.State(torch.zeros_like(pp_s)), pp_s, rec_st, fire_st, n_study_steps,
            mossy=exc_s, facilitation=fd.FACILITATION,
            ffi=ffi_s, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=single_s,
        )
        return joined.float()

    target_k = round(0.02 * N_FULL)
    study_gain = e99.bisect_1d(lambda g: run_study(g).sum(1).mean().item(), target_k, 0.35, 1.5, steps=15, tol=2.0)
    stored = run_study(study_gain)
    del rec_st, pp_s, exc_s, single_s, ffi_s
    if dev.type == "mps":
        torch.mps.empty_cache()

    gen_w = torch.Generator().manual_seed(rc.derive("e105P2A W", net_seed, dg_kind, cond))
    W, _, _ = e94.build_weights_and_P("control", S, stored, gen_w, e96.REC_LTP)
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

    st = {"N": N_FULL, "stored": stored, "thorny": thorny, "pp_t": pp_t, "exc_t": exc_t, "single_t": single_t, "ffi_t": ffi_t, "cells_rec": cells_rec}
    d_val = e81.separation(W, stored, thorny)
    rec_mps = mps_accel.MPSRecurrent(W, dev=dev)
    g_rec, _ = e96.bisect_recall_gain(st, rec_mps, variant="burst_win150")
    J = e96.run_recall_mps(st, rec_mps, g_rec, variant="burst_win150", n_les=0)
    m = e103.thorny_and_full_metrics(li, J, stored, thorny, cond)
    m.update(dg_m)
    m.update({
        "net_seed": net_seed, "mode": dg_kind, "cond": cond, "R": 0.80, "arm": "control",
        "d_measured": None if math.isnan(d_val) else round(d_val, 2),
        "dg_gain": dg_gain, "study_gain": study_gain, "recall_gain": g_rec,
    })
    del rec_mps, st, W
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
    print(f"=== E105: Saved 5-Seed Ablation (0.74) & Full Control-Arm Checks (N={N_FULL}, dev={dev}) ===", flush=True)

    s_set = e96.get_base_setting()
    pairs = inp.mst_pairs()
    e102_data = json.loads((RES / "e102_paper1_5seed_N21500.json").read_text())
    e103_data = json.loads((RES / "e103_adversarial_checks_N21500.json").read_text())

    if OUT_PATH.is_file():
        out = json.loads(OUT_PATH.read_text())
        print(f"Resuming from existing {OUT_PATH}", flush=True)
    else:
        out = {
            "experiment": "e105_control_arm_and_ablation",
            "protocol_commit": "d656033",
            "N": N_FULL,
            "zero_copying": True,
            "part1_ablate_074": {},
            "part1_indep_w0_074": {},
            "part2a_control_dg_ladder": {},
            "part2b_control_insulation": {},
        }

    # ------------------------------------------------------------------
    # PART 1: Saved 5-seed ablate_athorny (tgt 364 & 430) + independent_w0 (0.74)
    # ------------------------------------------------------------------
    print("\n--- PART 1A: Saved 5-Seed ablate_athorny under 0.74 (tgt 364 & 430, bg0 + eval0) ---", flush=True)
    for cond in ["u0.07_T0.68", "u0.19_T0.68"]:
        u_tag = cond.split("_")[0]
        for tgt in [364, 430]:
            for net_seed in args.seeds:
                k_bg = f"{u_tag}_ablate{tgt}_bg_s{net_seed}"
                k_ev = f"{u_tag}_ablate{tgt}_eval_s{net_seed}"
                if k_bg in out["part1_ablate_074"] and k_ev in out["part1_ablate_074"]:
                    print(f"  P1A {k_bg:24s} | skip (cached)", flush=True)
                    continue
                t0 = time.time()
                m_bg, m_ev = run_lamellar_arm(cond, "0.74", "ablate_ath", tgt, net_seed, s_set, pairs, dev)
                dt_s = round(time.time() - t0, 1)
                m_bg["seconds"] = dt_s; m_ev["seconds"] = dt_s
                out["part1_ablate_074"][k_bg] = m_bg
                out["part1_ablate_074"][k_ev] = m_ev
                save_out(out)
                print(f"  P1A {k_bg:24s} | J={m_bg['joined_all']:5.1f} rep={m_bg['exact_copy_overlap']:.3f} "
                      f"phiT=({m_bg['phi_repeat_T']:.3f}/{m_bg['phi_lure_T']:.3f}/{m_bg['phi_foil_T']:.3f}) "
                      f"keepT={m_bg['keep_ratio_act_T']:.3f} (eval={m_ev['keep_ratio_act_T']:.3f}) foil={m_bg['foil_best_overlap']:.3f} [{dt_s}s]", flush=True)

    print("\n--- PART 1B: independent_w0 (0.74) at u0.07 (eval0) & u0.19 (bg0 + eval0) ---", flush=True)
    for cond in ["u0.07_T0.68", "u0.19_T0.68"]:
        u_tag = cond.split("_")[0]
        for net_seed in args.seeds:
            k_bg = f"{u_tag}_indepw0_bg_s{net_seed}"
            k_ev = f"{u_tag}_indepw0_eval_s{net_seed}"
            if k_bg in out["part1_indep_w0_074"] and k_ev in out["part1_indep_w0_074"]:
                print(f"  P1B {k_bg:24s} | skip (cached)", flush=True)
                continue
            t0 = time.time()
            saved_g = None
            if u_tag == "u0.07":
                ref = e103_data["part4_xpool_sensitivity"][f"independent_w0_s{net_seed}"]
                saved_g = {"study_gains": ref["study_gains"], "recall_gains": ref["recall_gains"]}
            m_bg, m_ev = run_independent_w0_with_eval(cond, net_seed, s_set, pairs, dev, saved_gains=saved_g)
            dt_s = round(time.time() - t0, 1)
            m_bg["seconds"] = dt_s; m_ev["seconds"] = dt_s
            out["part1_indep_w0_074"][k_bg] = m_bg
            out["part1_indep_w0_074"][k_ev] = m_ev
            save_out(out)
            print(f"  P1B {k_bg:24s} | T={m_bg['joined_T']:5.1f} A={m_bg['joined_A']:4.1f} rep={m_bg['exact_copy_overlap']:.3f} "
                  f"(T:{m_bg['exact_overlap_T']}/A:{m_bg['exact_overlap_A']}) keepT={m_bg['keep_ratio_act_T']:.3f} (eval={m_ev['keep_ratio_act_T']:.3f}) [{dt_s}s]", flush=True)

    # ------------------------------------------------------------------
    # PART 2A: Complete DG ladder under CONTROL arm (strict 600 GCs)
    # ------------------------------------------------------------------
    print("\n--- PART 2A: Complete DG Attribution Ladder under CONTROL Arm (600 GCs) ---", flush=True)
    for cond in ["u0.07_T0.68", "u0.19_T0.68"]:
        u_tag = cond.split("_")[0]
        for dg_kind in ["StreamDG_col_600", "DaleRandom40_col", "Dale4x10_global_col"]:
            for net_seed in args.seeds:
                key = f"{u_tag}_{dg_kind}_ctrl_s{net_seed}"
                if key in out["part2a_control_dg_ladder"]:
                    print(f"  P2A {key:32s} | skip (cached)", flush=True)
                    continue
                t0 = time.time()
                m = run_control_dg_step(cond, dg_kind, net_seed, s_set, pairs, dev)
                m["seconds"] = round(time.time() - t0, 1)
                out["part2a_control_dg_ladder"][key] = m
                save_out(out)
                print(f"  P2A {key:32s} | gc={m['dg_active_study']:5.1f} rep={m['exact_copy_overlap']:.3f} "
                      f"phi=({m['phi_repeat']:.3f}/{m['phi_lure']:.3f}/{m['phi_foil']:.3f}) "
                      f"keepA={m['keep_ratio_act']:.3f} foil={m['foil_best_overlap']:.3f} d'={m['d_measured']} [{m['seconds']}s]", flush=True)

    # ------------------------------------------------------------------
    # PART 2B: Sparsity & inhibitory insulation under CONTROL arm (bg0 + eval0)
    # ------------------------------------------------------------------
    print("\n--- PART 2B: Sparsity & Inhibitory Insulation under CONTROL Arm (bg0 + eval0) ---", flush=True)
    for cond in ["u0.07_T0.68", "u0.19_T0.68"]:
        u_tag = cond.split("_")[0]
        for mode, tgt, mtag in [("single_pool", 430, "single430"), ("single_pool", 364, "single364"), ("ablate_ath", 364, "ablate364")]:
            for net_seed in args.seeds:
                k_bg = f"{u_tag}_{mtag}_ctrl_bg_s{net_seed}"
                k_ev = f"{u_tag}_{mtag}_ctrl_eval_s{net_seed}"
                if k_bg in out["part2b_control_insulation"] and k_ev in out["part2b_control_insulation"]:
                    print(f"  P2B {k_bg:30s} | skip (cached)", flush=True)
                    continue
                t0 = time.time()
                m_bg, m_ev = run_lamellar_arm(cond, "control", mode, tgt, net_seed, s_set, pairs, dev)
                dt_s = round(time.time() - t0, 1)
                m_bg["seconds"] = dt_s; m_ev["seconds"] = dt_s
                out["part2b_control_insulation"][k_bg] = m_bg
                out["part2b_control_insulation"][k_ev] = m_ev
                save_out(out)
                print(f"  P2B {k_bg:30s} | J={m_bg['joined_all']:5.1f} rep={m_bg['exact_copy_overlap']:.3f} "
                      f"phiT=({m_bg['phi_repeat_T']:.3f}/{m_bg['phi_lure_T']:.3f}/{m_bg['phi_foil_T']:.3f}) "
                      f"keepT={m_bg['keep_ratio_act_T']:.3f} (eval={m_ev['keep_ratio_act_T']:.3f}) foil={m_bg['foil_best_overlap']:.3f} [{dt_s}s]", flush=True)

        # Also evaluate E102 two_layer control thorny-only keepT on bg0 & eval0 (zero refit!)
        for net_seed in args.seeds:
            k_bg = f"{u_tag}_twolay_ctrl_bg_s{net_seed}"
            k_ev = f"{u_tag}_twolay_ctrl_eval_s{net_seed}"
            if k_bg in out["part2b_control_insulation"] and k_ev in out["part2b_control_insulation"]:
                print(f"  P2B {k_bg:30s} | skip (cached)", flush=True)
                continue
            t0 = time.time()
            ref = e102_data["partC_four_corner_5seed"][f"{u_tag}_R0.8_control_s{net_seed}"]
            dg = e92.DaleConvergentDG(inp.N_UNITS, 30000, 600, seed=net_seed,
                                      d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)
            mossy = e93.LamellarMossyFibres(30000, N_FULL, in_degree=280, seed=net_seed, n_lam=N_LAM)
            pp_idx = e96.wire_perforant_idx(N_FULL, inp.N_UNITS, net_seed, in_degree=e96.PP_DEGREE)
            e92.N_COLS_EC = 2048; e92.ColumnarInputs.R_VALUE = 0.80
            li_bg = e92.ColumnarInputs(cond, "background", net_seed, 0, pairs)
            dg_gain, _, _ = e93.calibrate_lamellar_dg_gain(dg, li_bg.study, N_LAM)
            dr_tmp = dg.drive(li_bg.study)
            dgs_tmp = e93.lamellar_dg_inhibition(dr_tmp, dg_gain, N_LAM, 0)
            b_tmp = e96.drive_burst_mask(dr_tmp, dgs_tmp)
            _, _, _, thorny, theta = fd.study_parts(s_set, N_FULL, mossy, dgs_tmp, net_seed, b_tmp)
            S = fd.recurrent_scale(N_FULL, thorny, fd.WATSON_RATES, net_seed).float()

            res_pair = {}
            for split in ["background", "eval"]:
                li = e92.ColumnarInputs(cond, split, net_seed, 0, pairs)
                dr_s = dg.drive(li.study); dr_t = dg.drive(li.test)
                dg_s = e93.lamellar_dg_inhibition(dr_s, dg_gain, N_LAM, 0)
                dg_t = e93.lamellar_dg_inhibition(dr_t, dg_gain, N_LAM, 0)
                bs = e96.drive_burst_mask(dr_s, dg_s); bt = e96.drive_burst_mask(dr_t, dg_t)
                mask = thorny.float()[None, :]
                f_st = fd.ach_at(s_set, "study")
                exc_s, single_s = fd.mossy_excitation(mossy, dg_s, bs, s_set["mossy"] * f_st["mossy"], mask)
                ffi_s = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_s) * mask, s_set["ffi"] * f_st["ffi"], s_set["spread"], thorny)
                W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)
                pp_scale_vec = torch.where(thorny, torch.tensor(1.0), torch.tensor(e99.PP_ATH_CUI))[None, :]
                pp_s = e96.compute_perforant_drive(li.study > 0, pp_idx, pp_pot=None, dev=dev) * f_st["pp"] * pp_scale_vec
                cells_st = fd.make_cells(s_set, theta, thorny, phase="study")
                rec_st = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)
                stored = e99.step_dynamics_e99_mps(
                    pp_s, rec_st, cells_st, ref["study_gains"][0], ref["study_gains"][1], fd.steps_of(fd.STUDY_WINDOW_MS),
                    w_olm_rel=0.0, std_rec=False, mossy=exc_s, facilitation=fd.FACILITATION,
                    ffi=ffi_s, ffi_from=fd.steps_of(fd.FFI_DELAY_MS), mossy_single=single_s,
                ).float()
                del rec_st, pp_s, exc_s, single_s, ffi_s, W0
                if dev.type == "mps":
                    torch.mps.empty_cache()
                w_seed = rc.derive("e99 W", net_seed, "watson", "control") if split == "background" else rc.derive("e105ev W", net_seed, "twolay", cond, "control")
                W, _, _ = e94.build_weights_and_P("control", S, stored, torch.Generator().manual_seed(w_seed), e96.REC_LTP)
                pp_pot = e96.potentiate_perforant_plateau(stored, li.study > 0, pp_idx, net_seed, p=e96.PLATEAU_P, f=e96.EVENT_F)
                pp_t = e96.compute_perforant_drive(li.test > 0, pp_idx, pp_pot=pp_pot, pp_ltp=e96.PP_LTP, dev=dev) * pp_scale_vec
                del pp_pot
                exc_t, single_t = fd.mossy_excitation(mossy, dg_t, bt, s_set["mossy"] * 1.0, mask)
                ffi_t = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t) * mask, s_set["ffi"] * 1.0, s_set["spread"], thorny)
                cells_rec = fd.make_cells(s_set, theta, thorny, phase="recall")
                rec_mps = mps_accel.MPSRecurrent(W, dev=dev)
                J = e99.step_dynamics_e99_mps(
                    pp_t, rec_mps, cells_rec, ref["recall_gains"][0], ref["recall_gains"][1], fd.steps_of(150.0),
                    w_olm_rel=0.0, std_rec=False, mossy=exc_t, facilitation=fd.FACILITATION,
                    ffi=ffi_t, ffi_from=fd.steps_of(fd.FFI_DELAY_MS), mossy_single=single_t, count_from=fd.steps_of(94.0),
                ).float()
                m = e103.thorny_and_full_metrics(li, J, stored, thorny, cond)
                d_val = e81.separation(W, stored, thorny)
                m.update({"net_seed": net_seed, "cond": cond, "arm": "control", "mode": "two_layer", "split": split,
                          "d_measured": None if math.isnan(d_val) else round(d_val, 2)})
                res_pair[split] = m
                del rec_mps, W, pp_t, exc_t, single_t, ffi_t
                if dev.type == "mps":
                    torch.mps.empty_cache()

            dt_s = round(time.time() - t0, 1)
            res_pair["background"]["seconds"] = dt_s; res_pair["eval"]["seconds"] = dt_s
            out["part2b_control_insulation"][k_bg] = res_pair["background"]
            out["part2b_control_insulation"][k_ev] = res_pair["eval"]
            save_out(out)
            m_bg, m_ev = res_pair["background"], res_pair["eval"]
            print(f"  P2B {k_bg:30s} | J={m_bg['joined_all']:5.1f} (T:{m_bg['joined_T']:5.1f}/A:{m_bg['joined_A']:4.1f}) "
                  f"rep={m_bg['exact_copy_overlap']:.3f} keepA={m_bg['keep_ratio_act']:.3f} "
                  f"keepT={m_bg['keep_ratio_act_T']:.3f} (eval={m_ev['keep_ratio_act_T']:.3f}) [{dt_s}s]", flush=True)
            del dg, mossy, pp_idx, S

    print(f"\nE105 COMPLETE -> {OUT_PATH}", flush=True)


if __name__ == "__main__":
    main()
