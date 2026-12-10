"""E106 (docs/e106_protocol.md, pre-registered commit a2c61a7):
  Part C: Insulation PP-confound controls (single_pool 430/364 with 0.56x athorny PP,
          inh_scale=1.83 and equal inh_scale=1.0) + saved 0-150 ms time-course traces
          (out_T, out_A, active_T, active_A, inh_T, inh_A) across 5 seeds.
  Part D: Dentate gyrus study-test Arc overlaps & dg_keep across the 4-step DG wiring
          ladder (5 seeds x u in {0.07, 0.19}, fixed 2,048-assembly EC input).
  Part A + Part B (windows): Two-layer CA3 potentiation x R x u sweep
          (plasticity in {control, 0.20, 0.35, 0.50, 0.74, 1.00}, R in {0.67, 0.80, 0.90, 1.00},
           u in {0.07, 0.19}, LOAD=128, windows 150 ms + 100 ms + 200 ms, 5 seeds, bg0 + eval0).
  Part B (loads): Same two-layer potentiation x R x u sweep at LOAD=64 and LOAD=256 (150 ms).

Usage:
    python -I scripts/e106_threshold_and_confound.py --part CD --threads 6
    python -I scripts/e106_threshold_and_confound.py --part AB_win --threads 6
    python -I scripts/e106_threshold_and_confound.py --part B_load64 --threads 6
    python -I scripts/e106_threshold_and_confound.py --part B_load256 --threads 6
"""
import argparse
import json
import math
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e99_watson_segregated as e99    # noqa: E402
import e103_adversarial_checks as e103 # noqa: E402
import e104_controls as e104           # noqa: E402

torch, fd, inp, rc = e99.torch, e99.fd, e99.inp, e99.rc
mps_accel = e99.mps_accel
e96, e94, e93, e92, e81 = e99.e96, e99.e94, e99.e93, e99.e92, e99.e81
RES = e99.RES
N_FULL = e99.N_FULL
N_LAM = e99.N_LAM

OUT_CD = RES / "e106_partCD_confound_traces_dg_N21500.json"
OUT_A = RES / "e106_partA_threshold_N21500.json"
OUT_BWIN = RES / "e106_partB_windows_N21500.json"
OUT_L64 = RES / "e106_partB_load64_N21500.json"
OUT_L256 = RES / "e106_partB_load256_N21500.json"

SEEDS = [0, 1, 2, 3, 4]
CONDS = ["u0.07_T0.68", "u0.19_T0.68"]
R_VALS = [0.67, 0.80, 0.90, 1.00]
ARMS = ["control", "0.20", "0.35", "0.50", "0.74", "1.00"]


def save_json(path, obj):
    path.write_text(json.dumps(obj, indent=1))


def load_json(path, default):
    return json.loads(path.read_text()) if path.is_file() else default


def make_inputs(cond, split, seed, index, pairs, R_val, load=128):
    """Build 2,048-assembly ColumnarInputs at arbitrary LOAD and R_val.
    For R_val == 1.0, repeats are exact noiseless copies of study codes (zero trial noise),
    matching e96b's exact-repeat protocol while keeping lures at u + T * 1.0 * (1 - u).
    """
    orig_load = inp.LOAD
    orig_r = e92.ColumnarInputs.R_VALUE
    orig_sd = e92.ColumnarInputs.REL_SD
    e92.N_COLS_EC = 2048
    try:
        inp.LOAD = int(load)
        if abs(R_val - 1.0) < 1e-9:
            e92.ColumnarInputs.R_VALUE = 1.0
            e92.ColumnarInputs.REL_SD = 0.0
            li = e92.ColumnarInputs(cond, split, seed, index, pairs)
            # Replace repeat codes with exact noiseless copies of their paired study codes
            half = int(load) // 2
            ty = li.lst["types"]
            src = li.lst["paired"]
            rep_idx = torch.nonzero(ty == 0).flatten()
            for k in rep_idx.tolist():
                li.test[k] = li.study[int(src[k])].clone()
            li.codes = inp.Codes(torch.cat([li.study, li.test]))
            return li
        else:
            e92.ColumnarInputs.R_VALUE = float(R_val)
            e92.ColumnarInputs.REL_SD = 0.197
            return e92.ColumnarInputs(cond, split, seed, index, pairs)
    finally:
        inp.LOAD = orig_load
        e92.ColumnarInputs.R_VALUE = orig_r
        e92.ColumnarInputs.REL_SD = orig_sd


@torch.no_grad()
def step_dynamics_e106_mps(
    ext, rec_mps, cells, g_pv_t, g_pv_a, n_steps,
    w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
    mossy=None, facilitation=None, ffi=None, ffi_from=1, mossy_single=None,
    count_from=0, ablate_athorny=False, trace_masks=None,
):
    """Exact 1-pole Bazelot (2 ms / 6.9 ms) dynamics matching e91/e99, with optional
    per-step trace logging of out_T, out_A, active_T, active_A, inh_T, inh_A.
    """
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
    wat = float(w_at)
    wta = float(w_ta)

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

    trace = None
    if trace_masks is not None:
        t_masks_d = {k: v.to(dev) for k, v in trace_masks.items()}
        trace = {
            "t_ms": [round(k * dt, 1) for k in range(n_steps)],
            **{
                k: {"out_T": [], "out_A": [], "active_T": [], "active_A": [], "inh_T": [], "inh_A": []}
                for k in trace_masks
            },
        }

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
        inh_pv_t = keep_ipsc * inh_pv_t + (1.0 - keep_ipsc) * g_t * (out_T + wat * out_A)
        inh_pv_a = keep_ipsc * inh_pv_a + (1.0 - keep_ipsc) * g_a * (out_A + wta * out_T)

        inh_cell = torch.where(thorny_d[None, :], inh_pv_t, inh_pv_a)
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
            since = torch.where(whole > 0, torch.zeros_like(since), since)
            left = torch.where(left > 0, left - 1, left)
        if beta is not None:
            w = adapt_keep * w + beta * rate_now * per_step
        if k >= count_from:
            spikes = spikes + rate_now * per_step
        r = new
        out = rate_now * out_win

        if trace is not None:
            oT_now = (out * t_mask).sum(dim=1)
            oA_now = (out * a_mask).sum(dim=1)
            aT_now = ((rate_now > 0).float() * t_mask).sum(dim=1)
            aA_now = ((rate_now > 0).float() * a_mask).sum(dim=1)
            iT_now = inh_pv_t[:, 0]
            iA_now = inh_pv_a[:, 0]
            for mk, mbool in t_masks_d.items():
                trace[mk]["out_T"].append(round(oT_now[mbool].mean().item(), 3))
                trace[mk]["out_A"].append(round(oA_now[mbool].mean().item(), 3))
                trace[mk]["active_T"].append(round(aT_now[mbool].mean().item(), 2))
                trace[mk]["active_A"].append(round(aA_now[mbool].mean().item(), 2))
                trace[mk]["inh_T"].append(round(iT_now[mbool].mean().item(), 4))
                trace[mk]["inh_A"].append(round(iA_now[mbool].mean().item(), 4))

        if k + 1 < n_steps:
            delta = out - used
            if delta.abs().max().item() > out_tol:
                R = R + rec_mps.full(delta)
                used = out.clone()

    joined = (spikes >= 1.0 - 1e-6).cpu()
    return (joined, trace) if trace is not None else joined


# ---------------------------------------------------------------------------
# PART D: Dentate gyrus study-test Arc overlaps across the 4-step DG ladder
# ---------------------------------------------------------------------------
def run_part_D(out, pairs):
    from trisynapsnet.model import entorhinal as ec
    print("\n================ E106 PART D: DG STUDY-TEST OVERLAPS ================")
    partD = out.setdefault("partD_dg_overlaps", {})

    def dg_metrics(li, dg_s, dg_t):
        ty = li.lst["types"]
        src = li.lst["paired"]
        rep = (ty == 0) & (src >= 0)
        lure = (ty == 1) & (src >= 0)
        foil = (ty == 2)
        n_st = dg_s.shape[0]

        def avg_phi(X_t, X_s, mask, use_src=True):
            idxs = torch.nonzero(mask).flatten().tolist()
            vals = [ec.pair_score(X_t[k], X_s[int(src[k])] if use_src else X_s[k % n_st]) for k in idxs]
            vals = [v for v in vals if not math.isnan(v)]
            return sum(vals) / max(1, len(vals))

        p_rep_dg = avg_phi(dg_t, dg_s, rep, True)
        p_lure_dg = avg_phi(dg_t, dg_s, lure, True)
        p_foil_dg = avg_phi(dg_t, dg_s, foil, False)
        dg_rel = (p_lure_dg - p_foil_dg) / max(p_rep_dg - p_foil_dg, 1e-6)

        p_rep_ec = avg_phi(li.test, li.study, rep, True)
        p_lure_ec = avg_phi(li.test, li.study, lure, True)
        p_foil_ec = avg_phi(li.test, li.study, foil, False)
        ec_rel = (p_lure_ec - p_foil_ec) / max(p_rep_ec - p_foil_ec, 1e-6)

        return {
            "gc_study_active": round(dg_s.sum(1).mean().item(), 1),
            "gc_test_active": round(dg_t.sum(1).mean().item(), 1),
            "phi_rep_DG": round(p_rep_dg, 4),
            "phi_lure_DG": round(p_lure_dg, 4),
            "phi_foil_DG": round(p_foil_dg, 4),
            "dg_rel": round(dg_rel, 4),
            "ec_rel": round(ec_rel, 4),
            "dg_keep": round(dg_rel / max(ec_rel, 1e-6), 4),
        }

    for cond in CONDS:
        u_tag = cond.split("_")[0]
        for s in SEEDS:
            li = make_inputs(cond, "background", s, 0, pairs, R_val=0.80, load=128)
            steps = [
                ("StreamDG_600", lambda: (
                    rc.StreamDG(inp.N_UNITS, 30000, 600, seed=s), "global"
                )),
                ("DaleRandom40", lambda: (
                    e104.DaleRandom40DG(inp.N_UNITS, 30000, deg=40, log_sd=1.0, seed=s), "global"
                )),
                ("Dale4x10_global", lambda: (
                    e92.DaleConvergentDG(inp.N_UNITS, 30000, 600, seed=s, d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True), "global"
                )),
                ("Dale4x10_lamellar", lambda: (
                    e92.DaleConvergentDG(inp.N_UNITS, 30000, 600, seed=s, d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True), "lamellar"
                )),
            ]
            for name, fn in steps:
                key = f"{u_tag}_{name}_s{s}"
                if key in partD:
                    continue
                dg, inh_mode = fn()
                dr_s = dg.drive(li.study)
                dr_t = dg.drive(li.test)
                if inh_mode == "global":
                    g = e104.calibrate_global_dg_gain_log(dr_s, target=600.0) if name == "StreamDG_600" else e103.calibrate_global_dg_gain(dr_s, target=600.0)
                    dg_s = fd.dg_inhibition(dr_s, g)
                    dg_t = fd.dg_inhibition(dr_t, g)
                else:
                    g, _, _ = e93.calibrate_lamellar_dg_gain(dg, li.study, N_LAM)
                    dg_s = e93.lamellar_dg_inhibition(dr_s, g, N_LAM, 0)
                    dg_t = e93.lamellar_dg_inhibition(dr_t, g, N_LAM, 0)
                m = dg_metrics(li, dg_s, dg_t)
                m.update({"net_seed": s, "cond": cond, "step": name, "dg_gain": g})
                partD[key] = m
                print(f"  [D] {key:26s} | phi_DG={m['phi_rep_DG']:.3f}/{m['phi_lure_DG']:.3f}/{m['phi_foil_DG']:.3f} | dg_keep={m['dg_keep']:.3f} | gc={m['gc_study_active']:.0f}", flush=True)
            save_json(OUT_CD, out)


# ---------------------------------------------------------------------------
# PART C: Insulation PP confound (0.56x athorny PP) + saved 0-150 ms traces
# ---------------------------------------------------------------------------
def run_part_C(out, s_set, pairs, dev):
    print("\n================ E106 PART C: INSULATION PP CONFOUND & TRACES ================")
    partC = out.setdefault("partC_pp_confound", {})
    traces = out.setdefault("partC_traces_074", {})

    # Variants to test on matched 0.56x PP (plus trace capture on 0.74)
    # (label, arm_list, target_k, pp_ath_scale, inh_scale_ath, mode)
    # mode in {"single_pool", "two_layer", "ablate_ath"}
    specs = [
        ("single430_pp056_inh183", ["0.74", "control"], 430, e99.PP_ATH_CUI, float(fd.ATHORNY_INHIBITION), "single_pool"),
        ("single364_pp056_inh183", ["0.74", "control"], 364, e99.PP_ATH_CUI, float(fd.ATHORNY_INHIBITION), "single_pool"),
        ("single364_pp056_inh100", ["0.74", "control"], 364, e99.PP_ATH_CUI, 1.0, "single_pool"),
    ]
    trace_specs = [
        ("single364_pp100_inh183", 364, 1.0, float(fd.ATHORNY_INHIBITION), "single_pool"),
        ("single364_pp056_inh183", 364, e99.PP_ATH_CUI, float(fd.ATHORNY_INHIBITION), "single_pool"),
        ("single364_pp056_inh100", 364, e99.PP_ATH_CUI, 1.0, "single_pool"),
        ("twolay_watson_pp056", 430, e99.PP_ATH_CUI, None, "two_layer"),
        ("ablate364_pp056", 364, e99.PP_ATH_CUI, None, "ablate_ath"),
    ]

    for cond in CONDS:
        u_tag = cond.split("_")[0]
        for s in SEEDS:
            t_seed = time.time()
            # Check if anything for this (cond, seed) is missing
            need_any = False
            for lbl, arms, _, _, _, _ in specs:
                for arm in arms:
                    if f"{u_tag}_{lbl}_{arm}_bg_s{s}" not in partC or f"{u_tag}_{lbl}_{arm}_eval_s{s}" not in partC:
                        need_any = True
            for tlbl, _, _, _, _ in trace_specs:
                if f"{u_tag}_{tlbl}_s{s}" not in traces:
                    need_any = True
            if not need_any:
                continue

            li_bg = make_inputs(cond, "background", s, 0, pairs, R_val=0.80, load=128)
            li_ev = make_inputs(cond, "eval", s, 0, pairs, R_val=0.80, load=128)
            dg = e92.DaleConvergentDG(inp.N_UNITS, 30000, 600, seed=s,
                                      d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)
            dg_gain, _, _ = e93.calibrate_lamellar_dg_gain(dg, li_bg.study, N_LAM)

            def prep_split(li):
                dr_s, dr_t = dg.drive(li.study), dg.drive(li.test)
                dg_s = e93.lamellar_dg_inhibition(dr_s, dg_gain, N_LAM, 0)
                dg_t = e93.lamellar_dg_inhibition(dr_t, dg_gain, N_LAM, 0)
                bs, bt = e96.drive_burst_mask(dr_s, dg_s), e96.drive_burst_mask(dr_t, dg_t)
                return dg_s, dg_t, bs, bt

            dg_s_bg, dg_t_bg, bs_bg, bt_bg = prep_split(li_bg)
            dg_s_ev, dg_t_ev, bs_ev, bt_ev = prep_split(li_ev)

            mossy = e93.LamellarMossyFibres(30000, N_FULL, in_degree=280, seed=s, n_lam=N_LAM)
            pp_idx = e96.wire_perforant_idx(N_FULL, inp.N_UNITS, s, in_degree=e96.PP_DEGREE)
            exc_s_bg, sgl_s_bg, ffi_s_bg, thorny, theta = fd.study_parts(s_set, N_FULL, mossy, dg_s_bg, s, bs_bg)
            S = fd.recurrent_scale(N_FULL, thorny, fd.WATSON_RATES, s).float()
            W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)
            f_st = fd.ach_at(s_set, "study")
            mask = thorny.float()[None, :]

            # Shared recall mossy parts for bg & eval
            exc_t_bg, sgl_t_bg = fd.mossy_excitation(mossy, dg_t_bg, bt_bg, s_set["mossy"], mask)
            ffi_t_bg = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t_bg) * mask, s_set["ffi"], s_set["spread"], thorny)
            exc_s_ev, sgl_s_ev = fd.mossy_excitation(mossy, dg_s_ev, bs_ev, s_set["mossy"] * f_st["mossy"], mask)
            ffi_s_ev = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_s_ev) * mask, s_set["ffi"] * f_st["ffi"], s_set["spread"], thorny)
            exc_t_ev, sgl_t_ev = fd.mossy_excitation(mossy, dg_t_ev, bt_ev, s_set["mossy"], mask)
            ffi_t_ev = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t_ev) * mask, s_set["ffi"], s_set["spread"], thorny)

            act_s_bg, act_t_bg = (li_bg.study > 0), (li_bg.test > 0)
            act_s_ev, act_t_ev = (li_ev.study > 0), (li_ev.test > 0)
            pp_s_bg_raw = e96.compute_perforant_drive(act_s_bg, pp_idx, pp_pot=None, dev=dev) * f_st["pp"]
            pp_s_ev_raw = e96.compute_perforant_drive(act_s_ev, pp_idx, pp_pot=None, dev=dev) * f_st["pp"]

            cells_st = fd.make_cells(s_set, theta, thorny, phase="study")
            cells_rec = fd.make_cells(s_set, theta, thorny, phase="recall")
            n_st_steps = fd.steps_of(fd.STUDY_WINDOW_MS)
            n_rec_steps = fd.steps_of(150.0)
            cf_rec = fd.steps_of(94.0)
            ffi_from = fd.steps_of(fd.FFI_DELAY_MS)
            rec_st_mps = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)

            # Build helper for one full (mode, pp_ath, inh_scale_ath, target_k, arm) run
            def run_config(lbl, arm, target_k, pp_ath, inh_sc, mode, capture_trace=False):
                pp_vec = torch.where(thorny, torch.tensor(1.0), torch.tensor(float(pp_ath)))[None, :]
                pp_s_bg = pp_s_bg_raw * pp_vec
                pp_s_ev = pp_s_ev_raw * pp_vec

                if mode == "single_pool":
                    w_at, w_ta, ablate = 1.0, 1.0, False
                    def run_st(g):
                        return step_dynamics_e106_mps(
                            pp_s_bg, rec_st_mps, cells_st, g, g * inh_sc, n_st_steps,
                            w_at=1.0, w_ta=1.0, mossy=exc_s_bg, facilitation=fd.FACILITATION,
                            ffi=ffi_s_bg, ffi_from=ffi_from, mossy_single=sgl_s_bg,
                        ).float()
                    g_st = e99.bisect_1d(lambda g: run_st(g).sum(1).mean().item(), target_k, 0.35, 1.5, steps=15, tol=2.0)
                    st_gains = (g_st, g_st * inh_sc)
                    stored_bg = run_st(g_st)
                    stored_ev = step_dynamics_e106_mps(
                        pp_s_ev, rec_st_mps, cells_st, g_st, g_st * inh_sc, n_st_steps,
                        w_at=1.0, w_ta=1.0, mossy=exc_s_ev, facilitation=fd.FACILITATION,
                        ffi=ffi_s_ev, ffi_from=ffi_from, mossy_single=sgl_s_ev,
                    ).float()
                elif mode == "two_layer":
                    w_at, w_ta, ablate = e99.W_AT_WATSON, e99.W_TA_WATSON, False
                    def run_st_2(gt, ga):
                        return step_dynamics_e106_mps(
                            pp_s_bg, rec_st_mps, cells_st, gt, ga, n_st_steps,
                            w_at=w_at, w_ta=w_ta, mossy=exc_s_bg, facilitation=fd.FACILITATION,
                            ffi=ffi_s_bg, ffi_from=ffi_from, mossy_single=sgl_s_bg,
                        ).float()
                    gt_st, ga_st = e99.calibrate_two_pool_alternating(run_st_2, thorny, e99.TGT_TH, e99.TGT_ATH, 0.62, 0.54)
                    st_gains = (gt_st, ga_st)
                    stored_bg = run_st_2(gt_st, ga_st)
                    stored_ev = step_dynamics_e106_mps(
                        pp_s_ev, rec_st_mps, cells_st, gt_st, ga_st, n_st_steps,
                        w_at=w_at, w_ta=w_ta, mossy=exc_s_ev, facilitation=fd.FACILITATION,
                        ffi=ffi_s_ev, ffi_from=ffi_from, mossy_single=sgl_s_ev,
                    ).float()
                else:  # ablate_ath
                    w_at, w_ta, ablate = 0.0, 0.0, True
                    def run_st_ab(g):
                        return step_dynamics_e106_mps(
                            pp_s_bg, rec_st_mps, cells_st, g, g, n_st_steps,
                            w_at=0.0, w_ta=0.0, mossy=exc_s_bg, facilitation=fd.FACILITATION,
                            ffi=ffi_s_bg, ffi_from=ffi_from, mossy_single=sgl_s_bg, ablate_athorny=True,
                        ).float()
                    g_st = e99.bisect_1d(lambda g: run_st_ab(g).sum(1).mean().item(), target_k, 0.35, 1.5, steps=15, tol=2.0)
                    st_gains = (g_st, g_st)
                    stored_bg = run_st_ab(g_st)
                    stored_ev = step_dynamics_e106_mps(
                        pp_s_ev, rec_st_mps, cells_st, g_st, g_st, n_st_steps,
                        w_at=0.0, w_ta=0.0, mossy=exc_s_ev, facilitation=fd.FACILITATION,
                        ffi=ffi_s_ev, ffi_from=ffi_from, mossy_single=sgl_s_ev, ablate_athorny=True,
                    ).float()

                # Potentiate bg and eval independently
                gen_bg = torch.Generator().manual_seed(rc.derive("e106C bg", s, lbl, cond, arm))
                W_bg, _, _ = e94.build_weights_and_P(arm, S, stored_bg, gen_bg, e96.REC_LTP)
                pp_pot_bg = e96.potentiate_perforant_plateau(stored_bg, act_s_bg, pp_idx, s, p=e96.PLATEAU_P, f=e96.EVENT_F)
                pp_t_bg = e96.compute_perforant_drive(act_t_bg, pp_idx, pp_pot=pp_pot_bg, pp_ltp=e96.PP_LTP, dev=dev) * pp_vec
                del pp_pot_bg
                rec_bg = mps_accel.MPSRecurrent(W_bg, dev=dev)

                t_masks = None
                if capture_trace:
                    ty = li_bg.lst["types"]
                    t_masks = {"repeat": (ty == 0), "lure": (ty == 1), "foil": (ty == 2)}

                if mode == "single_pool":
                    def run_rec(g):
                        return step_dynamics_e106_mps(
                            pp_t_bg, rec_bg, cells_rec, g, g * inh_sc, n_rec_steps,
                            w_at=1.0, w_ta=1.0, mossy=exc_t_bg, facilitation=fd.FACILITATION,
                            ffi=ffi_t_bg, ffi_from=ffi_from, mossy_single=sgl_t_bg, count_from=cf_rec,
                        ).float()
                    g_rec = e99.bisect_1d(lambda g: run_rec(g).sum(1).mean().item(), target_k, 0.8, 4.5, steps=15, tol=2.0)
                    rec_gains = (g_rec, g_rec * inh_sc)
                elif mode == "two_layer":
                    def run_rec_2(gt, ga):
                        return step_dynamics_e106_mps(
                            pp_t_bg, rec_bg, cells_rec, gt, ga, n_rec_steps,
                            w_at=w_at, w_ta=w_ta, mossy=exc_t_bg, facilitation=fd.FACILITATION,
                            ffi=ffi_t_bg, ffi_from=ffi_from, mossy_single=sgl_t_bg, count_from=cf_rec,
                        ).float()
                    gt_r, ga_r = e99.calibrate_two_pool_alternating(run_rec_2, thorny, e99.TGT_TH, e99.TGT_ATH, 1.5, 1.2)
                    rec_gains = (gt_r, ga_r)
                else:
                    def run_rec_ab(g):
                        return step_dynamics_e106_mps(
                            pp_t_bg, rec_bg, cells_rec, g, g, n_rec_steps,
                            w_at=0.0, w_ta=0.0, mossy=exc_t_bg, facilitation=fd.FACILITATION,
                            ffi=ffi_t_bg, ffi_from=ffi_from, mossy_single=sgl_t_bg, count_from=cf_rec, ablate_athorny=True,
                        ).float()
                    g_rec = e99.bisect_1d(lambda g: run_rec_ab(g).sum(1).mean().item(), target_k, 0.8, 4.5, steps=15, tol=2.0)
                    rec_gains = (g_rec, g_rec)

                res_bg = step_dynamics_e106_mps(
                    pp_t_bg, rec_bg, cells_rec, rec_gains[0], rec_gains[1], n_rec_steps,
                    w_at=w_at, w_ta=w_ta, mossy=exc_t_bg, facilitation=fd.FACILITATION,
                    ffi=ffi_t_bg, ffi_from=ffi_from, mossy_single=sgl_t_bg, count_from=cf_rec,
                    ablate_athorny=ablate, trace_masks=t_masks,
                )
                if capture_trace:
                    J_bg, tr_bg = res_bg[0].float(), res_bg[1]
                else:
                    J_bg, tr_bg = res_bg.float(), None

                m_bg = e103.thorny_and_full_metrics(li_bg, J_bg, stored_bg, thorny, cond)
                m_bg.update({
                    "net_seed": s, "cond": cond, "arm": arm, "label": lbl, "split": "background",
                    "pp_ath_scale": pp_ath, "inh_scale_ath": inh_sc, "study_gains": list(st_gains), "recall_gains": list(rec_gains),
                })
                del rec_bg, W_bg, pp_t_bg
                if dev.type == "mps":
                    torch.mps.empty_cache()

                # Zero-refit held-out eval0
                gen_ev = torch.Generator().manual_seed(rc.derive("e106C ev", s, lbl, cond, arm))
                W_ev, _, _ = e94.build_weights_and_P(arm, S, stored_ev, gen_ev, e96.REC_LTP)
                pp_pot_ev = e96.potentiate_perforant_plateau(stored_ev, act_s_ev, pp_idx, s, p=e96.PLATEAU_P, f=e96.EVENT_F)
                pp_t_ev = e96.compute_perforant_drive(act_t_ev, pp_idx, pp_pot=pp_pot_ev, pp_ltp=e96.PP_LTP, dev=dev) * pp_vec
                del pp_pot_ev
                rec_ev = mps_accel.MPSRecurrent(W_ev, dev=dev)
                J_ev = step_dynamics_e106_mps(
                    pp_t_ev, rec_ev, cells_rec, rec_gains[0], rec_gains[1], n_rec_steps,
                    w_at=w_at, w_ta=w_ta, mossy=exc_t_ev, facilitation=fd.FACILITATION,
                    ffi=ffi_t_ev, ffi_from=ffi_from, mossy_single=sgl_t_ev, count_from=cf_rec,
                    ablate_athorny=ablate,
                ).float()
                m_ev = e103.thorny_and_full_metrics(li_ev, J_ev, stored_ev, thorny, cond)
                m_ev.update({
                    "net_seed": s, "cond": cond, "arm": arm, "label": lbl, "split": "eval",
                    "pp_ath_scale": pp_ath, "inh_scale_ath": inh_sc, "study_gains": list(st_gains), "recall_gains": list(rec_gains),
                })
                del rec_ev, W_ev, pp_t_ev
                if dev.type == "mps":
                    torch.mps.empty_cache()
                return m_bg, m_ev, tr_bg

            # 1) Run matched-PP single_pool confound specs across 0.74 & control
            for lbl, arms, tk, pp_ath, inh_sc, mode in specs:
                for arm in arms:
                    k_bg = f"{u_tag}_{lbl}_{arm}_bg_s{s}"
                    k_ev = f"{u_tag}_{lbl}_{arm}_eval_s{s}"
                    k_tr = f"{u_tag}_{lbl}_s{s}"
                    want_tr = (arm == "0.74") and (k_tr not in traces)
                    if k_bg in partC and k_ev in partC and not want_tr:
                        continue
                    m_bg, m_ev, tr_bg = run_config(lbl, arm, tk, pp_ath, inh_sc, mode, capture_trace=want_tr)
                    partC[k_bg] = m_bg
                    partC[k_ev] = m_ev
                    if want_tr and tr_bg is not None:
                        traces[k_tr] = tr_bg
                    print(
                        f"  [C] {k_bg:36s} | keepT={m_bg['keep_ratio_act_T']:.3f} (ev {m_ev['keep_ratio_act_T']:.3f}) "
                        f"| phiT={m_bg['phi_repeat_T']:.3f}/{m_bg['phi_lure_T']:.3f} | T={m_bg['joined_T']:.0f} A={m_bg['joined_A']:.0f}",
                        flush=True,
                    )
                    save_json(OUT_CD, out)

            # 2) Capture remaining 0.74 traces (single364_pp100, twolay_watson, ablate364)
            for tlbl, tk, pp_ath, inh_sc, mode in trace_specs:
                k_tr = f"{u_tag}_{tlbl}_s{s}"
                if k_tr in traces:
                    continue
                m_bg, m_ev, tr_bg = run_config(tlbl, "0.74", tk, pp_ath, inh_sc, mode, capture_trace=True)
                traces[k_tr] = tr_bg
                partC[f"{u_tag}_{tlbl}_0.74_bg_s{s}"] = m_bg
                partC[f"{u_tag}_{tlbl}_0.74_eval_s{s}"] = m_ev
                pk_oA = max(tr_bg["lure"]["out_A"])
                pk_t = tr_bg["t_ms"][tr_bg["lure"]["out_A"].index(pk_oA)]
                pk_aA = max(tr_bg["lure"]["active_A"])
                print(
                    f"  [C-tr] {k_tr:28s} | keepT={m_bg['keep_ratio_act_T']:.3f} | "
                    f"peak lure out_A={pk_oA:.1f} at t={pk_t:.0f}ms (active_A={pk_aA:.0f})",
                    flush=True,
                )
                save_json(OUT_CD, out)

            del rec_st_mps, W0, S, dg, mossy, pp_idx, pp_s_bg_raw, pp_s_ev_raw
            if dev.type == "mps":
                torch.mps.empty_cache()
            print(f"  [C] Finished {u_tag} seed {s} in {time.time() - t_seed:.1f}s", flush=True)


def calibrate_two_pool_fast(run_fn, thorny, tgt_t=e99.TGT_TH, tgt_a=e99.TGT_ATH,
                            g_t0=1.5, g_a0=1.2, warm=False):
    """Exact same convergence targets as e99.calibrate_two_pool_alternating (|nt-364|<=8, |na-66|<=4),
    with a tighter initial bracket when warm-started from an adjacent potentiation level."""
    t_f = thorny.float()[None, :]
    a_f = (~thorny).float()[None, :]
    g_t, g_a = float(g_t0), float(g_a0)
    best = (1e9, g_t, g_a)
    if warm:
        J0 = run_fn(g_t, g_a)
        nt0 = (J0 * t_f).sum(1).mean().item()
        na0 = (J0 * a_f).sum(1).mean().item()
        if abs(nt0 - tgt_t) <= 8.0 and abs(na0 - tgt_a) <= 4.0:
            return round(g_t, 6), round(g_a, 6)
        if nt0 >= 100 and na0 >= 10:
            best = (abs(nt0 - tgt_t) / tgt_t + abs(na0 - tgt_a) / tgt_a, g_t, g_a)
    for rnd in range(6):
        span = (1.25 if warm else 1.5) if rnd == 0 else 1.2
        steps = 8 if (warm and rnd == 0) else (10 if rnd < 2 else 8)
        g_t = e99.bisect_1d(
            lambda gt: (run_fn(gt, g_a) * t_f).sum(1).mean().item(),
            tgt_t, g_t / span, g_t * span, steps=steps, tol=4.0,
        )
        g_a = e99.bisect_1d(
            lambda ga: (run_fn(g_t, ga) * a_f).sum(1).mean().item(),
            tgt_a, g_a / span, g_a * span, steps=steps, tol=2.0,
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


# ---------------------------------------------------------------------------
# PARTS A & B: Two-layer CA3 potentiation x R x u sweep (+ windows & loads)
# ---------------------------------------------------------------------------
def run_threshold_sweep(out_path, load, windows, s_set, pairs, dev, tag):
    out = load_json(out_path, {
        "experiment": f"e106_{tag}",
        "protocol_commit": "a2c61a7",
        "N": N_FULL,
        "load": load,
        "windows_ms": windows,
        "runs": {},
    })
    runs = out["runs"]
    print(f"\n================ E106 {tag} (LOAD={load}, windows={windows}) ================")

    for cond in CONDS:
        u_tag = cond.split("_")[0]
        for R_val in R_VALS:
            r_tag = f"R{R_val:.2f}"
            for s in SEEDS:
                # Check if all (arm, window) done for this (cond, R, seed)
                need_any = False
                for arm in ARMS:
                    for win in windows:
                        if (f"{u_tag}_{r_tag}_{arm}_w{win}_bg_s{s}" not in runs
                                or f"{u_tag}_{r_tag}_{arm}_w{win}_eval_s{s}" not in runs):
                            need_any = True
                if not need_any:
                    continue

                t0 = time.time()
                li_bg = make_inputs(cond, "background", s, 0, pairs, R_val=R_val, load=load)
                li_ev = make_inputs(cond, "eval", s, 0, pairs, R_val=R_val, load=load)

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
                ffi_from = fd.steps_of(fd.FFI_DELAY_MS)
                rec_st_mps = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)

                # Calibrate study_gains ONCE per (seed, u, R, load) on bg0, freeze for eval0
                def run_st(gt, ga):
                    return step_dynamics_e106_mps(
                        pp_s_bg, rec_st_mps, cells_st, gt, ga, n_st_steps,
                        w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
                        mossy=exc_s_bg, facilitation=fd.FACILITATION,
                        ffi=ffi_s_bg, ffi_from=ffi_from, mossy_single=sgl_s_bg,
                    ).float()

                gt_st, ga_st = e99.calibrate_two_pool_alternating(run_st, thorny, e99.TGT_TH, e99.TGT_ATH, 0.62, 0.54)
                stored_bg = run_st(gt_st, ga_st)
                stored_ev = step_dynamics_e106_mps(
                    pp_s_ev, rec_st_mps, cells_st, gt_st, ga_st, n_st_steps,
                    w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
                    mossy=exc_s_ev, facilitation=fd.FACILITATION,
                    ffi=ffi_s_ev, ffi_from=ffi_from, mossy_single=sgl_s_ev,
                ).float()
                del rec_st_mps, W0, pp_s_bg, pp_s_ev, exc_s_bg, sgl_s_bg, ffi_s_bg, exc_s_ev, sgl_s_ev, ffi_s_ev
                if dev.type == "mps":
                    torch.mps.empty_cache()

                # Precompute recall PP (potentiated once from stored_bg / stored_ev) & mossy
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

                # Sweep all 6 plasticity arms reusing S, stored_bg, stored_ev, pp_t, mossy!
                prev_gt, prev_ga = 1.5, 1.2
                have_warm = False
                for arm in ARMS:
                    need_wins = [
                        w for w in windows
                        if (f"{u_tag}_{r_tag}_{arm}_w{w}_bg_s{s}" not in runs
                            or f"{u_tag}_{r_tag}_{arm}_w{w}_eval_s{s}" not in runs)
                    ]
                    if not need_wins:
                        # Seed warm-start from existing run if present
                        ref = runs.get(f"{u_tag}_{r_tag}_{arm}_w{windows[0]}_bg_s{s}")
                        if ref and "recall_gains" in ref:
                            prev_gt, prev_ga = ref["recall_gains"]
                            have_warm = True
                        continue

                    gen_bg = torch.Generator().manual_seed(rc.derive("e106A bg", s, cond, r_tag, load, arm))
                    W_bg, _, _ = e94.build_weights_and_P(arm, S, stored_bg, gen_bg, e96.REC_LTP)
                    d_bg = e81.separation(W_bg, stored_bg, thorny)
                    rec_bg = mps_accel.MPSRecurrent(W_bg, dev=dev)

                    win_gains = {}
                    for win in need_wins:
                        n_rec = fd.steps_of(float(win))
                        cf = fd.steps_of(float(win) - float(fd.STUDY_WINDOW_MS))
                        def run_rec_bg(gt, ga, n_rec=n_rec, cf=cf):
                            return step_dynamics_e106_mps(
                                pp_t_bg, rec_bg, cells_rec, gt, ga, n_rec,
                                w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
                                mossy=exc_t_bg, facilitation=fd.FACILITATION,
                                ffi=ffi_t_bg, ffi_from=ffi_from, mossy_single=sgl_t_bg, count_from=cf,
                            ).float()
                        gt_r, ga_r = calibrate_two_pool_fast(
                            run_rec_bg, thorny, e99.TGT_TH, e99.TGT_ATH, prev_gt, prev_ga, warm=have_warm
                        )
                        prev_gt, prev_ga = gt_r, ga_r
                        have_warm = True
                        win_gains[win] = (gt_r, ga_r)
                        J_bg = run_rec_bg(gt_r, ga_r)
                        m_bg = e103.thorny_and_full_metrics(li_bg, J_bg, stored_bg, thorny, cond)
                        m_bg.update({
                            "net_seed": s, "cond": cond, "R": R_val, "arm": arm, "load": load, "window_ms": win,
                            "split": "background", "d_measured": None if math.isnan(d_bg) else round(d_bg, 2),
                            "study_gains": [gt_st, ga_st], "recall_gains": [gt_r, ga_r],
                        })
                        runs[f"{u_tag}_{r_tag}_{arm}_w{win}_bg_s{s}"] = m_bg

                    del rec_bg, W_bg
                    if dev.type == "mps":
                        torch.mps.empty_cache()

                    # Held-out eval0 with frozen study_gains and frozen recall_gains
                    gen_ev = torch.Generator().manual_seed(rc.derive("e106A ev", s, cond, r_tag, load, arm))
                    W_ev, _, _ = e94.build_weights_and_P(arm, S, stored_ev, gen_ev, e96.REC_LTP)
                    d_ev = e81.separation(W_ev, stored_ev, thorny)
                    rec_ev = mps_accel.MPSRecurrent(W_ev, dev=dev)

                    for win in need_wins:
                        n_rec = fd.steps_of(float(win))
                        cf = fd.steps_of(float(win) - float(fd.STUDY_WINDOW_MS))
                        gt_r, ga_r = win_gains[win]
                        J_ev = step_dynamics_e106_mps(
                            pp_t_ev, rec_ev, cells_rec, gt_r, ga_r, n_rec,
                            w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
                            mossy=exc_t_ev, facilitation=fd.FACILITATION,
                            ffi=ffi_t_ev, ffi_from=ffi_from, mossy_single=sgl_t_ev, count_from=cf,
                        ).float()
                        m_ev = e103.thorny_and_full_metrics(li_ev, J_ev, stored_ev, thorny, cond)
                        m_ev.update({
                            "net_seed": s, "cond": cond, "R": R_val, "arm": arm, "load": load, "window_ms": win,
                            "split": "eval", "d_measured": None if math.isnan(d_ev) else round(d_ev, 2),
                            "study_gains": [gt_st, ga_st], "recall_gains": [gt_r, ga_r],
                        })
                        runs[f"{u_tag}_{r_tag}_{arm}_w{win}_eval_s{s}"] = m_ev
                        if win == windows[0] or win in (100, 200):
                            m_bg = runs[f"{u_tag}_{r_tag}_{arm}_w{win}_bg_s{s}"]
                            print(
                                f"  [{tag}] {u_tag} {r_tag} {arm:7s} w{win:3d} s{s} | "
                                f"rep={m_bg['exact_copy_overlap']:.3f} (ev {m_ev['exact_copy_overlap']:.3f}) | "
                                f"repT={m_ev['exact_overlap_T']:.3f} | phi={m_ev['phi_repeat']:.3f}/{m_ev['phi_lure']:.3f}/{m_ev['phi_foil']:.3f} | "
                                f"keepT={m_ev['keep_ratio_act_T']:.3f}",
                                flush=True,
                            )

                    del rec_ev, W_ev
                    if dev.type == "mps":
                        torch.mps.empty_cache()
                    save_json(out_path, out)

                del S, pp_t_bg, pp_t_ev, exc_t_bg, sgl_t_bg, ffi_t_bg, exc_t_ev, sgl_t_ev, ffi_t_ev
                if dev.type == "mps":
                    torch.mps.empty_cache()
                print(f"  [{tag}] Done {u_tag} {r_tag} s{s} in {time.time() - t0:.1f}s", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", required=True, choices=["CD", "A", "B_win", "B_load64", "B_load256"])
    ap.add_argument("--threads", type=int, default=6)
    args = ap.parse_args()

    torch.set_num_threads(args.threads)
    dev = mps_accel.get_device()
    print(f"E106 part={args.part} | device={dev} | threads={args.threads}", flush=True)
    s_set = e96.get_base_setting()
    pairs = inp.mst_pairs()

    if args.part == "CD":
        out = load_json(OUT_CD, {"experiment": "e106_partCD", "protocol_commit": "a2c61a7", "N": N_FULL})
        run_part_D(out, pairs)
        run_part_C(out, s_set, pairs, dev)
        save_json(OUT_CD, out)
        print("E106 Part CD complete!", flush=True)
    elif args.part == "A":
        run_threshold_sweep(OUT_A, load=128, windows=[150], s_set=s_set, pairs=pairs, dev=dev, tag="A_L128")
        print("E106 Part A complete!", flush=True)
    elif args.part == "B_win":
        run_threshold_sweep(OUT_BWIN, load=128, windows=[100, 200], s_set=s_set, pairs=pairs, dev=dev, tag="B_win")
        print("E106 Part B_win complete!", flush=True)
    elif args.part == "B_load64":
        run_threshold_sweep(OUT_L64, load=64, windows=[150], s_set=s_set, pairs=pairs, dev=dev, tag="B_L64")
        print("E106 Part B_load64 complete!", flush=True)
    elif args.part == "B_load256":
        run_threshold_sweep(OUT_L256, load=256, windows=[150], s_set=s_set, pairs=pairs, dev=dev, tag="B_L256")
        print("E106 Part B_load256 complete!", flush=True)


if __name__ == "__main__":
    main()
