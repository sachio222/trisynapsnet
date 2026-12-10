"""E107 (docs/e107_protocol.md, pre-registered commit 9e75233):
  Part 1 (1b): Smooth 20 ms linear cue ramp (eliminating t=0 zero-inhibition step burst)
               testing single364_pp056 (s_A=1.83 and s_A=1.00), two_layer (Watson), and
               ablate364 at u=0.07, R=0.80, {0.74, control}, 5 seeds, bg0 + eval0,
               saving full 0-150 ms per-step traces.
  Part 2 (incl. 1a): Unified smooth 20 ms ramp sweep of ensemble share potentiated
               (p in {0.30, 0.50, 0.70, 0.90, 1.00} at +78%, f=0.0785) AND uniform LTP
               (+5%, +10%, +15%, +20%, +35%, +50%, +74%) across u in {0.07, 0.19} x
               R in {0.80, 0.67} x 5 seeds, LOAD=128, 150 ms, bg0 + frozen held-out eval0.
  Part 3: Unconfounded 40-input signed DG controls (SignedRandom40_gauss and
               SignedRandom40_lognorm) vs StreamDG_600, DaleRandom40, Dale4x10_global at
               u in {0.07, 0.19}, R=0.80, 600 active GCs, 5 seeds (both direct DG Arc
               overlaps AND downstream single-pool CA3 under smooth 20 ms onset for
               +74% and control).

Usage:
    python -I scripts/e107_onset_spread_dg.py --part all --threads 6
    python -I scripts/e107_onset_spread_dg.py --part P1 --threads 6
    python -I scripts/e107_onset_spread_dg.py --part P2 --threads 6
    python -I scripts/e107_onset_spread_dg.py --part P3 --threads 6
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
import e106_threshold_and_confound as e106  # noqa: E402

torch, fd, inp, rc = e99.torch, e99.fd, e99.inp, e99.rc
mps_accel = e99.mps_accel
e96, e94, e93, e92, e81 = e99.e96, e99.e94, e99.e93, e99.e92, e99.e81
b72 = e96.b72
RES = e99.RES

N_FULL = 21500
N_LAM = 10
SEEDS = [0, 1, 2, 3, 4]
CONDS = ["u0.07_T0.68", "u0.19_T0.68"]
RAMP_MS = 20.0

OUT_P1 = RES / "e107_part1_smooth_onset_N21500.json"
OUT_P2 = RES / "e107_part2_share_vs_strength_N21500.json"
OUT_P3 = RES / "e107_part3_signed40_dg_N21500.json"


def load_json(path, default):
    if path.is_file():
        return json.loads(path.read_text())
    return default


def save_json(path, obj):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, indent=1))
    tmp.replace(path)


@torch.no_grad()
def step_dynamics_e107_mps(
    ext, rec_mps, cells, g_pv_t, g_pv_a, n_steps,
    w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
    mossy=None, facilitation=None, ffi=None, ffi_from=1, mossy_single=None,
    count_from=0, ablate_athorny=False, trace_masks=None, ramp_ms=RAMP_MS,
):
    """Exact 1-pole Bazelot (2 ms / 6.9 ms) dynamics with smooth linear external cue ramp
    alpha(k) = min(1.0, (k + 1) * dt / ramp_ms) eliminating the t = 0 ms zero-inhibition burst."""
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
        alpha = min(1.0, ((k + 1) * dt) / float(ramp_ms)) if (ramp_ms and ramp_ms > 0) else 1.0
        E = R + ext_d * alpha
        if mossy_d is not None:
            if facilitation is not None:
                fk = int((k * dt) // fd.GRANULE_BURST_ISI_MS)
                E = E + mossy_d * (facilitation[min(fk, len(facilitation) - 1)] * alpha)
            else:
                E = E + mossy_d * alpha
        if mossy_s_d is not None:
            E = E + mossy_s_d * alpha
        if ffi_d is not None and ffi_from <= k:
            E = E - ffi_d * alpha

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


def build_weights_e107(spec, S, stored, gen, ltp=e96.REC_LTP):
    """Build recurrent matrix W for either share sweep ('p0.30'..'p1.00' at +78%, f=0.0785)
    or uniform strength sweep ('u0.05'..'u0.74')."""
    C = (S > 0).float()
    C.fill_diagonal_(0.0)
    W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)
    if spec.startswith("p"):
        p_val = float(spec[1:])
        P = b72.rebuild(stored, C, p_val, e96.EVENT_F, gen)
        P.fill_diagonal_(0.0)
        W = (W0 + (P * S) * ((ltp - 1.0) * fd.REC_BASE)).fill_diagonal_(0.0)
    elif spec.startswith("u"):
        T = float(spec[1:])
        co = ((stored.T @ stored) > 0).float()
        P = (co * C).fill_diagonal_(0.0)
        W = (W0 + (co * S) * (T * fd.REC_BASE)).fill_diagonal_(0.0)
    else:
        raise ValueError(f"Unknown plasticity spec: {spec}")
    return W, P, C


def bisect_1d_wide(fn, target, lo=0.05, hi=5.0, steps=16, tol=2.0):
    while fn(lo) < target and lo > 1e-4:
        hi = lo
        lo *= 0.25
    while fn(hi) > target and hi < 100.0:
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


# =============================================================================
# PART 1: Smooth 20 ms onset check of shared-vs-segregated inhibition + traces
# =============================================================================
def run_part1(s_set, pairs, dev):
    print("\n================ E107 PART 1: SMOOTH 20ms ONSET & TRACES ================")
    out = load_json(OUT_P1, {
        "experiment": "e107_part1_smooth_onset",
        "protocol_commit": "9e75233",
        "N": N_FULL,
        "ramp_ms": RAMP_MS,
        "runs": {},
        "traces": {},
    })
    runs = out["runs"]
    traces = out["traces"]
    cond = "u0.07_T0.68"
    u_tag = "u0.07"

    configs = [
        ("single364_pp056_inh183", 364, fd.ATHORNY_INHIBITION, "single_pool"),
        ("single364_pp056_inh100", 364, 1.0, "single_pool"),
        ("twolay_watson_pp056", 430, 1.0, "two_layer"),
        ("ablate364_pp056", 364, 1.0, "ablate"),
    ]
    pl_specs = [("u0.74", "0.74"), ("p0.30", "control")]

    for s in SEEDS:
        need_any = any(
            (f"{u_tag}_{lbl}_{albl}_bg_s{s}" not in runs or f"{u_tag}_{lbl}_{albl}_eval_s{s}" not in runs)
            for lbl, _, _, _ in configs for _, albl in pl_specs
        )
        if not need_any:
            continue

        t0 = time.time()
        li_bg = e106.make_inputs(cond, "background", s, 0, pairs, R_val=0.80, load=128)
        li_ev = e106.make_inputs(cond, "eval", s, 0, pairs, R_val=0.80, load=128)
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
        rec_st_mps = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)

        ty_bg = li_bg.lst["types"]
        t_masks = {"repeat": (ty_bg == 0), "lure": (ty_bg == 1), "foil": (ty_bg == 2)}

        for lbl, tk, inh_sc, mode in configs:
            w_at = e99.W_AT_WATSON if mode == "two_layer" else (0.0 if mode == "ablate" else 1.0)
            w_ta = e99.W_TA_WATSON if mode == "two_layer" else (0.0 if mode == "ablate" else 1.0)
            ablate = (mode == "ablate")

            # Calibrate study once per config
            if mode == "single_pool":
                def run_st(g):
                    return step_dynamics_e107_mps(
                        pp_s_bg, rec_st_mps, cells_st, g, g * inh_sc, n_st_steps,
                        w_at=1.0, w_ta=1.0, mossy=exc_s_bg, facilitation=fd.FACILITATION,
                        ffi=ffi_s_bg, ffi_from=ffi_from, mossy_single=sgl_s_bg,
                    ).float()
                g_st = bisect_1d_wide(lambda g: run_st(g).sum(1).mean().item(), tk, 0.2, 3.0)
                st_gains = (g_st, g_st * inh_sc)
            elif mode == "two_layer":
                def run_st_2(gt, ga):
                    return step_dynamics_e107_mps(
                        pp_s_bg, rec_st_mps, cells_st, gt, ga, n_st_steps,
                        w_at=w_at, w_ta=w_ta, mossy=exc_s_bg, facilitation=fd.FACILITATION,
                        ffi=ffi_s_bg, ffi_from=ffi_from, mossy_single=sgl_s_bg,
                    ).float()
                st_gains = e99.calibrate_two_pool_alternating(run_st_2, thorny, e99.TGT_TH, e99.TGT_ATH, 0.55, 0.50)
            else:
                def run_st_ab(g):
                    return step_dynamics_e107_mps(
                        pp_s_bg, rec_st_mps, cells_st, g, g, n_st_steps,
                        w_at=0.0, w_ta=0.0, mossy=exc_s_bg, facilitation=fd.FACILITATION,
                        ffi=ffi_s_bg, ffi_from=ffi_from, mossy_single=sgl_s_bg, ablate_athorny=True,
                    ).float()
                g_st = bisect_1d_wide(lambda g: run_st_ab(g).sum(1).mean().item(), tk, 0.2, 3.0)
                st_gains = (g_st, g_st)

            stored_bg = step_dynamics_e107_mps(
                pp_s_bg, rec_st_mps, cells_st, st_gains[0], st_gains[1], n_st_steps,
                w_at=w_at, w_ta=w_ta, mossy=exc_s_bg, facilitation=fd.FACILITATION,
                ffi=ffi_s_bg, ffi_from=ffi_from, mossy_single=sgl_s_bg, ablate_athorny=ablate,
            ).float()
            stored_ev = step_dynamics_e107_mps(
                pp_s_ev, rec_st_mps, cells_st, st_gains[0], st_gains[1], n_st_steps,
                w_at=w_at, w_ta=w_ta, mossy=exc_s_ev, facilitation=fd.FACILITATION,
                ffi=ffi_s_ev, ffi_from=ffi_from, mossy_single=sgl_s_ev, ablate_athorny=ablate,
            ).float()

            pp_pot_bg = e96.potentiate_perforant_plateau(stored_bg, act_s_bg, pp_idx, s, p=e96.PLATEAU_P, f=e96.EVENT_F)
            pp_t_bg = e96.compute_perforant_drive(act_t_bg, pp_idx, pp_pot=pp_pot_bg, pp_ltp=e96.PP_LTP, dev=dev) * pp_vec
            del pp_pot_bg
            pp_pot_ev = e96.potentiate_perforant_plateau(stored_ev, act_s_ev, pp_idx, s, p=e96.PLATEAU_P, f=e96.EVENT_F)
            pp_t_ev = e96.compute_perforant_drive(act_t_ev, pp_idx, pp_pot=pp_pot_ev, pp_ltp=e96.PP_LTP, dev=dev) * pp_vec
            del pp_pot_ev

            for pspec, albl in pl_specs:
                k_bg = f"{u_tag}_{lbl}_{albl}_bg_s{s}"
                k_ev = f"{u_tag}_{lbl}_{albl}_eval_s{s}"
                k_tr = f"{u_tag}_{lbl}_{albl}_s{s}"
                if k_bg in runs and k_ev in runs and k_tr in traces:
                    continue

                gen_bg = torch.Generator().manual_seed(rc.derive("e107P1 bg", s, lbl, pspec))
                W_bg, _, _ = build_weights_e107(pspec, S, stored_bg, gen_bg)
                rec_bg = mps_accel.MPSRecurrent(W_bg, dev=dev)

                if mode == "single_pool":
                    def run_rec(g):
                        return step_dynamics_e107_mps(
                            pp_t_bg, rec_bg, cells_rec, g, g * inh_sc, n_rec_steps,
                            w_at=1.0, w_ta=1.0, mossy=exc_t_bg, facilitation=fd.FACILITATION,
                            ffi=ffi_t_bg, ffi_from=ffi_from, mossy_single=sgl_t_bg, count_from=cf_rec,
                        ).float()
                    g_r = bisect_1d_wide(lambda g: run_rec(g).sum(1).mean().item(), tk, 0.5, 6.0)
                    rec_gains = (g_r, g_r * inh_sc)
                elif mode == "two_layer":
                    def run_rec_2(gt, ga):
                        return step_dynamics_e107_mps(
                            pp_t_bg, rec_bg, cells_rec, gt, ga, n_rec_steps,
                            w_at=w_at, w_ta=w_ta, mossy=exc_t_bg, facilitation=fd.FACILITATION,
                            ffi=ffi_t_bg, ffi_from=ffi_from, mossy_single=sgl_t_bg, count_from=cf_rec,
                        ).float()
                    rec_gains = e106.calibrate_two_pool_fast(run_rec_2, thorny, e99.TGT_TH, e99.TGT_ATH, 1.5, 1.2, warm=False)
                else:
                    def run_rec_ab(g):
                        return step_dynamics_e107_mps(
                            pp_t_bg, rec_bg, cells_rec, g, g, n_rec_steps,
                            w_at=0.0, w_ta=0.0, mossy=exc_t_bg, facilitation=fd.FACILITATION,
                            ffi=ffi_t_bg, ffi_from=ffi_from, mossy_single=sgl_t_bg, count_from=cf_rec, ablate_athorny=True,
                        ).float()
                    g_r = bisect_1d_wide(lambda g: run_rec_ab(g).sum(1).mean().item(), tk, 0.5, 6.0)
                    rec_gains = (g_r, g_r)

                J_bg, tr_bg = step_dynamics_e107_mps(
                    pp_t_bg, rec_bg, cells_rec, rec_gains[0], rec_gains[1], n_rec_steps,
                    w_at=w_at, w_ta=w_ta, mossy=exc_t_bg, facilitation=fd.FACILITATION,
                    ffi=ffi_t_bg, ffi_from=ffi_from, mossy_single=sgl_t_bg, count_from=cf_rec,
                    ablate_athorny=ablate, trace_masks=t_masks,
                )
                J_bg = J_bg.float()
                m_bg = e103.thorny_and_full_metrics(li_bg, J_bg, stored_bg, thorny, cond)
                m_bg.update({
                    "net_seed": s, "cond": cond, "arm": albl, "label": lbl, "split": "background",
                    "ramp_ms": RAMP_MS, "inh_scale_ath": inh_sc,
                    "study_gains": list(st_gains), "recall_gains": list(rec_gains),
                })
                del rec_bg, W_bg
                if dev.type == "mps":
                    torch.mps.empty_cache()

                gen_ev = torch.Generator().manual_seed(rc.derive("e107P1 ev", s, lbl, pspec))
                W_ev, _, _ = build_weights_e107(pspec, S, stored_ev, gen_ev)
                rec_ev = mps_accel.MPSRecurrent(W_ev, dev=dev)
                J_ev = step_dynamics_e107_mps(
                    pp_t_ev, rec_ev, cells_rec, rec_gains[0], rec_gains[1], n_rec_steps,
                    w_at=w_at, w_ta=w_ta, mossy=exc_t_ev, facilitation=fd.FACILITATION,
                    ffi=ffi_t_ev, ffi_from=ffi_from, mossy_single=sgl_t_ev, count_from=cf_rec,
                    ablate_athorny=ablate,
                ).float()
                m_ev = e103.thorny_and_full_metrics(li_ev, J_ev, stored_ev, thorny, cond)
                m_ev.update({
                    "net_seed": s, "cond": cond, "arm": albl, "label": lbl, "split": "eval",
                    "ramp_ms": RAMP_MS, "inh_scale_ath": inh_sc,
                    "study_gains": list(st_gains), "recall_gains": list(rec_gains),
                })
                del rec_ev, W_ev
                if dev.type == "mps":
                    torch.mps.empty_cache()

                runs[k_bg] = m_bg
                runs[k_ev] = m_ev
                traces[k_tr] = tr_bg
                pk_tot = max(a + b for a, b in zip(tr_bg["lure"]["active_T"], tr_bg["lure"]["active_A"]))
                pk_a = max(tr_bg["lure"]["active_A"])
                pk_t_ms = tr_bg["t_ms"][tr_bg["lure"]["active_A"].index(pk_a)]
                print(
                    f"  [P1] {lbl:22s} {albl:7s} s{s} | keepT={m_bg['keep_ratio_act_T']:.3f} (ev {m_ev['keep_ratio_act_T']:.3f}) "
                    f"| phiT={m_ev['phi_repeat_T']:.3f}/{m_ev['phi_lure_T']:.3f} | pkTot={pk_tot:.0f} pkA={pk_a:.0f}@{pk_t_ms:.0f}ms",
                    flush=True,
                )
                save_json(OUT_P1, out)

            del pp_t_bg, pp_t_ev

        del rec_st_mps, W0, S, dg, mossy, pp_idx
        if dev.type == "mps":
            torch.mps.empty_cache()
        print(f"  [P1] Done seed {s} in {time.time() - t0:.1f}s", flush=True)


# =============================================================================
# PART 2 (incl. 1a): Share-potentiated (p) vs Uniform strength (+5%..+74%)
# =============================================================================
def run_part2(s_set, pairs, dev):
    print("\n================ E107 PART 2: SHARE VS STRENGTH (SMOOTH 20ms ONSET) ================")
    out = load_json(OUT_P2, {
        "experiment": "e107_part2_share_vs_strength",
        "protocol_commit": "9e75233",
        "N": N_FULL,
        "load": 128,
        "window_ms": 150,
        "ramp_ms": RAMP_MS,
        "runs": {},
    })
    runs = out["runs"]
    r_vals = [0.80, 0.67]
    specs = ["p0.30", "p0.50", "p0.70", "p0.90", "p1.00",
             "u0.05", "u0.10", "u0.15", "u0.20", "u0.35", "u0.50", "u0.74"]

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
                    return step_dynamics_e107_mps(
                        pp_s_bg, rec_st_mps, cells_st, gt, ga, n_st_steps,
                        w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
                        mossy=exc_s_bg, facilitation=fd.FACILITATION,
                        ffi=ffi_s_bg, ffi_from=ffi_from, mossy_single=sgl_s_bg,
                    ).float()

                gt_st, ga_st = e99.calibrate_two_pool_alternating(run_st, thorny, e99.TGT_TH, e99.TGT_ATH, 0.55, 0.50)
                stored_bg = run_st(gt_st, ga_st)
                stored_ev = step_dynamics_e107_mps(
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

                prev_gt, prev_ga = 1.5, 1.2
                have_warm = False
                for sp in specs:
                    k_bg = f"{u_tag}_{r_tag}_{sp}_bg_s{s}"
                    k_ev = f"{u_tag}_{r_tag}_{sp}_eval_s{s}"
                    if k_bg in runs and k_ev in runs:
                        prev_gt, prev_ga = runs[k_bg]["recall_gains"]
                        have_warm = True
                        continue

                    gen_bg = torch.Generator().manual_seed(rc.derive("e107P2 bg", s, cond, r_tag, sp))
                    W_bg, _, _ = build_weights_e107(sp, S, stored_bg, gen_bg)
                    d_bg = e81.separation(W_bg, stored_bg, thorny)
                    rec_bg = mps_accel.MPSRecurrent(W_bg, dev=dev)

                    def run_rec_bg(gt, ga):
                        return step_dynamics_e107_mps(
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
                    m_bg.update({
                        "net_seed": s, "cond": cond, "R": R_val, "spec": sp, "ramp_ms": RAMP_MS,
                        "split": "background", "d_measured": None if math.isnan(d_bg) else round(d_bg, 2),
                        "study_gains": [gt_st, ga_st], "recall_gains": [gt_r, ga_r],
                    })
                    del rec_bg, W_bg
                    if dev.type == "mps":
                        torch.mps.empty_cache()

                    gen_ev = torch.Generator().manual_seed(rc.derive("e107P2 ev", s, cond, r_tag, sp))
                    W_ev, _, _ = build_weights_e107(sp, S, stored_ev, gen_ev)
                    d_ev = e81.separation(W_ev, stored_ev, thorny)
                    rec_ev = mps_accel.MPSRecurrent(W_ev, dev=dev)
                    J_ev = step_dynamics_e107_mps(
                        pp_t_ev, rec_ev, cells_rec, gt_r, ga_r, n_rec_steps,
                        w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
                        mossy=exc_t_ev, facilitation=fd.FACILITATION,
                        ffi=ffi_t_ev, ffi_from=ffi_from, mossy_single=sgl_t_ev, count_from=cf_rec,
                    ).float()
                    m_ev = e103.thorny_and_full_metrics(li_ev, J_ev, stored_ev, thorny, cond)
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
                    print(
                        f"  [P2] {u_tag} {r_tag} {sp:5s} s{s} | rep={m_bg['exact_copy_overlap']:.3f} (ev {m_ev['exact_copy_overlap']:.3f}) "
                        f"| repT={m_ev['exact_overlap_T']:.3f} | phi={m_ev['phi_repeat']:.3f}/{m_ev['phi_lure']:.3f}/{m_ev['phi_foil']:.3f}",
                        flush=True,
                    )
                    save_json(OUT_P2, out)

                del S, pp_t_bg, pp_t_ev, exc_t_bg, sgl_t_bg, ffi_t_bg, exc_t_ev, sgl_t_ev, ffi_t_ev
                if dev.type == "mps":
                    torch.mps.empty_cache()
                print(f"  [P2] Done {u_tag} {r_tag} s{s} in {time.time() - t0:.1f}s", flush=True)


# =============================================================================
# PART 3: 40-Input Signed DG Controls (separating sign from sparsity & weights)
# =============================================================================
class SignedRandom40DG:
    """Zero-mean 40-synapse signed DG matching DaleRandom40DG's exact synapse indices.
    mode='lognorm': exact DaleRandom40DG log-normal weights multiplied by i.i.d. +/-1 signs
                    (isolates pure synaptic sign at identical degree & magnitude distribution).
    mode='gauss':   zero-mean Gaussian N(0,1) weights on the same 40 indices, L1-normalized."""

    def __init__(self, in_dim, units, deg=40, mode="lognorm", log_sd=1.0, seed=0, block=512):
        self.in_dim = in_dim
        self.units = units
        self.deg = deg
        self.mode = mode
        self.log_sd = log_sd
        self.seed = seed
        self.block = block

    def _block_wiring(self, start, stop):
        n = stop - start
        # Identical generator & indices to e104.DaleRandom40DG
        g = torch.Generator().manual_seed(rc.derive("e104 dale rand40", self.seed, start, self.deg, self.log_sd))
        idx = torch.randint(0, self.in_dim, (n, self.deg), generator=g)
        if self.mode == "lognorm":
            w = torch.exp(torch.randn((n, self.deg), generator=g) * self.log_sd)
            w = w / w.sum(dim=1, keepdim=True) * self.deg
            g_s = torch.Generator().manual_seed(rc.derive("e107 signed40 sgn", self.seed, start, self.deg))
            sgn = torch.where(torch.rand((n, self.deg), generator=g_s) < 0.5, -1.0, 1.0)
            w = w * sgn
        elif self.mode == "gauss":
            g_w = torch.Generator().manual_seed(rc.derive("e107 signed40 gauss", self.seed, start, self.deg))
            w = torch.randn((n, self.deg), generator=g_w)
            w = w / w.abs().sum(dim=1, keepdim=True).clamp_min(1e-6) * self.deg
        else:
            raise ValueError(self.mode)
        return idx, w

    def drive(self, X):
        X = X.detach().float().cpu()
        out = torch.empty(X.shape[0], self.units)
        for start in range(0, self.units, self.block):
            stop = min(start + self.block, self.units)
            idx, w = self._block_wiring(start, stop)
            out[:, start:stop] = (X[:, idx] * w[None]).sum(dim=2)
        return out


def run_part3(s_set, pairs, dev):
    from trisynapsnet.model import entorhinal as ec
    print("\n================ E107 PART 3: 40-INPUT SIGNED DG CONTROLS ================")
    out = load_json(OUT_P3, {
        "experiment": "e107_part3_signed40_dg",
        "protocol_commit": "9e75233",
        "N": N_FULL,
        "ramp_ms": RAMP_MS,
        "dg_overlaps": {},
        "ca3_runs": {},
    })
    dg_ov = out["dg_overlaps"]
    ca3_runs = out["ca3_runs"]

    def dg_metrics(li, dg_s, dg_t):
        ty = li.lst["types"]
        src = li.lst["paired"]
        rep = (ty == 0) & (src >= 0)
        lure = (ty == 1) & (src >= 0)
        foil = (ty == 2)
        n_st = dg_s.shape[0]
        def avg_phi(A, B, mask, use_src=True):
            idxs = torch.nonzero(mask).flatten().tolist()
            return sum(ec.pair_score(A[k], B[int(src[k])] if use_src else B[k % n_st]) for k in idxs) / max(1, len(idxs))
        pr_dg = avg_phi(dg_t, dg_s, rep, True)
        pl_dg = avg_phi(dg_t, dg_s, lure, True)
        pf_dg = avg_phi(dg_t, dg_s, foil, False)
        ec_s = (li.study > 0).float()
        ec_t = (li.test > 0).float()
        pr_ec = avg_phi(ec_t, ec_s, rep, True)
        pl_ec = avg_phi(ec_t, ec_s, lure, True)
        pf_ec = avg_phi(ec_t, ec_s, foil, False)
        dg_rel = (pl_dg - pf_dg) / max(pr_dg - pf_dg, 1e-6)
        ec_rel = (pl_ec - pf_ec) / max(pr_ec - pf_ec, 1e-6)
        return {
            "gc_study_active": round(dg_s.sum(1).mean().item(), 1),
            "gc_test_active": round(dg_t.sum(1).mean().item(), 1),
            "phi_rep_DG": round(pr_dg, 4),
            "phi_lure_DG": round(pl_dg, 4),
            "phi_foil_DG": round(pf_dg, 4),
            "dg_rel": round(dg_rel, 4),
            "ec_rel": round(ec_rel, 4),
            "dg_keep": round(dg_rel / max(ec_rel, 1e-6), 4),
        }

    dg_steps = [
        ("StreamDG_600", lambda s: rc.StreamDG(inp.N_UNITS, 30000, 600, seed=s)),
        ("SignedRandom40_gauss", lambda s: SignedRandom40DG(inp.N_UNITS, 30000, deg=40, mode="gauss", seed=s)),
        ("SignedRandom40_lognorm", lambda s: SignedRandom40DG(inp.N_UNITS, 30000, deg=40, mode="lognorm", log_sd=1.0, seed=s)),
        ("DaleRandom40", lambda s: e104.DaleRandom40DG(inp.N_UNITS, 30000, deg=40, log_sd=1.0, seed=s)),
        ("Dale4x10_global", lambda s: e92.DaleConvergentDG(inp.N_UNITS, 30000, 600, seed=s, d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)),
    ]

    for cond in CONDS:
        u_tag = cond.split("_")[0]
        for s in SEEDS:
            li_bg = e106.make_inputs(cond, "background", s, 0, pairs, R_val=0.80, load=128)
            mossy = fd.modules.MossyFibres(30000, N_FULL, in_degree=280, seed=s)
            pp_idx = e96.wire_perforant_idx(N_FULL, inp.N_UNITS, s, in_degree=e96.PP_DEGREE)
            act_s_bg, act_t_bg = (li_bg.study > 0), (li_bg.test > 0)
            f_st = fd.ach_at(s_set, "study")
            pp_s_raw = e96.compute_perforant_drive(act_s_bg, pp_idx, pp_pot=None, dev=dev) * f_st["pp"]

            for step_name, make_dg in dg_steps:
                k_dg = f"{u_tag}_{step_name}_s{s}"
                need_ca3 = any(f"{u_tag}_{step_name}_{albl}_s{s}" not in ca3_runs for _, albl in [("u0.74", "0.74"), ("p0.30", "control")])
                if k_dg in dg_ov and not need_ca3:
                    continue

                t0 = time.time()
                dg = make_dg(s)
                dr_s, dr_t = dg.drive(li_bg.study), dg.drive(li_bg.test)
                dg_gain = e104.calibrate_global_dg_gain_log(dr_s, 600.0)
                dg_s = fd.dg_inhibition(dr_s, dg_gain)
                dg_t = fd.dg_inhibition(dr_t, dg_gain)

                if k_dg not in dg_ov:
                    m_dg = dg_metrics(li_bg, dg_s, dg_t)
                    m_dg.update({"net_seed": s, "cond": cond, "step": step_name, "dg_gain": dg_gain})
                    dg_ov[k_dg] = m_dg
                    print(
                        f"  [P3-DG] {k_dg:32s} | act={m_dg['gc_study_active']:5.1f} "
                        f"| phi={m_dg['phi_rep_DG']:.3f}/{m_dg['phi_lure_DG']:.3f}/{m_dg['phi_foil_DG']:.3f} | dg_keep={m_dg['dg_keep']:.3f}",
                        flush=True,
                    )
                    save_json(OUT_P3, out)

                if not need_ca3:
                    del dg
                    continue

                bs_bg = e96.drive_burst_mask(dr_s, dg_s)
                bt_bg = e96.drive_burst_mask(dr_t, dg_t)
                exc_s_bg, sgl_s_bg, ffi_s_bg, thorny, theta = fd.study_parts(s_set, N_FULL, mossy, dg_s, s, bs_bg)
                S = fd.recurrent_scale(N_FULL, thorny, fd.WATSON_RATES, s).float()
                W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)
                mask = thorny.float()[None, :]
                pp_vec = torch.where(thorny, torch.tensor(1.0), torch.tensor(e99.PP_ATH_CUI))[None, :]
                pp_s_bg = pp_s_raw * pp_vec

                exc_t_bg, sgl_t_bg = fd.mossy_excitation(mossy, dg_t, bt_bg, s_set["mossy"], mask)
                ffi_t_bg = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t) * mask, s_set["ffi"], s_set["spread"], thorny)

                cells_st = fd.make_cells(s_set, theta, thorny, phase="study")
                cells_rec = fd.make_cells(s_set, theta, thorny, phase="recall")
                n_st = fd.steps_of(fd.STUDY_WINDOW_MS)
                n_rec = fd.steps_of(150.0)
                cf_rec = fd.steps_of(94.0)
                ffi_from = fd.steps_of(fd.FFI_DELAY_MS)
                inh_sc = fd.ATHORNY_INHIBITION
                rec_st_mps = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)

                def run_st(g):
                    return step_dynamics_e107_mps(
                        pp_s_bg, rec_st_mps, cells_st, g, g * inh_sc, n_st,
                        w_at=1.0, w_ta=1.0, mossy=exc_s_bg, facilitation=fd.FACILITATION,
                        ffi=ffi_s_bg, ffi_from=ffi_from, mossy_single=sgl_s_bg,
                    ).float()
                g_st = bisect_1d_wide(lambda g: run_st(g).sum(1).mean().item(), 430.0, 0.2, 3.0)
                stored_bg = run_st(g_st)
                del rec_st_mps, W0
                if dev.type == "mps":
                    torch.mps.empty_cache()

                pp_pot_bg = e96.potentiate_perforant_plateau(stored_bg, act_s_bg, pp_idx, s, p=e96.PLATEAU_P, f=e96.EVENT_F)
                pp_t_bg = e96.compute_perforant_drive(act_t_bg, pp_idx, pp_pot=pp_pot_bg, pp_ltp=e96.PP_LTP, dev=dev) * pp_vec
                del pp_pot_bg

                for pspec, albl in [("u0.74", "0.74"), ("p0.30", "control")]:
                    k_c = f"{u_tag}_{step_name}_{albl}_s{s}"
                    if k_c in ca3_runs:
                        continue
                    gen_bg = torch.Generator().manual_seed(rc.derive("e107P3 bg", s, cond, step_name, pspec))
                    W_bg, _, _ = build_weights_e107(pspec, S, stored_bg, gen_bg)
                    rec_bg = mps_accel.MPSRecurrent(W_bg, dev=dev)
                    def run_rec(g):
                        return step_dynamics_e107_mps(
                            pp_t_bg, rec_bg, cells_rec, g, g * inh_sc, n_rec,
                            w_at=1.0, w_ta=1.0, mossy=exc_t_bg, facilitation=fd.FACILITATION,
                            ffi=ffi_t_bg, ffi_from=ffi_from, mossy_single=sgl_t_bg, count_from=cf_rec,
                        ).float()
                    g_r = bisect_1d_wide(lambda g: run_rec(g).sum(1).mean().item(), 430.0, 0.5, 6.0)
                    J_bg = run_rec(g_r)
                    m_c = e103.thorny_and_full_metrics(li_bg, J_bg, stored_bg, thorny, cond)
                    m_c.update({
                        "net_seed": s, "cond": cond, "step": step_name, "arm": albl,
                        "ramp_ms": RAMP_MS, "dg_gain": dg_gain, "study_gain": g_st, "recall_gain": g_r,
                    })
                    ca3_runs[k_c] = m_c
                    print(
                        f"  [P3-CA3] {k_c:36s} | rep={m_c['exact_copy_overlap']:.3f} "
                        f"| phi={m_c['phi_repeat']:.3f}/{m_c['phi_lure']:.3f}/{m_c['phi_foil']:.3f} | keep={m_c['keep_ratio_act']:.3f}",
                        flush=True,
                    )
                    del rec_bg, W_bg
                    if dev.type == "mps":
                        torch.mps.empty_cache()
                    save_json(OUT_P3, out)

                del S, pp_t_bg, dg
                if dev.type == "mps":
                    torch.mps.empty_cache()
                print(f"  [P3] Finished {u_tag} {step_name} s{s} in {time.time() - t0:.1f}s", flush=True)

            del mossy, pp_idx, pp_s_raw


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", required=True, choices=["P1", "P2", "P3", "all"])
    ap.add_argument("--threads", type=int, default=6)
    args = ap.parse_args()

    torch.set_num_threads(args.threads)
    dev = mps_accel.get_device()
    print(f"E107 part={args.part} | device={dev} | threads={args.threads} | ramp_ms={RAMP_MS}", flush=True)
    s_set = e96.get_base_setting()
    pairs = inp.mst_pairs()

    if args.part in ("P3", "all"):
        run_part3(s_set, pairs, dev)
    if args.part in ("P1", "all"):
        run_part1(s_set, pairs, dev)
    if args.part in ("P2", "all"):
        run_part2(s_set, pairs, dev)
    print(f"E107 part={args.part} complete!", flush=True)


if __name__ == "__main__":
    main()
