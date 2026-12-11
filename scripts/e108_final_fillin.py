"""E108: Smooth-onset threshold fill-in (+25%, +30%, p=0.80), plateau vs. non-plateau
cell recall split, and smooth-onset single-gain r_inh athorny participation sweep.

Pre-registered in docs/e108_protocol.md (commit a023fe8) prior to writing this script.
"""
import argparse
import json
import math
import sys
import time
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import foundations as fd
import inputs as inp
import mps_accel
import recognition as rc
import e81_human_scale as e81
import e92_dale_dg as e92
import e93_mst_lesion as e93
import e96_true_human_scale as e96
import e99_watson_segregated as e99
import e103_adversarial_checks as e103
import e106_threshold_and_confound as e106
import e107_onset_spread_dg as e107

RES_DIR = ROOT / "results"
OUT_P1 = RES_DIR / "e108_part1_fillin_N21500.json"
OUT_P2 = RES_DIR / "e108_part2_smooth_rinh_N21500.json"

N_FULL = 21500
N_LAM = 10
SEEDS = [0, 1, 2, 3, 4]
CONDS = ["u0.07_T0.68", "u0.19_T0.68"]
RAMP_MS = 20.0


def load_json(path, default):
    if path.exists():
        return json.loads(path.read_text())
    return default


def save_json(path, data):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2))
    tmp.replace(path)


def rebuild_with_mask(stored, conn, p_val, f_val, gen):
    """Exact match to e72_binding.rebuild that also returns the (L, N) boolean plateau_mask."""
    L, n = stored.shape
    P = torch.zeros(n, n)
    pmask = torch.zeros((L, n), dtype=torch.bool)
    for j in range(L):
        m = stored[j] > 0
        idx = m.nonzero().flatten()
        plateau = torch.rand(len(idx), generator=gen) < p_val
        pmask[j, idx[plateau]] = True
        sub = conn[idx][:, idx].clone()
        keep = torch.rand(sub.shape, generator=gen) < f_val
        keep[:, plateau] = True
        sub = sub * keep.float()
        sub.fill_diagonal_(0.0)
        P[idx.unsqueeze(1), idx.unsqueeze(0)] = torch.maximum(P[idx.unsqueeze(1), idx.unsqueeze(0)], sub)
    return P, pmask


def build_weights_e108(spec, S, stored, gen, ltp=e96.REC_LTP):
    C = (S > 0).float()
    C.fill_diagonal_(0.0)
    W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)
    pmask = None
    if spec.startswith("p"):
        p_val = float(spec[1:])
        P, pmask = rebuild_with_mask(stored, C, p_val, e96.EVENT_F, gen)
        P.fill_diagonal_(0.0)
        W = (W0 + (P * S) * ((ltp - 1.0) * fd.REC_BASE)).fill_diagonal_(0.0)
    elif spec.startswith("u"):
        T = float(spec[1:])
        co = ((stored.T @ stored) > 0).float()
        P = (co * C).fill_diagonal_(0.0)
        W = (W0 + (co * S) * (T * fd.REC_BASE)).fill_diagonal_(0.0)
    else:
        raise ValueError(f"Unknown spec: {spec}")
    return W, pmask


def plateau_split_metrics(li, J, stored, pmask, thorny):
    """Compute repeat recall separately on plateau vs. non-plateau stored cells."""
    rep_idx = [i for i, k in enumerate(li.kinds) if k == "repeat"]
    j_bin = (J > 0)
    s_bin = (stored > 0)
    th = thorny.bool()

    rp_all, rnp_all, rp_T, rnp_T = [], [], [], []
    for ti in rep_idx:
        src = li.source[ti]
        s_m = s_bin[src]
        p_m = pmask[src] & s_m
        np_m = (~pmask[src]) & s_m
        j_m = j_bin[ti]
        if p_m.any():
            rp_all.append((j_m & p_m).sum().item() / p_m.sum().item())
        if np_m.any():
            rnp_all.append((j_m & np_m).sum().item() / np_m.sum().item())
        p_mT = p_m & th
        np_mT = np_m & th
        if p_mT.any():
            rp_T.append((j_m & p_mT).sum().item() / p_mT.sum().item())
        if np_mT.any():
            rnp_T.append((j_m & np_mT).sum().item() / np_mT.sum().item())

    return {
        "rep_plateau": round(sum(rp_all) / len(rp_all), 4) if rp_all else None,
        "rep_nonplateau": round(sum(rnp_all) / len(rnp_all), 4) if rnp_all else None,
        "rep_plateau_T": round(sum(rp_T) / len(rp_T), 4) if rp_T else None,
        "rep_nonplateau_T": round(sum(rnp_T) / len(rnp_T), 4) if rnp_T else None,
    }


# =============================================================================
# PART 1: Smooth-onset fill-in (+25%, +30%, p=0.80) + plateau/non-plateau split
# =============================================================================
def run_part1(s_set, pairs, dev):
    print("\n================ E108 PART 1: FILL-IN (+25/+30/p0.80) & PLATEAU SPLIT ================", flush=True)
    out = load_json(OUT_P1, {
        "experiment": "e108_part1_fillin",
        "protocol_commit": "a023fe8",
        "N": N_FULL,
        "load": 128,
        "window_ms": 150,
        "ramp_ms": RAMP_MS,
        "runs": {},
    })
    runs = out["runs"]
    r_vals = [0.80, 0.67]
    specs = ["p0.30", "p0.80", "u0.25", "u0.30"]

    for cond in CONDS:
        u_tag = cond.split("_")[0]
        for R_val in r_vals:
            r_tag = f"R{R_val:.2f}"
            for s in SEEDS:
                need_any = any(
                    (f"{u_tag}_{r_tag}_{sp}_bg_s{s}" not in runs or f"{u_tag}_{r_tag}_{sp}_eval_s{s}" not in runs)
                    for sp in specs
                )
                if not need_any:
                    continue

                t0 = time.time()
                li_bg = e106.make_inputs(cond, "background", s, 0, pairs, R_val=R_val, load=128)
                li_ev = e106.make_inputs(cond, "eval", s, 0, pairs, R_val=R_val, load=128)

                dg = e92.DaleConvergentDG(inp.N_UNITS, 30000, 600, seed=s,
                                          d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)
                dg_gain, _, _ = e93.calibrate_lamellar_dg_gain(dg, li_bg.study, N_LAM)

                def prep(li):
                    dr_s, dr_t = dg.drive(li.study), dg.drive(li.test)
                    dg_s = e93.lamellar_dg_inhibition(dr_s, dg_gain, N_LAM, 0)
                    dg_t = e93.lamellar_dg_inhibition(dr_t, dg_gain, N_LAM, 0)
                    return dg_s, dg_t, e96.drive_burst_mask(dr_s, dg_s), e96.drive_burst_mask(dr_t, dg_t)

                dg_s_bg, dg_t_bg, bs_bg, bt_bg = prep(li_bg)
                dg_s_ev, dg_t_ev, bs_ev, bt_ev = prep(li_ev)

                mossy = e93.LamellarMossyFibres(30000, N_FULL, in_degree=280, seed=s, n_lam=N_LAM)
                pp_idx = e96.wire_perforant_idx(N_FULL, inp.N_UNITS, s, in_degree=e96.PP_DEGREE)
                exc_s_bg, sgl_s_bg, ffi_s_bg, thorny, theta = fd.study_parts(s_set, N_FULL, mossy, dg_s_bg, s, bs_bg)
                S = fd.recurrent_scale(N_FULL, thorny, fd.WATSON_RATES, s).float()
                W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)
                f_st = fd.ach_at(s_set, "study")
                mask = thorny.float()[None, :]
                pp_vec = torch.where(thorny, torch.tensor(1.0), torch.tensor(e99.PP_ATH_CUI))[None, :]

                act_s_bg, act_t_bg = (li_bg.study > 0), (li_bg.test > 0)
                act_s_ev, act_t_ev = (li_ev.study > 0), (li_ev.test > 0)
                pp_s_bg = e96.compute_perforant_drive(act_s_bg, pp_idx, pp_pot=None, dev=dev) * f_st["pp"] * pp_vec
                pp_s_ev = e96.compute_perforant_drive(act_s_ev, pp_idx, pp_pot=None, dev=dev) * f_st["pp"] * pp_vec
                exc_s_ev, sgl_s_ev = fd.mossy_excitation(mossy, dg_s_ev, bs_ev, s_set["mossy"] * f_st["mossy"], mask)
                ffi_s_ev = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_s_ev) * mask, s_set["ffi"] * f_st["ffi"], s_set["spread"], thorny)

                cells_st = fd.make_cells(s_set, theta, thorny, phase="study")
                cells_rec = fd.make_cells(s_set, theta, thorny, phase="recall")
                n_st_steps = fd.steps_of(fd.STUDY_WINDOW_MS)
                n_rec_steps = fd.steps_of(150.0)
                cf_rec = fd.steps_of(94.0)
                ffi_from = fd.steps_of(fd.FFI_DELAY_MS)
                rec_st_mps = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)

                def run_st(gt, ga):
                    return e107.step_dynamics_e107_mps(
                        pp_s_bg, rec_st_mps, cells_st, gt, ga, n_st_steps,
                        w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
                        mossy=exc_s_bg, facilitation=fd.FACILITATION,
                        ffi=ffi_s_bg, ffi_from=ffi_from, mossy_single=sgl_s_bg,
                    ).float()

                gt_st, ga_st = e99.calibrate_two_pool_alternating(run_st, thorny, e99.TGT_TH, e99.TGT_ATH, 0.55, 0.50)
                stored_bg = run_st(gt_st, ga_st)
                stored_ev = e107.step_dynamics_e107_mps(
                    pp_s_ev, rec_st_mps, cells_st, gt_st, ga_st, n_st_steps,
                    w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
                    mossy=exc_s_ev, facilitation=fd.FACILITATION,
                    ffi=ffi_s_ev, ffi_from=ffi_from, mossy_single=sgl_s_ev,
                ).float()
                del rec_st_mps, W0, pp_s_bg, pp_s_ev, exc_s_bg, sgl_s_bg, ffi_s_bg, exc_s_ev, sgl_s_ev, ffi_s_ev
                if dev.type == "mps":
                    torch.mps.empty_cache()

                pp_pot_bg = e96.potentiate_perforant_plateau(stored_bg, act_s_bg, pp_idx, s, p=e96.PLATEAU_P, f=e96.EVENT_F)
                pp_t_bg = e96.compute_perforant_drive(act_t_bg, pp_idx, pp_pot=pp_pot_bg, pp_ltp=e96.PP_LTP, dev=dev) * pp_vec
                del pp_pot_bg
                pp_pot_ev = e96.potentiate_perforant_plateau(stored_ev, act_s_ev, pp_idx, s, p=e96.PLATEAU_P, f=e96.EVENT_F)
                pp_t_ev = e96.compute_perforant_drive(act_t_ev, pp_idx, pp_pot=pp_pot_ev, pp_ltp=e96.PP_LTP, dev=dev) * pp_vec
                del pp_pot_ev, pp_idx

                exc_t_bg, sgl_t_bg = fd.mossy_excitation(mossy, dg_t_bg, bt_bg, s_set["mossy"], mask)
                ffi_t_bg = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t_bg) * mask, s_set["ffi"], s_set["spread"], thorny)
                exc_t_ev, sgl_t_ev = fd.mossy_excitation(mossy, dg_t_ev, bt_ev, s_set["mossy"], mask)
                ffi_t_ev = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t_ev) * mask, s_set["ffi"], s_set["spread"], thorny)
                del dg, mossy

                prev_gt, prev_ga = 1.75, 4.2
                have_warm = False
                for sp in specs:
                    k_bg = f"{u_tag}_{r_tag}_{sp}_bg_s{s}"
                    k_ev = f"{u_tag}_{r_tag}_{sp}_eval_s{s}"
                    if k_bg in runs and k_ev in runs:
                        prev_gt, prev_ga = runs[k_bg]["recall_gains"]
                        have_warm = True
                        continue

                    gen_bg = torch.Generator().manual_seed(rc.derive("e107P2 bg", s, cond, r_tag, sp))
                    W_bg, pmask_bg = build_weights_e108(sp, S, stored_bg, gen_bg)
                    d_bg = e81.separation(W_bg, stored_bg, thorny)
                    rec_bg = mps_accel.MPSRecurrent(W_bg, dev=dev)

                    def run_rec_bg(gt, ga):
                        return e107.step_dynamics_e107_mps(
                            pp_t_bg, rec_bg, cells_rec, gt, ga, n_rec_steps,
                            w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
                            mossy=exc_t_bg, facilitation=fd.FACILITATION,
                            ffi=ffi_t_bg, ffi_from=ffi_from, mossy_single=sgl_t_bg, count_from=cf_rec,
                        ).float()

                    gt_r, ga_r = e106.calibrate_two_pool_fast(
                        run_rec_bg, thorny, e99.TGT_TH, e99.TGT_ATH, prev_gt, prev_ga, warm=have_warm
                    )
                    prev_gt, prev_ga = gt_r, ga_r
                    have_warm = True

                    J_bg = run_rec_bg(gt_r, ga_r)
                    m_bg = e103.thorny_and_full_metrics(li_bg, J_bg, stored_bg, thorny, cond)
                    if pmask_bg is not None:
                        m_bg.update(plateau_split_metrics(li_bg, J_bg, stored_bg, pmask_bg, thorny))
                    m_bg.update({
                        "net_seed": s, "cond": cond, "R": R_val, "spec": sp, "ramp_ms": RAMP_MS,
                        "split": "background", "d_measured": None if math.isnan(d_bg) else round(d_bg, 2),
                        "study_gains": [gt_st, ga_st], "recall_gains": [gt_r, ga_r],
                    })
                    del rec_bg, W_bg
                    if dev.type == "mps":
                        torch.mps.empty_cache()

                    gen_ev = torch.Generator().manual_seed(rc.derive("e107P2 ev", s, cond, r_tag, sp))
                    W_ev, pmask_ev = build_weights_e108(sp, S, stored_ev, gen_ev)
                    d_ev = e81.separation(W_ev, stored_ev, thorny)
                    rec_ev = mps_accel.MPSRecurrent(W_ev, dev=dev)
                    J_ev = e107.step_dynamics_e107_mps(
                        pp_t_ev, rec_ev, cells_rec, gt_r, ga_r, n_rec_steps,
                        w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
                        mossy=exc_t_ev, facilitation=fd.FACILITATION,
                        ffi=ffi_t_ev, ffi_from=ffi_from, mossy_single=sgl_t_ev, count_from=cf_rec,
                    ).float()
                    m_ev = e103.thorny_and_full_metrics(li_ev, J_ev, stored_ev, thorny, cond)
                    if pmask_ev is not None:
                        m_ev.update(plateau_split_metrics(li_ev, J_ev, stored_ev, pmask_ev, thorny))
                    m_ev.update({
                        "net_seed": s, "cond": cond, "R": R_val, "spec": sp, "ramp_ms": RAMP_MS,
                        "split": "eval", "d_measured": None if math.isnan(d_ev) else round(d_ev, 2),
                        "study_gains": [gt_st, ga_st], "recall_gains": [gt_r, ga_r],
                    })
                    del rec_ev, W_ev
                    if dev.type == "mps":
                        torch.mps.empty_cache()

                    runs[k_bg] = m_bg
                    runs[k_ev] = m_ev
                    save_json(OUT_P1, out)
                    p_str = ""
                    if pmask_ev is not None:
                        p_str = f" | plat={m_ev['rep_plateau']:.3f} nonplat={m_ev['rep_nonplateau']:.3f}"
                    print(f"  [P1] {u_tag} {r_tag} {sp:5s} s{s} | rep={m_bg['exact_copy_overlap']:.3f} (ev {m_ev['exact_copy_overlap']:.3f}) "
                          f"| keepA={m_ev['keep_ratio_act']:.3f}{p_str}", flush=True)

                del S, pp_t_bg, pp_t_ev, exc_t_bg, sgl_t_bg, ffi_t_bg, exc_t_ev, sgl_t_ev, ffi_t_ev
                if dev.type == "mps":
                    torch.mps.empty_cache()
                print(f"  [P1] Done {u_tag} {r_tag} s{s} in {time.time() - t0:.1f}s", flush=True)


# =============================================================================
# PART 2: Smooth-onset single-gain r_inh sweep (Watson & Sammons)
# =============================================================================
def run_part2(s_set, pairs, dev):
    print("\n================ E108 PART 2: SMOOTH-ONSET SINGLE-GAIN r_inh SWEEP ================", flush=True)
    out = load_json(OUT_P2, {
        "experiment": "e108_part2_smooth_rinh",
        "protocol_commit": "a023fe8",
        "N": N_FULL,
        "load": 128,
        "window_ms": 150,
        "ramp_ms": RAMP_MS,
        "runs": {},
    })
    runs = out["runs"]
    cond = "u0.07_T0.68"
    R_val = 0.80

    wiring_specs = [
        ("watson", fd.WATSON_RATES, [0.52, 0.82, 0.91, 1.00, 1.83]),
        ("sammons", fd.SAMMONS_RATES, [0.52, 0.82, 0.91, 1.00]),
    ]

    for s in SEEDS:
        need_any = any(
            (f"{wname}_r{r_inh:.2f}_bg_s{s}" not in runs or f"{wname}_r{r_inh:.2f}_eval_s{s}" not in runs)
            for wname, _, r_list in wiring_specs for r_inh in r_list
        )
        if not need_any:
            continue

        t0 = time.time()
        li_bg = e106.make_inputs(cond, "background", s, 0, pairs, R_val=R_val, load=128)
        li_ev = e106.make_inputs(cond, "eval", s, 0, pairs, R_val=R_val, load=128)

        dg = e92.DaleConvergentDG(inp.N_UNITS, 30000, 600, seed=s,
                                  d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)
        dg_gain, _, _ = e93.calibrate_lamellar_dg_gain(dg, li_bg.study, N_LAM)

        def prep(li):
            dr_s, dr_t = dg.drive(li.study), dg.drive(li.test)
            dg_s = e93.lamellar_dg_inhibition(dr_s, dg_gain, N_LAM, 0)
            dg_t = e93.lamellar_dg_inhibition(dr_t, dg_gain, N_LAM, 0)
            return dg_s, dg_t, e96.drive_burst_mask(dr_s, dg_s), e96.drive_burst_mask(dr_t, dg_t)

        dg_s_bg, dg_t_bg, bs_bg, bt_bg = prep(li_bg)
        dg_s_ev, dg_t_ev, bs_ev, bt_ev = prep(li_ev)

        mossy = e93.LamellarMossyFibres(30000, N_FULL, in_degree=280, seed=s, n_lam=N_LAM)
        pp_idx = e96.wire_perforant_idx(N_FULL, inp.N_UNITS, s, in_degree=e96.PP_DEGREE)
        exc_s_bg, sgl_s_bg, ffi_s_bg, thorny, theta = fd.study_parts(s_set, N_FULL, mossy, dg_s_bg, s, bs_bg)
        f_st = fd.ach_at(s_set, "study")
        mask = thorny.float()[None, :]
        pp_vec = torch.where(thorny, torch.tensor(1.0), torch.tensor(e99.PP_ATH_CUI))[None, :]

        act_s_bg, act_t_bg = (li_bg.study > 0), (li_bg.test > 0)
        act_s_ev, act_t_ev = (li_ev.study > 0), (li_ev.test > 0)
        pp_s_bg = e96.compute_perforant_drive(act_s_bg, pp_idx, pp_pot=None, dev=dev) * f_st["pp"] * pp_vec
        pp_s_ev = e96.compute_perforant_drive(act_s_ev, pp_idx, pp_pot=None, dev=dev) * f_st["pp"] * pp_vec
        exc_s_ev, sgl_s_ev = fd.mossy_excitation(mossy, dg_s_ev, bs_ev, s_set["mossy"] * f_st["mossy"], mask)
        ffi_s_ev = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_s_ev) * mask, s_set["ffi"] * f_st["ffi"], s_set["spread"], thorny)

        exc_t_bg, sgl_t_bg = fd.mossy_excitation(mossy, dg_t_bg, bt_bg, s_set["mossy"], mask)
        ffi_t_bg = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t_bg) * mask, s_set["ffi"], s_set["spread"], thorny)
        exc_t_ev, sgl_t_ev = fd.mossy_excitation(mossy, dg_t_ev, bt_ev, s_set["mossy"], mask)
        ffi_t_ev = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t_ev) * mask, s_set["ffi"], s_set["spread"], thorny)

        cells_st = fd.make_cells(s_set, theta, thorny, phase="study")
        cells_rec = fd.make_cells(s_set, theta, thorny, phase="recall")
        n_st_steps = fd.steps_of(fd.STUDY_WINDOW_MS)
        n_rec_steps = fd.steps_of(150.0)
        cf_rec = fd.steps_of(94.0)
        ffi_from = fd.steps_of(fd.FFI_DELAY_MS)

        for wname, rates, r_list in wiring_specs:
            need_w = any(
                (f"{wname}_r{r_inh:.2f}_bg_s{s}" not in runs or f"{wname}_r{r_inh:.2f}_eval_s{s}" not in runs)
                for r_inh in r_list
            )
            if not need_w:
                continue

            S = fd.recurrent_scale(N_FULL, thorny, rates, s).float()
            W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)
            rec_st_mps = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)

            for r_inh in r_list:
                k_bg = f"{wname}_r{r_inh:.2f}_bg_s{s}"
                k_ev = f"{wname}_r{r_inh:.2f}_eval_s{s}"
                if k_bg in runs and k_ev in runs:
                    continue

                def run_st(g):
                    return e107.step_dynamics_e107_mps(
                        pp_s_bg, rec_st_mps, cells_st, g, g * r_inh, n_st_steps,
                        w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
                        mossy=exc_s_bg, facilitation=fd.FACILITATION,
                        ffi=ffi_s_bg, ffi_from=ffi_from, mossy_single=sgl_s_bg,
                    ).float()

                g_st = e107.bisect_1d_wide(lambda g: run_st(g).sum(1).mean().item(), 430.0)
                stored_bg = run_st(g_st)
                stored_ev = e107.step_dynamics_e107_mps(
                    pp_s_ev, rec_st_mps, cells_st, g_st, g_st * r_inh, n_st_steps,
                    w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
                    mossy=exc_s_ev, facilitation=fd.FACILITATION,
                    ffi=ffi_s_ev, ffi_from=ffi_from, mossy_single=sgl_s_ev,
                ).float()
                ath_st_bg = ((stored_bg > 0).float() * (~thorny).float()).sum(1).mean().item() / max(stored_bg.sum(1).mean().item(), 1e-6)
                ath_st_ev = ((stored_ev > 0).float() * (~thorny).float()).sum(1).mean().item() / max(stored_ev.sum(1).mean().item(), 1e-6)

                pp_pot_bg = e96.potentiate_perforant_plateau(stored_bg, act_s_bg, pp_idx, s, p=e96.PLATEAU_P, f=e96.EVENT_F)
                pp_t_bg = e96.compute_perforant_drive(act_t_bg, pp_idx, pp_pot=pp_pot_bg, pp_ltp=e96.PP_LTP, dev=dev) * pp_vec
                del pp_pot_bg
                pp_pot_ev = e96.potentiate_perforant_plateau(stored_ev, act_s_ev, pp_idx, s, p=e96.PLATEAU_P, f=e96.EVENT_F)
                pp_t_ev = e96.compute_perforant_drive(act_t_ev, pp_idx, pp_pot=pp_pot_ev, pp_ltp=e96.PP_LTP, dev=dev) * pp_vec
                del pp_pot_ev

                W_bg, _ = build_weights_e108("u0.74", S, stored_bg, None)
                rec_bg = mps_accel.MPSRecurrent(W_bg, dev=dev)
                def run_rec_bg(g):
                    return e107.step_dynamics_e107_mps(
                        pp_t_bg, rec_bg, cells_rec, g, g * r_inh, n_rec_steps,
                        w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
                        mossy=exc_t_bg, facilitation=fd.FACILITATION,
                        ffi=ffi_t_bg, ffi_from=ffi_from, mossy_single=sgl_t_bg, count_from=cf_rec,
                    ).float()

                g_r = e107.bisect_1d_wide(lambda g: run_rec_bg(g).sum(1).mean().item(), 430.0)
                J_bg = run_rec_bg(g_r)
                m_bg = e103.thorny_and_full_metrics(li_bg, J_bg, stored_bg, thorny, cond)
                m_bg.update({
                    "net_seed": s, "wiring": wname, "r_inh": r_inh, "ramp_ms": RAMP_MS,
                    "split": "background", "athorny_share_study": round(ath_st_bg, 4),
                    "g_study": round(g_st, 6), "g_recall": round(g_r, 6),
                })
                del rec_bg, W_bg, pp_t_bg
                if dev.type == "mps":
                    torch.mps.empty_cache()

                W_ev, _ = build_weights_e108("u0.74", S, stored_ev, None)
                rec_ev = mps_accel.MPSRecurrent(W_ev, dev=dev)
                J_ev = e107.step_dynamics_e107_mps(
                    pp_t_ev, rec_ev, cells_rec, g_r, g_r * r_inh, n_rec_steps,
                    w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
                    mossy=exc_t_ev, facilitation=fd.FACILITATION,
                    ffi=ffi_t_ev, ffi_from=ffi_from, mossy_single=sgl_t_ev, count_from=cf_rec,
                ).float()
                m_ev = e103.thorny_and_full_metrics(li_ev, J_ev, stored_ev, thorny, cond)
                m_ev.update({
                    "net_seed": s, "wiring": wname, "r_inh": r_inh, "ramp_ms": RAMP_MS,
                    "split": "eval", "athorny_share_study": round(ath_st_ev, 4),
                    "g_study": round(g_st, 6), "g_recall": round(g_r, 6),
                })
                del rec_ev, W_ev, pp_t_ev
                if dev.type == "mps":
                    torch.mps.empty_cache()

                runs[k_bg] = m_bg
                runs[k_ev] = m_ev
                save_json(OUT_P2, out)
                print(f"  [P2] {wname:7s} r={r_inh:.2f} s{s} | ath_st={ath_st_bg*100:5.1f}% ath_rec={m_ev['athorny_share']*100:5.1f}% "
                      f"| ev rep={m_ev['exact_copy_overlap']:.3f} keepA={m_ev['keep_ratio_act']:.3f}", flush=True)

            del rec_st_mps, W0, S
            if dev.type == "mps":
                torch.mps.empty_cache()

        del dg, mossy, pp_idx, pp_s_bg, pp_s_ev, exc_s_bg, sgl_s_bg, ffi_s_bg, exc_s_ev, sgl_s_ev, ffi_s_ev
        del exc_t_bg, sgl_t_bg, ffi_t_bg, exc_t_ev, sgl_t_ev, ffi_t_ev
        if dev.type == "mps":
            torch.mps.empty_cache()
        print(f"  [P2] Done seed {s} in {time.time() - t0:.1f}s", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", choices=["1", "2", "all"], default="all")
    ap.add_argument("--threads", type=int, default=6)
    args = ap.parse_args()

    torch.set_num_threads(args.threads)
    dev = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
    print(f"E108 running on device={dev}, threads={args.threads}, part={args.part}", flush=True)

    s_set = e96.get_settings()
    pairs = inp.mst_pairs()

    if args.part in ("2", "all"):
        run_part2(s_set, pairs, dev)
    if args.part in ("1", "all"):
        run_part1(s_set, pairs, dev)
    print(f"\nE108 part={args.part} complete!", flush=True)


if __name__ == "__main__":
    main()
