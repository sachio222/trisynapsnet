"""E100 (docs/e100_protocol.md, pre-registered commit d974c86):
Genuine offline NREM sharp-wave ripples & sequential multi-memory replay under
NREM cholinergic recurrent disinhibition (g_scale in {0.50, 0.60, 0.70, 0.78})
+ CA3-CA3 recurrent STD on Watson-segregated two-layer CA3 (100% zero-copying
N=21,500, strictly zero-mean OU noise).

    python -I scripts/e100_nrem_swr.py --threads 6
"""
import argparse
import json
import math
import statistics
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e99_watson_segregated as e99  # noqa: E402

torch, fd, inp, rc = e99.torch, e99.fd, e99.inp, e99.rc
mps_accel = e99.mps_accel
RES = e99.RES
N_FULL = e99.N_FULL


@torch.no_grad()
def run_swr_bouts_e100(
    st, rec_mps, g_pv_t, g_pv_a, w_olm_rel, u0_std, tau_std_ms, ablate_athorny,
    sigma_n=0.85, n_bouts=8, dur_ms=6000.0, burn_ms=200.0, seed=100,
):
    """Run n_bouts parallel 6-second NREM bouts under strictly zero-mean OU noise,
    logging full event-level ripple list for independent audit."""
    dev = rec_mps.dev
    c = st["cells_rec"]
    N = st["N"]
    B = n_bouts
    n_steps = int(round(dur_ms / fd.DT_MS))
    burn_steps = int(round(burn_ms / fd.DT_MS))
    std_on = (u0_std > 0.0)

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
    V_olm = torch.zeros((B, 1), device=dev, dtype=torch.float32)
    inh_olm = torch.zeros((B, 1), device=dev, dtype=torch.float32)
    u_olm = torch.full((B, 1), e99.U0_OLM, device=dev, dtype=torch.float32)
    x_rec = torch.ones((B, N), device=dev, dtype=torch.float32) if std_on else None
    noise = torch.zeros((B, N), device=dev, dtype=torch.float32)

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
    keep_olm = math.exp(-dt / e99.TAU_OLM_MS)
    keep_ipsc_olm = math.exp(-dt / e99.TAU_IPSC_OLM_MS)
    keep_fac_olm = math.exp(-dt / e99.TAU_FAC_OLM_MS)
    keep_rec_std = math.exp(-dt / tau_std_ms) if std_on else 1.0
    keep_n = math.exp(-dt / 10.0)
    noise_step_sd = float(sigma_n) * float(fd.THETA_IN_VIVO) * math.sqrt(1.0 - keep_n * keep_n)
    out_tol = float(fd.OUT_TOL)

    g_t = float(g_pv_t)
    g_a = float(g_pv_a)
    g_olm = float(w_olm_rel * g_t)
    pop_norm = 0.02 * N

    stored_d = st["stored"].to(dev, dtype=torch.float32)
    stored_norm = stored_d.sum(dim=1).clamp_min(1.0)[None, :]
    stored_T = stored_d.T.contiguous()

    gen = torch.Generator(device=dev)
    gen.manual_seed(seed)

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
    window = None

    T_trace = n_steps - burn_steps
    act_T_tr = torch.zeros((B, T_trace), dtype=torch.int32)
    act_A_tr = torch.zeros((B, T_trace), dtype=torch.int32)
    n_ov = (T_trace + 4) // 5
    o1_tr = torch.zeros((B, n_ov), dtype=torch.float32)
    o2_tr = torch.zeros((B, n_ov), dtype=torch.float32)
    id1_tr = torch.zeros((B, n_ov), dtype=torch.int32)

    for k in range(n_steps):
        z = torch.randn((B, N), device=dev, dtype=torch.float32, generator=gen)
        noise = keep_n * noise + noise_step_sd * z
        E = R + noise
        syn = keep_e * syn + (1.0 - keep_e) * E

        out_T = (out * t_mask).sum(dim=1, keepdim=True)
        out_A = (out * a_mask).sum(dim=1, keepdim=True)
        inh_pv_t = keep_ipsc * inh_pv_t + (1.0 - keep_ipsc) * g_t * (out_T + e99.W_AT_WATSON * out_A)
        inh_pv_a = keep_ipsc * inh_pv_a + (1.0 - keep_ipsc) * g_a * (out_A + e99.W_TA_WATSON * out_T)
        if g_olm > 0.0:
            inh_olm = keep_ipsc_olm * inh_olm + (1.0 - keep_ipsc_olm) * g_olm * V_olm
            out_tot = out_T + out_A
            V_olm = keep_olm * V_olm + (1.0 - keep_olm) * (u_olm * out_tot)
            a_pop = out_tot / pop_norm
            u_olm = (e99.U0_OLM + (u_olm - e99.U0_OLM) * keep_fac_olm
                     + e99.U_INC_OLM * (1.0 - u_olm) * a_pop * (dt / 10.0)).clamp(e99.U0_OLM, 1.0)

        inh_cell = torch.where(thorny_d[None, :], inh_pv_t, inh_pv_a)
        if g_olm > 0.0:
            inh_cell = inh_cell + inh_olm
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
            since = torch.where(whole >= 1, torch.zeros_like(since), since)
            left = (left - 1).clamp_min(0)
        out = rate_now * out_win
        if beta is not None:
            w = w * adapt_keep + beta * rate_now * per_step

        if x_rec is not None:
            eff_out = out * x_rec
            x_rec = (1.0 - (1.0 - x_rec) * keep_rec_std - u0_std * rate_now * per_step * x_rec).clamp(0.0, 1.0)
        else:
            eff_out = out

        diff = eff_out - used
        move = (diff.abs() > out_tol) | ((eff_out > 0) != (used > 0))
        if move.any():
            change = torch.where(move, diff, torch.zeros_like(diff))
            R = R + rec_mps.delta(change)
            used = used + change
        r = new

        if k >= burn_steps:
            idx = k - burn_steps
            act_bin = (rate_now > 0).float()
            act_T_tr[:, idx] = (act_bin * t_mask).sum(dim=1).to("cpu", dtype=torch.int32)
            act_A_tr[:, idx] = (act_bin * a_mask).sum(dim=1).to("cpu", dtype=torch.int32)
            if idx % 5 == 0:
                oi = idx // 5
                ov = (act_bin @ stored_T) / stored_norm
                top2 = ov.topk(2, dim=1)
                o1_tr[:, oi] = top2.values[:, 0].cpu()
                o2_tr[:, oi] = top2.values[:, 1].cpu()
                id1_tr[:, oi] = top2.indices[:, 0].to("cpu", dtype=torch.int32)

    del stored_d, stored_T
    if dev.type == "mps":
        torch.mps.empty_cache()

    hi_thr = round(0.005 * N)  # 108
    lo_thr = round(0.002 * N)  # 43

    all_durs, all_peaks_tot, all_peaks_T, all_peaks_A, all_o1, all_o2, all_iris = [], [], [], [], [], [], []
    bout_events, bout_distinct_mems, bout_transitions = [], [], []
    event_log = []  # Full auditable event log for bout 0 & 1 (capped at 60 events)
    n_locked_end = 0
    max_T_all = int(act_T_tr.max().item())
    max_A_all = int(act_A_tr.max().item())
    max_tot_all = int((act_T_tr + act_A_tr).max().item())

    for b in range(B):
        tot = (act_T_tr[b] + act_A_tr[b]).tolist()
        t_arr = act_T_tr[b].tolist()
        a_arr = act_A_tr[b].tolist()
        in_ev = False
        ev_start = 0
        last_end = None
        mems_this_bout = []
        ev_count = 0

        for t_i, val in enumerate(tot):
            if not in_ev and val >= hi_thr:
                in_ev = True
                ev_start = t_i
                if last_end is not None:
                    all_iris.append((ev_start - last_end) * dt)
            elif in_ev and val < lo_thr:
                in_ev = False
                ev_end = t_i
                dur = (ev_end - ev_start) * dt
                pk_tot = max(tot[ev_start:ev_end])
                pk_T = max(t_arr[ev_start:ev_end])
                pk_A = max(a_arr[ev_start:ev_end])
                all_durs.append(dur)
                all_peaks_tot.append(pk_tot)
                all_peaks_T.append(pk_T)
                all_peaks_A.append(pk_A)
                oi0 = ev_start // 5
                oi1 = max(oi0 + 1, (ev_end + 4) // 5)
                sub_o1 = o1_tr[b, oi0:oi1]
                sub_o2 = o2_tr[b, oi0:oi1]
                sub_id = id1_tr[b, oi0:oi1]
                pk_idx = int(sub_o1.argmax().item())
                pk_o1 = round(float(sub_o1[pk_idx].item()), 3)
                pk_o2 = round(float(sub_o2[pk_idx].item()), 3)
                pk_id = int(sub_id[pk_idx].item())
                all_o1.append(pk_o1)
                all_o2.append(pk_o2)
                if pk_o1 >= 0.35:
                    mems_this_bout.append(pk_id)
                if b < 2 and len(event_log) < 60:
                    event_log.append({
                        "bout": b, "start_ms": round(ev_start * dt, 1), "dur_ms": round(dur, 1),
                        "pk_tot": pk_tot, "pk_T": pk_T, "pk_A": pk_A,
                        "o1": pk_o1, "o2": pk_o2, "mem_id": pk_id, "locked": False,
                    })
                ev_count += 1
                last_end = ev_end

        if in_ev:
            n_locked_end += 1
            dur = (len(tot) - ev_start) * dt
            pk_tot = max(tot[ev_start:])
            pk_T = max(t_arr[ev_start:])
            pk_A = max(a_arr[ev_start:])
            all_durs.append(dur)
            all_peaks_tot.append(pk_tot)
            all_peaks_T.append(pk_T)
            all_peaks_A.append(pk_A)
            oi0 = ev_start // 5
            sub_o1 = o1_tr[b, oi0:]
            sub_o2 = o2_tr[b, oi0:]
            sub_id = id1_tr[b, oi0:]
            pk_idx = int(sub_o1.argmax().item())
            pk_o1 = round(float(sub_o1[pk_idx].item()), 3)
            pk_o2 = round(float(sub_o2[pk_idx].item()), 3)
            pk_id = int(sub_id[pk_idx].item())
            all_o1.append(pk_o1)
            all_o2.append(pk_o2)
            if pk_o1 >= 0.35:
                mems_this_bout.append(pk_id)
            if b < 2 and len(event_log) < 60:
                event_log.append({
                    "bout": b, "start_ms": round(ev_start * dt, 1), "dur_ms": round(dur, 1),
                    "pk_tot": pk_tot, "pk_T": pk_T, "pk_A": pk_A,
                    "o1": pk_o1, "o2": pk_o2, "mem_id": pk_id, "locked": True,
                })
            ev_count += 1

        bout_events.append(ev_count)
        bout_distinct_mems.append(len(set(mems_this_bout)))
        bout_transitions.append(sum(1 for j in range(1, len(mems_this_bout)) if mems_this_bout[j] != mems_this_bout[j - 1]))

    def pct(vals, q):
        if not vals:
            return None
        sv = sorted(vals)
        return round(sv[max(0, min(len(sv) - 1, int(round(q * (len(sv) - 1)))))], 1)

    return {
        "n_bouts": B, "sigma_n": sigma_n, "g_pv_t": round(g_t, 5), "g_pv_a": round(g_a, 5),
        "w_olm_rel": w_olm_rel, "u0_std": u0_std, "tau_std_ms": tau_std_ms,
        "ablate_athorny": ablate_athorny,
        "total_events": sum(bout_events), "events_per_bout": round(sum(bout_events) / B, 2),
        "events_per_sec": round(sum(bout_events) / (B * (dur_ms - burn_ms) / 1000.0), 3),
        "locked_at_end_bouts": n_locked_end,
        "dur_med_ms": pct(all_durs, 0.5), "dur_iqr_ms": [pct(all_durs, 0.25), pct(all_durs, 0.75)],
        "iri_med_ms": pct(all_iris, 0.5),
        "peak_tot_med": pct(all_peaks_tot, 0.5), "peak_T_med": pct(all_peaks_T, 0.5), "peak_A_med": pct(all_peaks_A, 0.5),
        "peak_o1_med": round(statistics.median(all_o1), 3) if all_o1 else None,
        "peak_o2_med": round(statistics.median(all_o2), 3) if all_o2 else None,
        "distinct_mems_per_bout": round(sum(bout_distinct_mems) / B, 2),
        "transitions_per_bout": round(sum(bout_transitions) / B, 2),
        "max_tot_cells": max_tot_all, "max_T_cells": max_T_all, "max_A_cells": max_A_all,
        "max_tot_frac": round(max_tot_all / N, 4),
        "mean_T_cells": round(act_T_tr.float().mean().item(), 1),
        "mean_A_cells": round(act_A_tr.float().mean().item(), 1),
        "sample_events_b01": event_log,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--threads", type=int, default=6)
    a = ap.parse_args()
    torch.set_num_threads(a.threads)
    dev = mps_accel.get_device()
    print(f"E100 starting (TRUE zero-copying N={N_FULL} NREM SWRs) on device={dev}", flush=True)

    s_set = e99.e96.get_base_setting()
    pairs = inp.mst_pairs()
    pa = json.loads((RES / "e99_partA_watson_seg_N21500.json").read_text())["partA2_two_pool_homeo"]
    out_path = RES / "e100_nrem_swr_N21500.json"
    res = json.loads(out_path.read_text()) if out_path.is_file() else {
        "experiment": "e100_nrem_swr", "N": N_FULL, "zero_copying": True, "runs": {}
    }
    runs = res["runs"]

    # 1. Primary 0.74 arm (run gs=[0.70, 0.60, 0.78, 0.50] with std_mod & std_strong first!)
    pa0 = pa["u0.07_R0.8_olm0.00_0.74"]
    st74 = e99.build_network_e99("u0.07_T0.68", 0.8, "watson", 0.0, "0.74",
                                 "two_pool_homeo", 1.0, s_set, pairs, dev,
                                 study_gains=tuple(pa0["study_gains"]))
    rec74 = mps_accel.MPSRecurrent(st74["W"], dev=dev)
    gt74, ga74 = pa0["recall_gains"]

    # Ordered so primary STD_rec runs print immediately in the first 3 minutes!
    schedule_74 = []
    for gs in [0.70, 0.60, 0.78, 0.50]:
        schedule_74.append((gs, "std_mod", 0.25, 600.0, 0.0, False))
        schedule_74.append((gs, "std_strong", 0.40, 400.0, 0.0, False))
        schedule_74.append((gs, "std_off", 0.0, 600.0, 0.0, False))
    for gs in [0.70, 0.60, 0.78, 0.50]:
        for std_name, u0, tau in [("std_mod", 0.25, 600.0), ("std_off", 0.0, 600.0)]:
            schedule_74.append((gs, std_name, u0, tau, 0.0, True))
            schedule_74.append((gs, std_name, u0, tau, 0.35, False))
            schedule_74.append((gs, std_name, u0, tau, 0.35, True))

    for gs, std_name, u0, tau, w_olm, abl in schedule_74:
        rkey = f"0.74_gs{gs:.2f}_{std_name}_olm{w_olm:.2f}_ath{int(not abl)}"
        if rkey in runs:
            print("E100 skip:", rkey, flush=True)
            continue
        t0 = time.time()
        m = run_swr_bouts_e100(
            st74, rec74, gt74 * gs, ga74 * gs, w_olm, u0, tau, abl,
            sigma_n=0.85, n_bouts=8, dur_ms=6000.0, burn_ms=200.0, seed=100,
        )
        m["arm"] = "0.74"
        m["g_scale"] = gs
        m["std_cfg"] = std_name
        m["seconds"] = round(time.time() - t0, 1)
        runs[rkey] = m
        print(f"E100 {rkey}: ev/b={m['events_per_bout']} ({m['events_per_sec']}Hz) dur={m['dur_med_ms']}ms iqr={m['dur_iqr_ms']} iri={m['iri_med_ms']}ms pk={m['peak_tot_med']}(T:{m['peak_T_med']},A:{m['peak_A_med']}) o1={m['peak_o1_med']} o2={m['peak_o2_med']} mems={m['distinct_mems_per_bout']} tr={m['transitions_per_bout']} maxF={m['max_tot_frac']} lock={m['locked_at_end_bouts']} ({m['seconds']}s)", flush=True)
        out_path.write_text(json.dumps(res, indent=1))

    del rec74, st74
    if dev.type == "mps":
        torch.mps.empty_cache()

    # 2. Physiological control arm check (8 conditions)
    pac = pa["u0.07_R0.8_olm0.00_control"]
    st_c = e99.build_network_e99("u0.07_T0.68", 0.8, "watson", 0.0, "control",
                                 "two_pool_homeo", 1.0, s_set, pairs, dev,
                                 study_gains=tuple(pac["study_gains"]))
    rec_c = mps_accel.MPSRecurrent(st_c["W"], dev=dev)
    gtc, gac = pac["recall_gains"]
    for gs in [0.70, 0.60, 0.78, 0.50]:
        for std_name, u0, tau in [("std_mod", 0.25, 600.0), ("std_off", 0.0, 600.0)]:
            rkey = f"control_gs{gs:.2f}_{std_name}_olm0.00_ath1"
            if rkey in runs:
                continue
            t0 = time.time()
            m = run_swr_bouts_e100(
                st_c, rec_c, gtc * gs, gac * gs, 0.0, u0, tau, False,
                sigma_n=0.85, n_bouts=8, dur_ms=6000.0, burn_ms=200.0, seed=100,
            )
            m["arm"] = "control"
            m["g_scale"] = gs
            m["std_cfg"] = std_name
            m["seconds"] = round(time.time() - t0, 1)
            runs[rkey] = m
            print(f"E100 {rkey}: ev/b={m['events_per_bout']} ({m['events_per_sec']}Hz) dur={m['dur_med_ms']}ms iqr={m['dur_iqr_ms']} iri={m['iri_med_ms']}ms pk={m['peak_tot_med']}(T:{m['peak_T_med']},A:{m['peak_A_med']}) o1={m['peak_o1_med']} mems={m['distinct_mems_per_bout']} tr={m['transitions_per_bout']} maxF={m['max_tot_frac']} lock={m['locked_at_end_bouts']} ({m['seconds']}s)", flush=True)
            out_path.write_text(json.dumps(res, indent=1))

    print("E100 COMPLETE ->", out_path, flush=True)


if __name__ == "__main__":
    main()
