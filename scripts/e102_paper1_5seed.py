"""E102 (docs/e102_protocol.md, pre-registered commit 5f014cf):
5-seed full verification of the waking zero-copying N=21,500 DG + two-layer CA3 circuit:
  Part A: 5-seed StreamDG vs DaleConvergentDG (u in {0.07, 0.19}, R=0.80, 0.74, single-pool CA3)
  Part B: 5-seed zero-tuning emergent athorny share & Watson vs Sammons (single_g, r_inh in {0.91, 1.00})
  Part C: 5-seed four-corner two-layer CA3 (two_pool_homeo, u in {0.07, 0.19} x R in {0.80, 0.67} x {0.74, control})

    python -I scripts/e102_paper1_5seed.py --threads 6
"""
import argparse
import json
import math
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e99_watson_segregated as e99  # noqa: E402
import e71_run as e71                # noqa: E402

torch, fd, inp, rc = e99.torch, e99.fd, e99.inp, e99.rc
mps_accel = e99.mps_accel
e96, e94, e93, e92, e81 = e99.e96, e99.e94, e99.e93, e99.e92, e99.e81
RES = e99.RES
N_FULL = e99.N_FULL
N_LAM = e99.N_LAM

OUT_PATH = RES / "e102_paper1_5seed_N21500.json"


def dg_transfer_metrics(li, dg_s, dg_t):
    """Compute DG-layer repeat overlap, lure overlap, foil best overlap, and DG lure keep ratio."""
    s_bin = (dg_s > 0).float()
    t_bin = (dg_t > 0).float()
    s_norm = s_bin.sum(1).clamp_min(1.0)
    ty = li.lst["types"]
    src = li.lst["paired"]
    rep = (ty == 0) & (src >= 0)
    lur = (ty == 1) & (src >= 0)
    foi = (ty == 2)

    ov_rep = ((t_bin[rep] * s_bin[src[rep]]).sum(1) / s_norm[src[rep]]).mean().item()
    ov_lur = ((t_bin[lur] * s_bin[src[lur]]).sum(1) / s_norm[src[lur]]).mean().item()
    # Best foil overlap across all stored items
    ov_foi_mat = (t_bin[foi] @ s_bin.T) / s_norm[None, :]
    ov_foi_best = ov_foi_mat.max(1).values.mean().item()
    ov_foi_mean = ov_foi_mat.mean().item()

    denom = max(1e-6, ov_rep - ov_foi_mean)
    dg_keep = (ov_lur - ov_foi_mean) / denom
    return {
        "dg_rep_ov": round(ov_rep, 4),
        "dg_lure_ov": round(ov_lur, 4),
        "dg_foil_best": round(ov_foi_best, 4),
        "dg_foil_mean": round(ov_foi_mean, 4),
        "dg_lure_keep": round(dg_keep, 4),
        "dg_active_study": round(s_bin.sum(1).mean().item(), 1),
    }


def run_single_pool_dg_arm(cond, R_val, dg_kind, net_seed, s_set, pairs, dev):
    """Part A: 100% zero-copying N=21,500 single-pool CA3 on StreamDG or DaleConvergentDG."""
    if dg_kind == "StreamDG":
        inp.keep_fractions = e96.qk.keep_recorded
        e71.p39.R["value"] = R_val
        e71.install_spread()
        li = e71.Background(cond, "background", net_seed, 0, pairs)
        u_str = cond.split("_")[0][1:]
        gz = json.loads(e96.r47.gpath(u_str).read_text())
        dg_gain = float(gz["dg"]["gain"])
        dg = rc.StreamDG(inp.N_UNITS, 30000, 600, seed=net_seed)
        dr_s = dg.drive(li.study)
        dr_t = dg.drive(li.test)
        dg_s = fd.dg_inhibition(dr_s, dg_gain)
        dg_t = fd.dg_inhibition(dr_t, dg_gain)
        bursts_s = e96.drive_burst_mask(dr_s, dg_s)
        bursts_t = e96.drive_burst_mask(dr_t, dg_t)
        mossy = rc.MossyFibres(30000, N_FULL, in_degree=280, seed=net_seed)
    elif dg_kind == "DaleConvergentDG":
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
    else:
        raise ValueError(dg_kind)

    dg_m = dg_transfer_metrics(li, dg_s, dg_t)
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

    gen_w = torch.Generator().manual_seed(rc.derive("e102A W", net_seed, dg_kind, cond))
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
    m = e96.phys_metrics(li, J, stored, thorny, cond)
    m.update(dg_m)
    m.update({
        "net_seed": net_seed, "dg": dg_kind, "cond": cond, "R": R_val, "arm": "0.74",
        "d_measured": d_val, "study_gain": study_gain, "recall_gain": g_rec,
    })
    del rec_mps, st
    if dev.type == "mps":
        torch.mps.empty_cache()
    return m


def build_two_layer_e102(cond, R_val, rates_name, arm, mode, r_inh, net_seed,
                         s_set, pairs, dev, study_gains=None):
    """Build 100% zero-copying N=21,500 Watson-segregated PV_T/PV_A + Cui 0.56x PP network for net_seed."""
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

    rates_tup = fd.WATSON_RATES if rates_name == "watson" else fd.SAMMONS_RATES
    exc_s, single_s, ffi_s, thorny, theta = fd.study_parts(s_set, N_FULL, mossy, dg_s, net_seed, bursts_s)
    S = fd.recurrent_scale(N_FULL, thorny, rates_tup, net_seed).float()
    W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)

    pp_scale_vec = torch.where(thorny, torch.tensor(1.0), torch.tensor(e99.PP_ATH_CUI))[None, :]
    act_s = (li.study > 0)
    act_t = (li.test > 0)
    f_st = fd.ach_at(s_set, "study")
    pp_s = e96.compute_perforant_drive(act_s, pp_idx, pp_pot=None, dev=dev) * f_st["pp"] * pp_scale_vec

    cells_st = fd.make_cells(s_set, theta, thorny, phase="study")
    n_study_steps = fd.steps_of(fd.STUDY_WINDOW_MS)
    rec_st = mps_accel.MPSRecurrent(W0 * f_st["rec"], dev=dev)

    def run_study(g_t, g_a):
        return e99.step_dynamics_e99_mps(
            pp_s, rec_st, cells_st, g_t, g_a, n_study_steps,
            w_olm_rel=0.0, std_rec=False,
            mossy=exc_s, facilitation=fd.FACILITATION,
            ffi=ffi_s, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
            mossy_single=single_s,
        ).float()

    if study_gains is None:
        if mode == "single_g":
            g_st_t, g_st_a = e99.calibrate_single_g(run_study, r_inh, e99.TGT_TOTAL, 0.35, 1.5)
        else:
            g_st_t, g_st_a = e99.calibrate_two_pool_alternating(run_study, thorny, e99.TGT_TH, e99.TGT_ATH, 0.62, 0.54)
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


def save_out(out):
    OUT_PATH.write_text(json.dumps(out, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--threads", type=int, default=6)
    ap.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    args = ap.parse_args()

    torch.set_num_threads(args.threads)
    dev = mps_accel.get_device()
    print(f"=== E102: Paper 1 5-Seed Waking Verification (N={N_FULL}, zero copying, dev={dev}) ===", flush=True)

    s_set = e96.get_base_setting()
    pairs = inp.mst_pairs()

    if OUT_PATH.is_file():
        out = json.loads(OUT_PATH.read_text())
        print(f"Resuming from existing {OUT_PATH}", flush=True)
    else:
        out = {
            "experiment": "e102_paper1_5seed",
            "protocol_commit": "5f014cf",
            "N": N_FULL,
            "zero_copying": True,
            "partA_dg_5seed": {},
            "partB_single_g_5seed": {},
            "partC_four_corner_5seed": {},
        }

    # ------------------------------------------------------------------
    # PART A: 5-seed StreamDG vs DaleConvergentDG (single-pool CA3)
    # ------------------------------------------------------------------
    print("\n--- PART A: 5-seed StreamDG vs DaleConvergentDG (R=0.80, 0.74, single-pool CA3) ---", flush=True)
    for cond in ["u0.07_T0.68", "u0.19_T0.68"]:
        u_tag = cond.split("_")[0]
        for dg_kind in ["StreamDG", "DaleConvergentDG"]:
            for net_seed in args.seeds:
                key = f"{u_tag}_{dg_kind}_s{net_seed}"
                if key in out["partA_dg_5seed"]:
                    print(f"  A {key:28s} | skip (cached)", flush=True)
                    continue
                t0 = time.time()
                m = run_single_pool_dg_arm(cond, 0.80, dg_kind, net_seed, s_set, pairs, dev)
                m["seconds"] = round(time.time() - t0, 1)
                out["partA_dg_5seed"][key] = m
                save_out(out)
                print(f"  A {key:28s} | dg_rep={m['dg_rep_ov']:.3f} dg_keep={m['dg_lure_keep']:.3f} "
                      f"CA3 rep={m['exact_copy_overlap']:.3f} keepA={m['keep_ratio_act']:.3f} "
                      f"foil={m['foil_best_overlap']:.3f} d'={m['d_measured']} [{m['seconds']}s]", flush=True)

    # ------------------------------------------------------------------
    # PART B: 5-seed zero-tuning emergent athorny & Watson vs Sammons
    # ------------------------------------------------------------------
    print("\n--- PART B: 5-seed single_g Watson vs Sammons (u0.07_R0.8_0.74, zero subtype tuning) ---", flush=True)
    for rates_name in ["watson", "sammons"]:
        for r_inh in [0.91, 1.00]:
            for net_seed in args.seeds:
                key = f"{rates_name}_r{r_inh:.2f}_s{net_seed}"
                if key in out["partB_single_g_5seed"]:
                    print(f"  B {key:22s} | skip (cached)", flush=True)
                    continue
                t0 = time.time()
                st = build_two_layer_e102("u0.07_T0.68", 0.80, rates_name, "0.74",
                                          "single_g", r_inh, net_seed, s_set, pairs, dev)
                d_val = e81.separation(st["W"], st["stored"], st["thorny"])
                d_val = None if math.isnan(d_val) else round(d_val, 2)
                rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
                g_rec, J = e99.calibrate_and_run_recall_e99(st, rec_mps, "single_g", r_inh, 0.0, "burst_win150")
                m = e99.subtype_recall_metrics(st["li"], J, st["stored"], st["thorny"], "u0.07_T0.68")
                m.update({
                    "net_seed": net_seed, "rates": rates_name, "r_inh": r_inh, "mode": "single_g",
                    "d_measured": d_val, "study_gains": list(st["study_gains"]),
                    "recall_gains": list(g_rec), "athorny_share_study": st["athorny_share_study"],
                    "seconds": round(time.time() - t0, 1),
                })
                out["partB_single_g_5seed"][key] = m
                save_out(out)
                print(f"  B {key:22s} | ath_st={m['athorny_share_study']:.3f} ath_rec={m['athorny_share']:.3f} "
                      f"rep={m['exact_copy_overlap']:.3f} (T:{m['exact_overlap_T']} A:{m['exact_overlap_A']}) "
                      f"keepA={m['keep_ratio_act']:.3f} foil={m['foil_best_overlap']:.3f} d'={d_val} [{m['seconds']}s]", flush=True)
                del rec_mps, st
                if dev.type == "mps":
                    torch.mps.empty_cache()

    # ------------------------------------------------------------------
    # PART C: 5-seed four-corner two_pool_homeo (0.74 & control)
    # ------------------------------------------------------------------
    print("\n--- PART C: 5-seed four-corner two_pool_homeo (Watson PV_T/PV_A + Cui 0.56x PP) ---", flush=True)
    study_cache = {}
    for net_seed in args.seeds:
        for cond in ["u0.07_T0.68", "u0.19_T0.68"]:
            u_tag = cond.split("_")[0]
            for R_val in [0.80, 0.67]:
                for arm in ["0.74", "control"]:
                    key = f"{u_tag}_R{R_val}_{arm}_s{net_seed}"
                    if key in out["partC_four_corner_5seed"]:
                        cached = out["partC_four_corner_5seed"][key]
                        study_cache[(net_seed, cond)] = tuple(cached["study_gains"])
                        print(f"  C {key:24s} | skip (cached)", flush=True)
                        continue
                    t0 = time.time()
                    st = build_two_layer_e102(cond, R_val, "watson", arm, "two_pool_homeo", 1.0,
                                              net_seed, s_set, pairs, dev,
                                              study_gains=study_cache.get((net_seed, cond)))
                    study_cache[(net_seed, cond)] = st["study_gains"]
                    d_val = e81.separation(st["W"], st["stored"], st["thorny"])
                    d_val = None if math.isnan(d_val) else round(d_val, 2)
                    rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
                    g_rec, J = e99.calibrate_and_run_recall_e99(st, rec_mps, "two_pool_homeo", 1.0, 0.0, "burst_win150")
                    m = e99.subtype_recall_metrics(st["li"], J, st["stored"], st["thorny"], cond)
                    m.update({
                        "net_seed": net_seed, "cond": cond, "R": R_val, "arm": arm,
                        "mode": "two_pool_homeo", "rates": "watson", "d_measured": d_val,
                        "study_gains": list(st["study_gains"]), "recall_gains": list(g_rec),
                        "athorny_share_study": st["athorny_share_study"],
                        "seconds": round(time.time() - t0, 1),
                    })
                    out["partC_four_corner_5seed"][key] = m
                    save_out(out)
                    print(f"  C {key:24s} | T={m['joined_T']:5.1f} A={m['joined_A']:4.1f} ath={m['athorny_share']:.3f} "
                          f"rep={m['exact_copy_overlap']:.3f} (T:{m['exact_overlap_T']} A:{m['exact_overlap_A']}) "
                          f"keepA={m['keep_ratio_act']:.3f} foil={m['foil_best_overlap']:.3f} d'={d_val} [{m['seconds']}s]", flush=True)
                    del rec_mps, st
                    if dev.type == "mps":
                        torch.mps.empty_cache()

    print(f"\nE102 COMPLETE -> {OUT_PATH}", flush=True)


if __name__ == "__main__":
    main()
