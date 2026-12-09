"""E104 (docs/e104_protocol.md, pre-registered commit 1025f67):
Three pre-paper mechanism controls across 5 independent seeds (0..4) x u in {0.07, 0.19}
on zero-copying N=21,500 networks (R=0.80, 0.74, drive_win150):
  Part 1: Single-pool CA3 calibrated to 364 cells (bg0 + held-out eval0) vs two-layer thorny keepA_T
  Part 2: DaleRandom40_col (40 ungrouped random positive log-normal EC synapses, global 600 GCs)
  Part 3: StreamDG_col_600 (StreamDG on ColumnarInputs strictly calibrated to 600 ± 3 active GCs)

    python -I scripts/e104_controls.py --threads 6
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

torch, fd, inp, rc = e99.torch, e99.fd, e99.inp, e99.rc
mps_accel = e99.mps_accel
e96, e94, e93, e92, e81 = e99.e96, e99.e94, e99.e93, e99.e92, e99.e81
RES = e99.RES
N_FULL = e99.N_FULL
N_LAM = e99.N_LAM

OUT_PATH = RES / "e104_controls_N21500.json"


def save_out(out):
    OUT_PATH.write_text(json.dumps(out, indent=1))


def calibrate_global_dg_gain_log(dr_s, target=600.0):
    """Exact log-space bisection of global fd.dg_inhibition gain to hit target=600 ± 2 active GCs."""
    lo, hi = 1e-4, 1.0
    # Lower lo while count at lo is still below target
    while fd.dg_inhibition(dr_s, lo).sum(1).mean().item() < target and lo > 1e-10:
        hi = lo
        lo *= 0.25
    # Raise hi while count at hi is still above target
    while fd.dg_inhibition(dr_s, hi).sum(1).mean().item() > target and hi < 1e4:
        lo = hi
        hi *= 4.0
    mid = math.sqrt(lo * hi)
    for _ in range(24):
        mid = math.sqrt(lo * hi)
        act = fd.dg_inhibition(dr_s, mid).sum(1).mean().item()
        if abs(act - target) <= 2.0:
            break
        if act < target:
            hi = mid
        else:
            lo = mid
    return round(mid, 8)


class DaleRandom40DG:
    """Strictly positive log-normal 40-synapse DG with NO co-tuned assembly grouping.
    Identical synapse count (40), weight distribution (log_sd=1.0), and per-cell
    homeostatic norm to DaleConvergentDG, drawing 40 uniform random EC units."""

    def __init__(self, in_dim, units, deg=40, log_sd=1.0, seed=0, block=512):
        self.in_dim = in_dim
        self.units = units
        self.deg = deg
        self.log_sd = log_sd
        self.seed = seed
        self.block = block

    def _block_wiring(self, start, stop):
        n = stop - start
        g = torch.Generator().manual_seed(rc.derive("e104 dale rand40", self.seed, start, self.deg, self.log_sd))
        idx = torch.randint(0, self.in_dim, (n, self.deg), generator=g)
        w = torch.exp(torch.randn((n, self.deg), generator=g) * self.log_sd)
        w = w / w.sum(dim=1, keepdim=True) * self.deg
        return idx, w

    def drive(self, X):
        X = X.detach().float().cpu()
        out = torch.empty(X.shape[0], self.units)
        for start in range(0, self.units, self.block):
            stop = min(start + self.block, self.units)
            idx, w = self._block_wiring(start, stop)
            out[:, start:stop] = (X[:, idx] * w[None]).sum(dim=2)
        return out


def bisect_recall_gain_target(st, rec_mps, target_k, variant="burst_win150"):
    """Bisect single-pool recall gain to hit exact target_k active cells."""
    lo, hi = 0.01, 10.0
    while e96.run_recall_mps(st, rec_mps, lo, variant=variant, n_les=0).sum(1).mean().item() < target_k and lo > 1e-5:
        hi = lo
        lo *= 0.25
    while e96.run_recall_mps(st, rec_mps, hi, variant=variant, n_les=0).sum(1).mean().item() > target_k and hi < 200.0:
        lo = hi
        hi *= 2.0
    mid = 0.5 * (lo + hi)
    for _ in range(16):
        mid = 0.5 * (lo + hi)
        act = e96.run_recall_mps(st, rec_mps, mid, variant=variant, n_les=0).sum(1).mean().item()
        if abs(act - target_k) <= max(1.0, 0.01 * target_k):
            break
        if act < target_k:
            hi = mid
        else:
            lo = mid
    return round(mid, 6)


def run_part1_single_364(cond, net_seed, s_set, pairs, dev):
    """Part 1: Single-pool DaleConvergentDG CA3 calibrated to 364 cells (study & recall), bg0 + held-out eval0."""
    R_val = 0.80
    target_k = e99.TGT_TH  # 364
    e92.N_COLS_EC = 2048
    e92.ColumnarInputs.R_VALUE = R_val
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

    lo, hi = 0.001, 0.5
    while run_study(lo).sum(1).mean().item() < target_k and lo > 1e-6:
        hi = lo
        lo *= 0.25
    while run_study(hi).sum(1).mean().item() > target_k and hi < 50.0:
        lo = hi
        hi *= 2.0
    mid = 0.5 * (lo + hi)
    for _ in range(16):
        mid = 0.5 * (lo + hi)
        m_act = run_study(mid).sum(1).mean().item()
        if abs(m_act - target_k) <= max(1.0, 0.01 * target_k):
            break
        lo, hi = (lo, mid) if m_act < target_k else (mid, hi)
    study_gain = round(mid, 6)
    stored = run_study(study_gain)
    del rec_st, pp_s, exc_s, single_s, ffi_s, W0
    if dev.type == "mps":
        torch.mps.empty_cache()

    gen_w = torch.Generator().manual_seed(rc.derive("e104P1 W", net_seed, cond))
    W, P, C = e94.build_weights_and_P("0.74", S, stored, gen_w, e96.REC_LTP)
    pp_pot = e96.potentiate_perforant_plateau(stored, act_s, pp_idx, net_seed, p=e96.PLATEAU_P, f=e96.EVENT_F)
    pp_t = e96.compute_perforant_drive(act_t, pp_idx, pp_pot=pp_pot, pp_ltp=e96.PP_LTP, dev=dev)
    del pp_pot

    mask = thorny.float()[None, :]
    exc_t, single_t = fd.mossy_excitation(mossy, dg_t, bursts_t, s_set["mossy"] * 1.0, mask)
    ffi_t = fd.feedforward_inhibition(fd.mossy_counts(mossy, dg_t) * mask, s_set["ffi"] * 1.0,
                                      s_set["spread"], thorny)
    cells_rec = fd.make_cells(s_set, theta, thorny, phase="recall")
    cells_rec.inh_scale = torch.where(thorny, torch.tensor(1.0), torch.tensor(float(fd.ATHORNY_INHIBITION)))

    st = {
        "N": N_FULL, "pp_t": pp_t, "exc_t": exc_t, "single_t": single_t, "ffi_t": ffi_t,
        "cells_rec": cells_rec,
    }
    rec_mps = mps_accel.MPSRecurrent(W, dev=dev)
    recall_gain = bisect_recall_gain_target(st, rec_mps, target_k=target_k, variant="burst_win150")
    J = e96.run_recall_mps(st, rec_mps, recall_gain, variant="burst_win150", n_les=0)
    m_bg = e103.thorny_and_full_metrics(li_bg, J, stored, thorny, cond)
    d_val = e81.separation(W, stored, thorny)
    m_bg.update({
        "net_seed": net_seed, "cond": cond, "target_k": target_k, "split": "background",
        "d_measured": None if math.isnan(d_val) else round(d_val, 2),
        "dg_gain": dg_gain, "study_gain": study_gain, "recall_gain": recall_gain,
    })
    del rec_mps, W, pp_t, exc_t, single_t, ffi_t
    if dev.type == "mps":
        torch.mps.empty_cache()

    # Zero-refit held-out eval list 0
    m_ev = e103.eval_frozen_list(
        dg, dg_gain, mossy, pp_idx, thorny, theta, S,
        cond, R_val, "eval", net_seed, "single_pool",
        study_gain, recall_gain, s_set, pairs, dev,
    )
    m_ev.update({"net_seed": net_seed, "cond": cond, "target_k": target_k,
                 "study_gain": study_gain, "recall_gain": recall_gain})
    del dg, mossy, pp_idx, S
    return m_bg, m_ev


def run_global_dg_control(cond, dg_kind, net_seed, s_set, pairs, dev):
    """Part 2 (DaleRandom40_col) & Part 3 (StreamDG_col_600) on ColumnarInputs, strict 600 GCs."""
    R_val = 0.80
    e92.N_COLS_EC = 2048
    e92.ColumnarInputs.R_VALUE = R_val
    li = e92.ColumnarInputs(cond, "background", net_seed, 0, pairs)

    if dg_kind == "DaleRandom40_col":
        dg = DaleRandom40DG(inp.N_UNITS, 30000, deg=40, log_sd=1.0, seed=net_seed)
    elif dg_kind == "StreamDG_col_600":
        dg = rc.StreamDG(inp.N_UNITS, 30000, 600, seed=net_seed)
    else:
        raise ValueError(dg_kind)

    dr_s = dg.drive(li.study)
    dr_t = dg.drive(li.test)
    dg_gain = calibrate_global_dg_gain_log(dr_s, target=600.0)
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
        hi = lo
        lo *= 0.25
    while run_study(hi).sum(1).mean().item() > target_k and hi < 50.0:
        lo = hi
        hi *= 2.0
    mid = 0.5 * (lo + hi)
    for _ in range(16):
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

    gen_w = torch.Generator().manual_seed(rc.derive("e104 W", net_seed, dg_kind, cond))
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
        "N": N_FULL, "stored": stored, "thorny": thorny,
        "pp_t": pp_t, "exc_t": exc_t, "single_t": single_t, "ffi_t": ffi_t,
        "cells_rec": cells_rec,
    }
    d_val = e81.separation(W, stored, thorny)
    d_val = None if math.isnan(d_val) else round(d_val, 2)
    rec_mps = mps_accel.MPSRecurrent(W, dev=dev)
    g_rec, _ = e96.bisect_recall_gain(st, rec_mps, variant="burst_win150")
    J = e96.run_recall_mps(st, rec_mps, g_rec, variant="burst_win150", n_les=0)
    m = e103.thorny_and_full_metrics(li, J, stored, thorny, cond)
    m.update(dg_m)
    m.update({
        "net_seed": net_seed, "mode": dg_kind, "cond": cond, "R": R_val, "arm": "0.74",
        "d_measured": d_val, "dg_gain": dg_gain, "study_gain": study_gain, "recall_gain": g_rec,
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
    print(f"=== E104: Pre-Paper Mechanism Controls (N={N_FULL}, 5 seeds, zero copying, dev={dev}) ===", flush=True)

    s_set = e96.get_base_setting()
    pairs = inp.mst_pairs()

    if OUT_PATH.is_file():
        out = json.loads(OUT_PATH.read_text())
        print(f"Resuming from existing {OUT_PATH}", flush=True)
    else:
        out = {
            "experiment": "e104_controls",
            "protocol_commit": "1025f67",
            "N": N_FULL,
            "zero_copying": True,
            "part1_single_pool_364": {},
            "part2_dale_random40": {},
            "part3_streamdg_600": {},
        }

    # PART 1: Single-pool CA3 calibrated to 364 cells (bg0 + eval0)
    print("\n--- PART 1: Single-Pool CA3 Calibrated to 364 Cells (bg0 + held-out eval0) ---", flush=True)
    for cond in ["u0.07_T0.68", "u0.19_T0.68"]:
        u_tag = cond.split("_")[0]
        for net_seed in args.seeds:
            k_bg = f"{u_tag}_single364_bg_s{net_seed}"
            k_ev = f"{u_tag}_single364_eval_s{net_seed}"
            if k_bg in out["part1_single_pool_364"] and k_ev in out["part1_single_pool_364"]:
                print(f"  P1 {u_tag}_s{net_seed} | skip (cached)", flush=True)
                continue
            t0 = time.time()
            m_bg, m_ev = run_part1_single_364(cond, net_seed, s_set, pairs, dev)
            dt_s = round(time.time() - t0, 1)
            m_bg["seconds"] = dt_s
            m_ev["seconds"] = dt_s
            out["part1_single_pool_364"][k_bg] = m_bg
            out["part1_single_pool_364"][k_ev] = m_ev
            save_out(out)
            print(f"  P1 {k_bg:24s} | J={m_bg['joined_all']:5.1f} rep={m_bg['exact_copy_overlap']:.3f} "
                  f"phi=({m_bg['phi_repeat']:.3f}/{m_bg['phi_lure']:.3f}/{m_bg['phi_foil']:.3f}) "
                  f"keepA={m_bg['keep_ratio_act']:.3f} foil={m_bg['foil_best_overlap']:.3f} d'={m_bg['d_measured']} [{dt_s}s]", flush=True)
            print(f"  P1 {k_ev:24s} | J={m_ev['joined_all']:5.1f} rep={m_ev['exact_copy_overlap']:.3f} "
                  f"phi=({m_ev['phi_repeat']:.3f}/{m_ev['phi_lure']:.3f}/{m_ev['phi_foil']:.3f}) "
                  f"keepA={m_ev['keep_ratio_act']:.3f} foil={m_ev['foil_best_overlap']:.3f} d'={m_ev['d_measured']}", flush=True)

    # PART 2: DaleRandom40 (ungrouped positive 40 synapses on ColumnarInputs, 600 GCs)
    print("\n--- PART 2: DaleRandom40_col (40 Ungrouped Positive Log-Normal Synapses, 600 GCs) ---", flush=True)
    for cond in ["u0.07_T0.68", "u0.19_T0.68"]:
        u_tag = cond.split("_")[0]
        for net_seed in args.seeds:
            key = f"{u_tag}_DaleRandom40_s{net_seed}"
            if key in out["part2_dale_random40"]:
                print(f"  P2 {key:24s} | skip (cached)", flush=True)
                continue
            t0 = time.time()
            m = run_global_dg_control(cond, "DaleRandom40_col", net_seed, s_set, pairs, dev)
            m["seconds"] = round(time.time() - t0, 1)
            out["part2_dale_random40"][key] = m
            save_out(out)
            print(f"  P2 {key:24s} | gc={m['dg_active_study']:5.1f} dg_rep={m['dg_rep_ov']:.3f} dg_keep={m['dg_lure_keep']:.3f} "
                  f"rep={m['exact_copy_overlap']:.3f} phi=({m['phi_repeat']:.3f}/{m['phi_lure']:.3f}/{m['phi_foil']:.3f}) "
                  f"keepA={m['keep_ratio_act']:.3f} foil={m['foil_best_overlap']:.3f} [{m['seconds']}s]", flush=True)

    # PART 3: StreamDG on ColumnarInputs strictly at 600 GCs
    print("\n--- PART 3: StreamDG_col_600 (StreamDG on ColumnarInputs, Strict 600 GCs) ---", flush=True)
    for cond in ["u0.07_T0.68", "u0.19_T0.68"]:
        u_tag = cond.split("_")[0]
        for net_seed in args.seeds:
            key = f"{u_tag}_StreamDG600_s{net_seed}"
            if key in out["part3_streamdg_600"]:
                print(f"  P3 {key:24s} | skip (cached)", flush=True)
                continue
            t0 = time.time()
            m = run_global_dg_control(cond, "StreamDG_col_600", net_seed, s_set, pairs, dev)
            m["seconds"] = round(time.time() - t0, 1)
            out["part3_streamdg_600"][key] = m
            save_out(out)
            print(f"  P3 {key:24s} | gc={m['dg_active_study']:5.1f} dg_rep={m['dg_rep_ov']:.3f} dg_keep={m['dg_lure_keep']:.3f} "
                  f"rep={m['exact_copy_overlap']:.3f} phi=({m['phi_repeat']:.3f}/{m['phi_lure']:.3f}/{m['phi_foil']:.3f}) "
                  f"keepA={m['keep_ratio_act']:.3f} foil={m['foil_best_overlap']:.3f} [{m['seconds']}s]", flush=True)

    print(f"\nE104 COMPLETE -> {OUT_PATH}", flush=True)


if __name__ == "__main__":
    main()
