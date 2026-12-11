"""E109: Frozen-gain check across plasticity rules.

Fits two-pool recall gains once under p = 0.30 on bg0, then applies those exact
gains unchanged (zero refit) to p = 0.30, p = 0.80, and uniform +25% at two
corners (u = 0.07, R = 0.80 and u = 0.19, R = 0.67), 5 seeds, both lists.

Pre-registered in docs/e109_protocol.md (commit f3c8612) prior to writing this script.
"""
import argparse
import math
import sys
import time
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import e108_final_fillin as e108  # noqa: E402
e107 = e108.e107
e99, e103, e106 = e107.e99, e107.e103, e107.e106
fd, inp, rc, mps_accel = e107.fd, e107.inp, e107.rc, e107.mps_accel
e96, e93, e92, e81 = e107.e96, e107.e93, e107.e92, e107.e81

RES_DIR = ROOT / "results"
OUT_PATH = RES_DIR / "e109_frozen_gain_N21500.json"

N_FULL = e108.N_FULL
N_LAM = e108.N_LAM
SEEDS = e108.SEEDS
RAMP_MS = e108.RAMP_MS

CORNERS = [
    ("u0.07_T0.68", 0.80),
    ("u0.19_T0.68", 0.67),
]
SPECS = ["p0.30", "p0.80", "u0.25"]


def trial_type_counts(li, J):
    """Mean active cells separated by test trial type (0=repeat, 1=lure, 2=foil)."""
    ty = li.lst["types"]
    cnt = (J > 0).float().sum(dim=1)
    out = {}
    for code, name in ((0, "joined_rep"), (1, "joined_lure"), (2, "joined_foil")):
        m = (ty == code)
        out[name] = round(cnt[m].mean().item(), 1) if m.any() else None
    return out


def run_e109(s_set, pairs, dev):
    print("\n================ E109: FROZEN-GAIN CHECK (p0.30 GAINS -> p0.80, u0.25) ================", flush=True)
    out = e108.load_json(OUT_PATH, {
        "experiment": "e109_frozen_gain",
        "protocol_commit": "f3c8612",
        "N": N_FULL,
        "load": 128,
        "window_ms": 150,
        "ramp_ms": RAMP_MS,
        "gain_source": "p0.30_bg_frozen",
        "runs": {},
    })
    runs = out["runs"]

    for cond, R_val in CORNERS:
        u_tag = cond.split("_")[0]
        r_tag = f"R{R_val:.2f}"
        for s in SEEDS:
            need_any = any(
                (f"{u_tag}_{r_tag}_{sp}_bg_s{s}" not in runs or f"{u_tag}_{r_tag}_{sp}_eval_s{s}" not in runs)
                for sp in SPECS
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

            # Step 1: Fit recall gains ONCE under p = 0.30 on bg0, then freeze unchanged.
            gen_p30_bg = torch.Generator().manual_seed(rc.derive("e107P2 bg", s, cond, r_tag, "p0.30"))
            W_p30_bg, pmask_p30_bg = e108.build_weights_e108("p0.30", S, stored_bg, gen_p30_bg)
            rec_p30_bg = mps_accel.MPSRecurrent(W_p30_bg, dev=dev)

            def run_rec_p30_bg(gt, ga):
                return e107.step_dynamics_e107_mps(
                    pp_t_bg, rec_p30_bg, cells_rec, gt, ga, n_rec_steps,
                    w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
                    mossy=exc_t_bg, facilitation=fd.FACILITATION,
                    ffi=ffi_t_bg, ffi_from=ffi_from, mossy_single=sgl_t_bg, count_from=cf_rec,
                ).float()

            gt_frozen, ga_frozen = e106.calibrate_two_pool_fast(
                run_rec_p30_bg, thorny, e99.TGT_TH, e99.TGT_ATH, 1.75, 4.2, warm=False
            )
            del rec_p30_bg, W_p30_bg, pmask_p30_bg
            if dev.type == "mps":
                torch.mps.empty_cache()

            # Step 2: Evaluate p0.30, p0.80, and u0.25 with (gt_frozen, ga_frozen) unchanged.
            for sp in SPECS:
                k_bg = f"{u_tag}_{r_tag}_{sp}_bg_s{s}"
                k_ev = f"{u_tag}_{r_tag}_{sp}_eval_s{s}"
                if k_bg in runs and k_ev in runs:
                    continue

                # Background split
                gen_bg = torch.Generator().manual_seed(rc.derive("e107P2 bg", s, cond, r_tag, sp))
                W_bg, pmask_bg = e108.build_weights_e108(sp, S, stored_bg, gen_bg)
                d_bg = e81.separation(W_bg, stored_bg, thorny)
                rec_bg = mps_accel.MPSRecurrent(W_bg, dev=dev)
                J_bg = e107.step_dynamics_e107_mps(
                    pp_t_bg, rec_bg, cells_rec, gt_frozen, ga_frozen, n_rec_steps,
                    w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
                    mossy=exc_t_bg, facilitation=fd.FACILITATION,
                    ffi=ffi_t_bg, ffi_from=ffi_from, mossy_single=sgl_t_bg, count_from=cf_rec,
                ).float()
                m_bg = e103.thorny_and_full_metrics(li_bg, J_bg, stored_bg, thorny, cond)
                m_bg.update(trial_type_counts(li_bg, J_bg))
                if pmask_bg is not None:
                    m_bg.update(e108.plateau_split_metrics(li_bg, J_bg, stored_bg, pmask_bg, thorny))
                m_bg.update({
                    "net_seed": s, "cond": cond, "R": R_val, "spec": sp, "ramp_ms": RAMP_MS,
                    "split": "background", "d_measured": None if math.isnan(d_bg) else round(d_bg, 2),
                    "study_gains": [gt_st, ga_st], "recall_gains_frozen": [gt_frozen, ga_frozen],
                })
                del rec_bg, W_bg
                if dev.type == "mps":
                    torch.mps.empty_cache()

                # Held-out eval split
                gen_ev = torch.Generator().manual_seed(rc.derive("e107P2 ev", s, cond, r_tag, sp))
                W_ev, pmask_ev = e108.build_weights_e108(sp, S, stored_ev, gen_ev)
                d_ev = e81.separation(W_ev, stored_ev, thorny)
                rec_ev = mps_accel.MPSRecurrent(W_ev, dev=dev)
                J_ev = e107.step_dynamics_e107_mps(
                    pp_t_ev, rec_ev, cells_rec, gt_frozen, ga_frozen, n_rec_steps,
                    w_at=e99.W_AT_WATSON, w_ta=e99.W_TA_WATSON,
                    mossy=exc_t_ev, facilitation=fd.FACILITATION,
                    ffi=ffi_t_ev, ffi_from=ffi_from, mossy_single=sgl_t_ev, count_from=cf_rec,
                ).float()
                m_ev = e103.thorny_and_full_metrics(li_ev, J_ev, stored_ev, thorny, cond)
                m_ev.update(trial_type_counts(li_ev, J_ev))
                if pmask_ev is not None:
                    m_ev.update(e108.plateau_split_metrics(li_ev, J_ev, stored_ev, pmask_ev, thorny))
                m_ev.update({
                    "net_seed": s, "cond": cond, "R": R_val, "spec": sp, "ramp_ms": RAMP_MS,
                    "split": "eval", "d_measured": None if math.isnan(d_ev) else round(d_ev, 2),
                    "study_gains": [gt_st, ga_st], "recall_gains_frozen": [gt_frozen, ga_frozen],
                })
                del rec_ev, W_ev
                if dev.type == "mps":
                    torch.mps.empty_cache()

                runs[k_bg] = m_bg
                runs[k_ev] = m_ev
                e108.save_json(OUT_PATH, out)
                p_str = ""
                if pmask_ev is not None:
                    p_str = f" | plat={m_ev['rep_plateau']:.3f} nonplat={m_ev['rep_nonplateau']:.3f}"
                print(f"  [E109] {u_tag} {r_tag} {sp:5s} s{s} | joined={m_ev['joined_all']:5.1f} (rep {m_ev['joined_rep']:5.1f}) "
                      f"| ev rep={m_ev['exact_copy_overlap']:.3f} keepA={m_ev['keep_ratio_act']:.3f}{p_str}", flush=True)

            del S, pp_t_bg, pp_t_ev, exc_t_bg, sgl_t_bg, ffi_t_bg, exc_t_ev, sgl_t_ev, ffi_t_ev
            if dev.type == "mps":
                torch.mps.empty_cache()
            print(f"  [E109] Done {u_tag} {r_tag} s{s} in {time.time() - t0:.1f}s", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--threads", type=int, default=6)
    args = ap.parse_args()

    torch.set_num_threads(args.threads)
    dev = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
    print(f"E109 running on device={dev}, threads={args.threads}", flush=True)

    s_set = e96.get_base_setting()
    pairs = inp.mst_pairs()
    run_e109(s_set, pairs, dev)
    print("\nE109 complete!", flush=True)


if __name__ == "__main__":
    main()
