"""Post hoc single-trial dynamics exporter for Figure 4 (not pre-registered, not scored).

Re-runs network seed 0 on held-out evaluation list 0 (u = 0.07, R = 0.80, load 128,
150 ms recall, Watson two-layer CA3) for one illustrative studied item (#36) and its
matched Repeat, Lure, and Foil test trials across six conditions:
  - p0.30, p0.80, u0.25, u0.50, u0.74 under smooth 20 ms cue onset
  - u0.74 under instantaneous step onset (ramp_ms = 0)

Every condition uses its exact per-rule calibrated study and recall inhibitory gains
from the committed JSON result files (e108_part1_fillin_N21500.json,
e107_part2_share_vs_strength_N21500.json, e106_partA_threshold_N21500.json), recording
gain_mode = "per_rule_refit" and all gain pairs inside the output .npz archive.
"""
import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import e108_final_fillin as e108  # noqa: E402
e107 = e108.e107
e99, e103, e106 = e107.e99, e107.e103, e107.e106
fd, inp, rc, mps_accel = e107.fd, e107.inp, e107.rc, e107.mps_accel
e96, e93, e92 = e107.e96, e107.e93, e107.e92

RES_DIR = ROOT / "results"
DEFAULT_OUT = RES_DIR / "fig4_seed0_raw_dynamics.npz"


def arc_phi(a_bin, b_bin):
    """Chance-corrected Arc overlap between two binary vectors."""
    M = float(len(a_bin))
    ka = float(a_bin.sum())
    kb = float(b_bin.sum())
    if ka == 0.0 or kb == 0.0:
        return 0.0
    p = (ka + kb) / (2.0 * M)
    r = float((a_bin & b_bin).sum()) / (ka * kb / M)
    denom = (1.0 / p) - 1.0
    return (r - 1.0) / denom if denom > 0 else 0.0


@torch.no_grad()
def run_trace_trials(
    ext_3, rec_mps, cells, g_pv_t, g_pv_a, n_steps,
    w_at, w_ta, mossy_3, facilitation, ffi_3, ffi_from, mossy_s_3,
    count_from, ramp_ms, track_idx, stored_mask, pmask_item,
):
    """Run exact e107/e108 dynamics on 3 trials (Repeat, Lure, Foil) and record per-step arrays."""
    dev = rec_mps.dev
    c = cells
    B, N = ext_3.shape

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

    ext_d = ext_3.to(dev, dtype=torch.float32)
    mossy_d = mossy_3.to(dev, dtype=torch.float32)
    mossy_s_d = mossy_s_3.to(dev, dtype=torch.float32)
    ffi_d = ffi_3.to(dev, dtype=torch.float32)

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

    g_t, g_a = float(g_pv_t), float(g_pv_a)
    wat, wta = float(w_at), float(w_ta)

    r = torch.zeros((B, N), device=dev, dtype=torch.float32)
    out = torch.zeros((B, N), device=dev, dtype=torch.float32)
    used = torch.zeros((B, N), device=dev, dtype=torch.float32)
    R = torch.zeros((B, N), device=dev, dtype=torch.float32)
    spikes = torch.zeros((B, N), device=dev, dtype=torch.float32)
    rate_sum_win = torch.zeros((B, N), device=dev, dtype=torch.float32)
    n_win_steps = 0
    window = None

    track_t = torch.tensor(track_idx, device=dev, dtype=torch.long)
    st_bool = stored_mask.numpy().astype(bool)
    pl_bool = pmask_item.numpy().astype(bool) if pmask_item is not None else np.zeros(N, dtype=bool)
    npl_bool = st_bool & (~pl_bool)

    r_t = np.zeros((B, n_steps, len(track_idx)), dtype=np.float32)
    inh_T = np.zeros((B, n_steps), dtype=np.float32)
    inh_A = np.zeros((B, n_steps), dtype=np.float32)
    active_T = np.zeros((B, n_steps), dtype=np.float32)
    active_A = np.zeros((B, n_steps), dtype=np.float32)
    active_stored = np.zeros((B, n_steps), dtype=np.float32)
    active_plat = np.zeros((B, n_steps), dtype=np.float32)
    active_nonplat = np.zeros((B, n_steps), dtype=np.float32)
    phi_inst = np.zeros((B, n_steps), dtype=np.float32)

    for k in range(n_steps):
        alpha = min(1.0, ((k + 1) * dt) / float(ramp_ms)) if (ramp_ms and ramp_ms > 0) else 1.0
        E = R + ext_d * alpha
        fk = int((k * dt) // fd.GRANULE_BURST_ISI_MS)
        E = E + mossy_d * (facilitation[min(fk, len(facilitation) - 1)] * alpha)
        E = E + mossy_s_d * alpha
        if ffi_from <= k:
            E = E - ffi_d * alpha

        syn = keep_e * syn + (1.0 - keep_e) * E
        out_T = (out * t_mask).sum(dim=1, keepdim=True)
        out_A = (out * a_mask).sum(dim=1, keepdim=True)
        inh_pv_t = keep_ipsc * inh_pv_t + (1.0 - keep_ipsc) * g_t * (out_T + wat * out_A)
        inh_pv_a = keep_ipsc * inh_pv_a + (1.0 - keep_ipsc) * g_a * (out_A + wta * out_T)

        inh_cell = torch.where(thorny_d[None, :], inh_pv_t, inh_pv_a)
        V = decay * V + (1.0 - decay) * (syn - inh_cell)

        ratio = V / theta
        ratio = ratio - w
        ratio = (ratio / fi_c).clamp(min=1.0)
        new = (fi_gain * torch.log(ratio)).clamp(max=rmax)

        age = torch.where(new > 0, torch.where(r > 0, age + 1, torch.zeros_like(age)),
                          torch.zeros_like(age))
        if ruled:
            since = since + 1
            start = rule_d & (new > 0) & ~(r > 0) & (left == 0) & (since >= rearm_steps)
            left = torch.where(start, torch.full_like(left, burst_steps), left)
            window = rule_d & (left > 0) & (V > theta)
        bursting = (new > 0) & (age < burst_steps)
        if window is not None:
            bursting = torch.where(rule_d, window, bursting)
        rate_now = torch.where(bursting, torch.maximum(new, burst_hz), new)

        if ruled:
            acc = acc + rate_now * per_step
            whole = torch.floor(acc + 1e-6)
            acc = acc - whole
            since = torch.where(whole > 0, torch.zeros_like(since), since)
            left = torch.where(left > 0, left - 1, left)
        if beta is not None:
            w = adapt_keep * w + beta * rate_now * per_step
        if k >= count_from:
            spikes = spikes + rate_now * per_step
            rate_sum_win = rate_sum_win + rate_now
            n_win_steps += 1
        r = new
        out = rate_now * out_win

        r_t[:, k, :] = rate_now[:, track_t].cpu().numpy()
        inh_T[:, k] = inh_pv_t[:, 0].cpu().numpy()
        inh_A[:, k] = inh_pv_a[:, 0].cpu().numpy()
        active_T[:, k] = ((rate_now > 0).float() * t_mask).sum(dim=1).cpu().numpy()
        active_A[:, k] = ((rate_now > 0).float() * a_mask).sum(dim=1).cpu().numpy()

        act_np = (rate_now > 0).cpu().numpy()
        for b in range(B):
            active_stored[b, k] = act_np[b, st_bool].mean() if st_bool.any() else 0.0
            active_plat[b, k] = act_np[b, pl_bool].mean() if pl_bool.any() else 0.0
            active_nonplat[b, k] = act_np[b, npl_bool].mean() if npl_bool.any() else 0.0
            phi_inst[b, k] = arc_phi(act_np[b], st_bool)

        if k + 1 < n_steps:
            delta = out - used
            if delta.abs().max().item() > out_tol:
                R = R + rec_mps.full(delta)
                used = out.clone()

    joined_all = (spikes >= 1.0 - 1e-6).cpu().numpy()
    phi_readout = np.array([arc_phi(joined_all[b], st_bool) for b in range(B)], dtype=np.float32)
    r_mean_stored = (rate_sum_win[:, stored_mask] / max(1, n_win_steps)).cpu().numpy().astype(np.float32)
    joined_stored = joined_all[:, st_bool].astype(np.uint8)

    return {
        "r_t": r_t,
        "inh_T": inh_T,
        "inh_A": inh_A,
        "active_T": active_T,
        "active_A": active_A,
        "active_stored": active_stored,
        "active_plat": active_plat,
        "active_nonplat": active_nonplat,
        "phi_inst": phi_inst,
        "phi_readout": phi_readout,
        "r_mean_stored": r_mean_stored,
        "joined_stored": joined_stored,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--item", type=int, default=36)
    args = ap.parse_args()

    dev = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
    print(f"Exporting post hoc single-trial dynamics on device={dev}, seed=0, item={args.item}")

    e108_runs = json.loads((RES_DIR / "e108_part1_fillin_N21500.json").read_text())["runs"]
    e107_runs = json.loads((RES_DIR / "e107_part2_share_vs_strength_N21500.json").read_text())["runs"]
    e106_runs = json.loads((RES_DIR / "e106_partA_threshold_N21500.json").read_text())["runs"]

    s = 0
    cond = "u0.07_T0.68"
    R_val = 0.80
    r_tag = "R0.80"
    N_FULL = e108.N_FULL
    N_LAM = e108.N_LAM

    s_set = e96.get_base_setting()
    pairs = inp.mst_pairs()
    li_bg = e106.make_inputs(cond, "background", s, 0, pairs, R_val=R_val, load=128)
    li_ev = e106.make_inputs(cond, "eval", s, 0, pairs, R_val=R_val, load=128)

    # Build matched Repeat, Lure, and Foil cortical cues for studied item #args.item.
    # In MST eval0, item #36 is paired with a Lure test trial; its matched noisy Repeat
    # cue is generated with the exact ColumnarInputs R = 0.80 per-neuron trial-noise law,
    # alongside eval0's actual Lure trial for item #36 and eval0's first Foil trial.
    ty = li_ev.lst["types"]
    paired = li_ev.lst["paired"]
    lure_matches = torch.nonzero((ty == 1) & (paired == args.item)).flatten().tolist()
    foil_matches = torch.nonzero(ty == 2).flatten().tolist()
    assert lure_matches and foil_matches, f"Item {args.item} missing Lure/Foil trials in eval0"
    lure_ti, foil_ti = lure_matches[0], foil_matches[0]

    # Reconstruct item #args.item's exact latent feature vector Z_study_feat[item]
    share, quantiles = inp.load_values()
    g_in = torch.Generator().manual_seed(rc.derive("e34 inputs", "eval", s, 0))
    M = inp.N_UNITS
    D = 2048
    col_of = torch.arange(M) % D
    _ = torch.randperm(128, generator=g_in)
    _ = torch.randint(0, len(pairs), (64,), generator=g_in)
    u_val, _ = inp.parse(cond)
    u_rep_mean = u_val + R_val * (1.0 - u_val)
    v_study = inp.rho_for(u_rep_mean, share)
    rho_u = inp.rho_for(u_val, share)
    c_u = min(0.99, max(0.0, rho_u / max(v_study, 1e-6)))
    a_u, b_u = math.sqrt(c_u), math.sqrt(1.0 - c_u)
    sv, sn = math.sqrt(v_study), math.sqrt(max(0.0, 1.0 - v_study))
    g0 = torch.randn(D, generator=g_in)
    E_s = torch.randn(128, D, generator=g_in)
    Z_item_feat = a_u * g0 + b_u * E_s[args.item]
    g_fig_rep = torch.Generator().manual_seed(rc.derive("fig4 repeat probe", s, args.item))
    Z_rep_item = (sv * Z_item_feat[col_of] + sn * torch.randn(M, generator=g_fig_rep)).unsqueeze(0)
    ec_rep_item = inp.to_code(Z_rep_item, share, quantiles)
    ec_3 = torch.cat([ec_rep_item, li_ev.test[lure_ti:lure_ti + 1], li_ev.test[foil_ti:foil_ti + 1]], dim=0)
    print(f"Probing item #{args.item}: [matched R=0.80 Repeat, eval0 Lure #{lure_ti}, eval0 Foil #{foil_ti}]")

    dg = e92.DaleConvergentDG(inp.N_UNITS, 30000, 600, seed=s,
                              d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)
    dg_gain, _, _ = e93.calibrate_lamellar_dg_gain(dg, li_bg.study, N_LAM)
    dr_s, dr_3 = dg.drive(li_ev.study), dg.drive(ec_3)
    dg_s_ev = e93.lamellar_dg_inhibition(dr_s, dg_gain, N_LAM, 0)
    dg_3 = e93.lamellar_dg_inhibition(dr_3, dg_gain, N_LAM, 0)
    bs_ev = e96.drive_burst_mask(dr_s, dg_s_ev)
    bt_3 = e96.drive_burst_mask(dr_3, dg_3)

    mossy = e93.LamellarMossyFibres(30000, N_FULL, in_degree=280, seed=s, n_lam=N_LAM)
    pp_idx = e96.wire_perforant_idx(N_FULL, inp.N_UNITS, s, in_degree=e96.PP_DEGREE)
    _, _, _, thorny, theta = fd.study_parts(s_set, N_FULL, mossy, dg_s_ev, s, bs_ev)
    S = fd.recurrent_scale(N_FULL, thorny, fd.WATSON_RATES, s).float()
    W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)
    f_st = fd.ach_at(s_set, "study")
    mask = thorny.float()[None, :]
    pp_vec = torch.where(thorny, torch.tensor(1.0), torch.tensor(e99.PP_ATH_CUI))[None, :]

    act_s_ev, act_3 = (li_ev.study > 0), (ec_3 > 0)
    pp_s_ev = e96.compute_perforant_drive(act_s_ev, pp_idx, pp_pot=None, dev=dev) * f_st["pp"] * pp_vec
    exc_s_ev, sgl_s_ev = fd.mossy_excitation(mossy, dg_s_ev, bs_ev, s_set["mossy"] * f_st["mossy"], mask)
    ffi_s_ev = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_s_ev) * mask, s_set["ffi"] * f_st["ffi"], s_set["spread"], thorny)

    exc_3, sgl_3 = fd.mossy_excitation(mossy, dg_3, bt_3, s_set["mossy"], mask)
    ffi_3 = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_3) * mask, s_set["ffi"], s_set["spread"], thorny)

    cells_st = fd.make_cells(s_set, theta, thorny, phase="study")
    cells_rec = fd.make_cells(s_set, theta, thorny, phase="recall")
    n_st_steps = fd.steps_of(fd.STUDY_WINDOW_MS)
    n_rec_steps = fd.steps_of(150.0)
    cf_rec = fd.steps_of(94.0)
    ffi_from = fd.steps_of(fd.FFI_DELAY_MS)
    rec_st_mps = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)

    # Smooth-onset study (exact saved gains from e108)
    gt_st_sm, ga_st_sm = e108_runs["u0.07_R0.80_p0.30_eval_s0"]["study_gains"]
    stored_sm = e107.step_dynamics_e107_mps(
        pp_s_ev, rec_st_mps, cells_st, gt_st_sm, ga_st_sm, n_st_steps,
        w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
        mossy=exc_s_ev, facilitation=fd.FACILITATION,
        ffi=ffi_s_ev, ffi_from=ffi_from, mossy_single=sgl_s_ev, ramp_ms=20.0,
    ).float()

    # Step-onset study (exact saved gains from e106)
    gt_st_step, ga_st_step = e106_runs["u0.07_R0.80_0.74_w150_eval_s0"]["study_gains"]
    stored_step = e107.step_dynamics_e107_mps(
        pp_s_ev, rec_st_mps, cells_st, gt_st_step, ga_st_step, n_st_steps,
        w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
        mossy=exc_s_ev, facilitation=fd.FACILITATION,
        ffi=ffi_s_ev, ffi_from=ffi_from, mossy_single=sgl_s_ev, ramp_ms=0.0,
    ).float()

    pp_pot_sm = e96.potentiate_perforant_plateau(stored_sm, act_s_ev, pp_idx, s, p=e96.PLATEAU_P, f=e96.EVENT_F)
    pp_3_sm = e96.compute_perforant_drive(act_3, pp_idx, pp_pot=pp_pot_sm, pp_ltp=e96.PP_LTP, dev=dev) * pp_vec
    pp_pot_step = e96.potentiate_perforant_plateau(stored_step, act_s_ev, pp_idx, s, p=e96.PLATEAU_P, f=e96.EVENT_F)
    pp_3_step = e96.compute_perforant_drive(act_3, pp_idx, pp_pot=pp_pot_step, pp_ltp=e96.PP_LTP, dev=dev) * pp_vec

    # Select tracked neurons: all stored cells of item #args.item + first 100 non-stored thorny cells
    st_mask_sm = (stored_sm[args.item] > 0)
    stored_idx = torch.nonzero(st_mask_sm).flatten().numpy().astype(np.int64)
    nonstored_thorny = torch.nonzero((~st_mask_sm) & thorny).flatten().numpy().astype(np.int64)[:100]
    track_idx = np.concatenate([stored_idx, nonstored_thorny])

    st_mask_step = (stored_step[args.item] > 0)
    stored_idx_step = torch.nonzero(st_mask_step).flatten().numpy().astype(np.int64)
    nonstored_step = torch.nonzero((~st_mask_step) & thorny).flatten().numpy().astype(np.int64)[:100]
    track_idx_step = np.concatenate([stored_idx_step, nonstored_step])

    print(f"Smooth item #{args.item}: n_stored={len(stored_idx)}, step n_stored={len(stored_idx_step)}")

    payload = {
        "gain_mode": np.array("per_rule_refit"),
        "seed": np.int64(s),
        "item_idx": np.int64(args.item),
        "lure_trial_idx": np.int64(lure_ti),
        "foil_trial_idx": np.int64(foil_ti),
        "t_ms": np.arange(n_rec_steps, dtype=np.float32) * float(fd.DT_MS),
        "track_idx": track_idx,
        "stored_idx": stored_idx,
        "nonstored_idx": nonstored_thorny,
        "thorny_track": thorny[track_idx].numpy().astype(np.uint8),
        "thorny_stored": thorny[stored_idx].numpy().astype(np.uint8),
        "n_stored": np.int64(len(stored_idx)),
        "n_nonstored": np.int64(len(nonstored_thorny)),
        "track_idx_step": track_idx_step,
        "thorny_track_step": thorny[track_idx_step].numpy().astype(np.uint8),
        "n_stored_step": np.int64(len(stored_idx_step)),
        "study_gains_smooth": np.array([gt_st_sm, ga_st_sm], dtype=np.float32),
        "study_gains_step": np.array([gt_st_step, ga_st_step], dtype=np.float32),
    }

    configs = [
        ("p030", "p0.30", 20.0, stored_sm, pp_3_sm, st_mask_sm, track_idx,
         e108_runs["u0.07_R0.80_p0.30_eval_s0"]["recall_gains"]),
        ("p080", "p0.80", 20.0, stored_sm, pp_3_sm, st_mask_sm, track_idx,
         e108_runs["u0.07_R0.80_p0.80_eval_s0"]["recall_gains"]),
        ("u025", "u0.25", 20.0, stored_sm, pp_3_sm, st_mask_sm, track_idx,
         e108_runs["u0.07_R0.80_u0.25_eval_s0"]["recall_gains"]),
        ("u050", "u0.50", 20.0, stored_sm, pp_3_sm, st_mask_sm, track_idx,
         e107_runs["u0.07_R0.80_u0.50_eval_s0"]["recall_gains"]),
        ("u074", "u0.74", 20.0, stored_sm, pp_3_sm, st_mask_sm, track_idx,
         e107_runs["u0.07_R0.80_u0.74_eval_s0"]["recall_gains"]),
        ("u074step", "u0.74", 0.0, stored_step, pp_3_step, st_mask_step, track_idx_step,
         e106_runs["u0.07_R0.80_0.74_w150_eval_s0"]["recall_gains"]),
    ]

    for tag, spec, ramp_ms, stored_use, pp_3_use, st_mask_use, trk, rec_gains in configs:
        gen_ev = torch.Generator().manual_seed(rc.derive("e107P2 ev", s, cond, r_tag, spec))
        W, pmask = e108.build_weights_e108(spec, S, stored_use, gen_ev)
        rec_mps = mps_accel.MPSRecurrent(W, dev=dev)
        pmask_item = pmask[args.item] if pmask is not None else None
        gt_r, ga_r = rec_gains
        res = run_trace_trials(
            pp_3_use, rec_mps, cells_rec, gt_r, ga_r, n_rec_steps,
            e99.W_AT_WATSON, e99.W_TA_WATSON,
            exc_3, fd.FACILITATION, ffi_3, ffi_from, sgl_3,
            cf_rec, ramp_ms, trk, st_mask_use, pmask_item,
        )
        for k, v in res.items():
            payload[f"{tag}_{k}"] = v
        payload[f"{tag}_recall_gains"] = np.array([gt_r, ga_r], dtype=np.float32)
        if pmask_item is not None:
            payload[f"pmask_{tag}_stored"] = pmask_item[st_mask_use].numpy().astype(np.uint8)
            payload[f"pmask_{tag}_track"] = pmask_item[trk].numpy().astype(np.uint8)
        print(
            f"  {tag:8s}: gains=({gt_r:.4f}, {ga_r:.4f}) "
            f"phi_readout={np.round(res['phi_readout'], 3)} "
            f"end_nonplat={res['active_nonplat'][0, -1]:.3f}"
        )
        del rec_mps, W
        if dev.type == "mps":
            torch.mps.empty_cache()

    args.out.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(args.out, **payload)
    print(f"Saved {args.out} ({args.out.stat().st_size / 1024:.1f} KiB)")


if __name__ == "__main__":
    main()
