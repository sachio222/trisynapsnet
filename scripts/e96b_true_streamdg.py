"""E96b (docs/e96b_protocol.md, pre-registered commit 1674d33):
True zero-copying N=21,500 verification of E85/E88/E91 (StreamDG unchanged).

Eliminates E81's 6.3x copying completely across the entire StreamDG baseline progression:
  - rand_56ms   (random independent 65% granule bursting, 56 ms window — E85/E88 baseline)
  - drive_56ms  (drive-determined top-65% granule bursting, 56 ms window — E91 burst_only)
  - drive_win150 (drive-determined top-65% granule bursting, 150 ms settled window — E91 burst_win150)
across u in {0.07, 0.19} x R in {1.0, 0.80} x arm in {control, 0.74} on s0 l0.
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e96_true_fullscale as e96  # noqa: E402
import e71_run as e71             # noqa: E402

torch, fd, inp, rc = e96.torch, e96.fd, e96.inp, e96.rc
mps_accel = e96.mps_accel
e94, e81 = e96.e94, e96.e81
RES = e96.RES

N_FULL = 21500


def random_burst_mask(active, seed, tag):
    """Exact independent random 65% granule bursting matching foundations.Shared."""
    g = torch.Generator().manual_seed(rc.derive("e96b rand_burst", seed, tag))
    return (active > 0) & (torch.rand(active.shape, generator=g) < fd.GRANULE_BURST_SHARE)


def build_streamdg_true_N(cond, R_val, burst_mode, arm, s_set, pairs, dev, study_gain=None):
    """Build 100% genuine zero-copying N=21,500 CA3 on unchanged StreamDG + global MossyFibres."""
    inp.keep_fractions = e96.qk.keep_recorded
    if R_val < 1.0:
        e71.p39.R["value"] = R_val
        e71.install_spread()
        li = e71.Background(cond, "background", 0, 0, pairs)
    else:
        li = inp.ListInputs(cond, "background", 0, 0, pairs)

    u_str = cond.split("_")[0][1:]
    gz = json.loads(e96.r47.gpath(u_str).read_text())
    dg_gain = float(gz["dg"]["gain"])

    net_seed = 0  # seed=0, lst_idx=0
    dg = rc.StreamDG(inp.N_UNITS, 30000, 600, seed=net_seed)
    dr_s = dg.drive(li.study)
    dr_t = dg.drive(li.test)
    dg_s = fd.dg_inhibition(dr_s, dg_gain)
    dg_t = fd.dg_inhibition(dr_t, dg_gain)

    if burst_mode == "rand":
        bursts_s = random_burst_mask(dg_s, net_seed, "study")
        bursts_t = random_burst_mask(dg_t, net_seed, "test")
    elif burst_mode == "drive":
        bursts_s = e96.drive_burst_mask(dr_s, dg_s)
        bursts_t = e96.drive_burst_mask(dr_t, dg_t)
    else:
        raise ValueError(burst_mode)

    # True N=21,500 independent CA3 cells with standard global MossyFibres (280/cell) & PP (3,750/cell)
    mossy = rc.MossyFibres(30000, N_FULL, in_degree=280, seed=net_seed)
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
    if study_gain is None:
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

    gen_w = torch.Generator().manual_seed(rc.derive("e96b W", net_seed, burst_mode, arm))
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
    cells_rec.inh_scale = torch.where(thorny, torch.tensor(1.0), torch.tensor(float(fd.ATHORNY_INHIBITION)))

    return {
        "li": li, "N": N_FULL, "study_gain": study_gain, "dg_gain": dg_gain,
        "dg_active_study": round(dg_s.sum(1).mean().item(), 1),
        "stored": stored, "thorny": thorny, "W": W,
        "pp_t": pp_t, "exc_t": exc_t, "single_t": single_t, "ffi_t": ffi_t,
        "cells_rec": cells_rec,
    }


def main():
    torch.set_num_threads(6)
    dev = mps_accel.get_device()
    print(f"E96b starting (TRUE zero-copying N={N_FULL}, StreamDG unchanged) on device={dev}", flush=True)
    s_set = e96.get_base_setting()
    pairs = inp.mst_pairs()
    out_path = RES / "e96b_true_streamdg_N21500.json"
    res = json.loads(out_path.read_text()) if out_path.is_file() else {
        "experiment": "e96b_true_streamdg", "N": N_FULL, "zero_copying": True, "corners": {}
    }

    study_cache = {}
    for cond in ["u0.07_T0.68", "u0.19_T0.68"]:
        u_tag = cond.split("_")[0]
        for R_val in [1.0, 0.8]:
            ckey = f"{u_tag}_R{R_val}"
            c_out = res["corners"].setdefault(ckey, {})
            for burst_mode, variants in [("rand", ["burst_only"]), ("drive", ["burst_only", "burst_win150"])]:
                for arm in ["control", "0.74"]:
                    need = [v for v in variants if f"{burst_mode}_{v}_{arm}" not in c_out]
                    if not need:
                        continue
                    t0 = time.time()
                    sg_key = (cond, burst_mode)
                    st = build_streamdg_true_N(cond, R_val, burst_mode, arm, s_set, pairs, dev,
                                               study_gain=study_cache.get(sg_key))
                    study_cache[sg_key] = st["study_gain"]
                    d_val = round(e81.separation(st["W"], st["stored"], st["thorny"]), 2)
                    rec_mps = mps_accel.MPSRecurrent(st["W"], dev=dev)
                    for variant in need:
                        t1 = time.time()
                        g_rec, _ = e96.bisect_recall_gain(st, rec_mps, variant=variant)
                        J = e96.run_recall_mps(st, rec_mps, g_rec, variant=variant, n_les=0)
                        m = e96.phys_metrics(st["li"], J, st["stored"], st["thorny"], cond)
                        m.update({
                            "N": N_FULL, "zero_copying": True, "dg": "StreamDG",
                            "burst_mode": burst_mode, "variant": variant, "arm": arm,
                            "d_measured": d_val, "dg_gain": st["dg_gain"],
                            "dg_active_study": st["dg_active_study"],
                            "study_gain": st["study_gain"], "recall_gain": g_rec,
                            "seconds": round(time.time() - t1, 1),
                        })
                        key = f"{burst_mode}_{variant}_{arm}"
                        c_out[key] = m
                        print(f"E96b {ckey} {key}: d'={d_val} rep={m['exact_copy_overlap']} keepN={m['keep_ratio_nom']} keepA={m['keep_ratio_act']} foil={m['foil_best_overlap']} ath={m['athorny_share']} ({m['seconds']}s)", flush=True)
                    del rec_mps, st
                    if dev.type == "mps":
                        torch.mps.empty_cache()
                    out_path.write_text(json.dumps(res, indent=1))
    print("E96b COMPLETE ->", out_path, flush=True)


if __name__ == "__main__":
    main()
