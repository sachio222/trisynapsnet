"""E95 (docs/e95_protocol.md): Offline sleep dynamics in full-scale (N=21,500) biophysical CA3 —
Part A: NREM slow-wave sleep, sharp-wave ripple (SWR) replay, athorny ignition & ablation,
        and Watson (2025) vs. Sammons (2024) subtype wiring comparison.
Part B: REM sleep (high ACh) drifting internal cortical drive & hybrid "dream" recombination.

Runs on Apple Silicon MPS fp32 (M5 Pro).

    python -I scripts/e95_sleep_swr_rem.py nrem
    python -I scripts/e95_sleep_swr_rem.py rem
    python -I scripts/e95_sleep_swr_rem.py all
"""
import argparse
import copy
import json
import math
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e94_fullscale_mst as e94   # noqa: E402
import e93_mst_lesion as e93      # noqa: E402
import e92_dale_dg as e92         # noqa: E402
import e91_mps as mps_accel       # noqa: E402
import e82_inhibition as e82      # noqa: E402
import e81_dynamics as e81        # noqa: E402

torch, fd, inp, rc = e94.torch, e94.fd, e94.inp, e94.rc
pr, qk, sc, ci = e94.pr, e94.qk, e94.sc, e94.ci
r47, r37 = e94.r47, e94.r37
RES = r37.RESULTS

N_FULL = 21500
N_LAM = 10


def setup_base_environment():
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e82.e78.install()

    orig_study_init = fd.Study.__init__

    def drive_burst_mask(drive, active):
        out = torch.zeros_like(active, dtype=torch.bool)
        for i in range(active.shape[0]):
            on = (active[i] > 0).nonzero().flatten()
            if len(on) == 0:
                continue
            n_burst = max(1, int(round(fd.GRANULE_BURST_SHARE * len(on))))
            top = drive[i, on].topk(n_burst).indices
            out[i, on[top]] = True
        return out

    def study_init_live_drive_bursts(self, shared, condition, cfg, gains, keep_weights=False):
        s_ = fd.SETTINGS[condition]
        dg_s, dg_t = fd.dg_responses(s_, shared.drive_study, shared.drive_test, gains, cfg)
        old_bs, old_bt = shared.bursts_study, shared.bursts_test
        shared.bursts_study = drive_burst_mask(shared.drive_study, dg_s)
        shared.bursts_test = drive_burst_mask(shared.drive_test, dg_t)
        try:
            orig_study_init(self, shared, condition, cfg, gains, keep_weights=keep_weights)
        finally:
            shared.bursts_study, shared.bursts_test = old_bs, old_bt

    fd.Study.__init__ = study_init_live_drive_bursts
    e92.N_COLS_EC = 2048
    e92.ColumnarInputs.R_VALUE = 0.80
    inp.ListInputs = e92.ColumnarInputs
    rc.MossyFibres = e93.LamellarMossyFibres

    def make_dale_dg(in_dim, units, k, gamma=0.95, knockout=0.25, seed=0, block=512):
        return e92.DaleConvergentDG(in_dim, units, k, gamma, knockout, seed=seed, block=block,
                                    d_ec=2048, n_cols=4, syn_per_col=10, log_sd=1.0, per_cell_norm=True)

    rc.StreamDG = make_dale_dg
    return make_dale_dg


def prepare_encoded_network(cond="u0.07_T0.68", threads=6):
    """Encode 128 memories using locked E94 study setup and return lifted 21,500-cell components."""
    torch.set_num_threads(threads)
    make_dale_dg = setup_base_environment()

    li0 = e92.ColumnarInputs(cond, "background", 0, 0)
    dg_cal = make_dale_dg(inp.N_UNITS, 30000, 600, seed=0)
    dg_gain, dg_mean, _ = e93.calibrate_lamellar_dg_gain(dg_cal, li0.study, N_LAM)
    print(f"E95 calibrated lamellar DG gain = {dg_gain:.6g} (active {dg_mean:.1f})", flush=True)

    cfg, base = pr.e34.setup(threads)
    u = cond.split("_")[0][1:]
    gz = json.loads(r47.gpath(u).read_text())
    pairs = inp.mst_pairs()

    with pr.patched({"mossy_recall": 1.0}), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(r47.OVER)
        s["rates"] = fd.WATSON_RATES
        ltp = s["rec_ltp"]
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = dg_gain
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": gz["study"]["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}

        cap = e94.capture_list_3400(cond, "background", 0, 0, cfg, g, name, pairs, dg_gain)
        mem0 = e81.CAP["mem"]
        pp_obj = mem0.pp
        s_pp_naive = s["naive"]
        s_pp_ltp = s["pp_ltp"]

    gen_lift = torch.Generator().manual_seed(rc.derive("e94 lift", "background", 0, 0))
    lift_idx = e94.lamellar_lift_idx(cap["n0"], N_FULL, N_LAM, gen_lift)
    thorny = cap["thorny0"][lift_idx]
    stored = cap["stored0"][:, lift_idx]

    # Lift cell properties from first recall call
    calls_full = e94.make_fullscale_calls(cap["keep_calls"], lift_idx, cap["n0"])
    e82.set_s(calls_full, thorny, e82.S_MODEL)
    base_fire = calls_full[0][2]

    # Calibrated awake recall gain from E94 (u=0.07: control m=0.90, 0.74 m=1.00)
    return {
        "cond": cond,
        "thorny": thorny,
        "stored": stored,
        "lift_idx": lift_idx,
        "ltp": ltp,
        "factor": cap["factor"],
        "base_fire": base_fire,
        "calls_full": calls_full,
        "dg_gain": dg_gain,
        "dg_obj": dg_cal,
        "li0": li0,
        "pp_obj": pp_obj,
        "pp_naive": s_pp_naive,
        "pp_ltp": s_pp_ltp,
    }


def build_W_for_rates(rates_name, arm, thorny, stored, ltp, factor):
    """Build 21,500x21,500 recurrent weight matrix W under WATSON_RATES or SAMMONS_RATES."""
    rates = fd.WATSON_RATES if rates_name == "watson" else fd.SAMMONS_RATES
    s_seed = rc.derive("e95 S", rates_name)
    S = fd.recurrent_scale(N_FULL, thorny, rates, s_seed).float()
    gen_w = torch.Generator().manual_seed(rc.derive("e95 W", rates_name, arm))
    W, _, _ = e94.build_weights_and_P(arm, S, stored, gen_w, ltp)
    del S
    return (W * factor).contiguous()


@torch.no_grad()
def run_continuous_sleep_mps(W_cpu, stored_cpu, thorny_cpu, base_fire, dev,
                             n_steps=3000, batch=8, gain_mult=1.0,
                             mode="nrem", mu_bg_frac=0.45, sigma_bg_frac=0.25,
                             tau_noise_ms=16.0, silence_athorny=False,
                             rec_scale=1.0, ach_rem=False, athorny_burst_mult=1.0,
                             rem_ext_seq=None, seed=95, sample_every=2):
    """Continuous-time MPS fp32 simulation of N=21,500 CA3 during NREM or REM sleep.

    Records every `sample_every` steps (default 4 ms):
      - active counts & mean rates for thorny and athorny cells
      - instantaneous overlap with all 128 stored memories -> top1_id, top1_ov, top2_id, top2_ov,
        n_mem_15, n_mem_25, eff_n_mem
    """
    W_d = (W_cpu * rec_scale).to(device=dev, dtype=torch.float32).contiguous()
    S_d = stored_cpu.to(device=dev, dtype=torch.float32)       # (128, 21500)
    S_sum = S_d.sum(dim=1).clamp_min(1.0)                      # (128,)
    th_d = thorny_cpu.to(device=dev)                           # (21500,) bool
    ath_d = ~th_d

    c = copy.copy(base_fire.cells)
    theta = c.theta.to(device=dev, dtype=torch.float32)
    theta_T_med = float(theta[th_d].median().item())
    inh_scale = c.inh_scale.to(device=dev, dtype=torch.float32)
    decay = c.decay.to(device=dev, dtype=torch.float32)
    rmax = c.rmax.to(device=dev, dtype=torch.float32)

    if ach_rem:
        # High-ACh REM state: adaptation off, thorny onset burst 99.75 Hz, athorny burst x athorny_burst_mult
        beta = None
        adapt_keep = 1.0
        fi_gain = torch.tensor(float(fd.FI_GAIN_HZ), device=dev, dtype=torch.float32)
        fi_c = torch.tensor(1.0, device=dev, dtype=torch.float32)
        burst_hz = torch.where(
            th_d,
            torch.tensor(float(fd.THORNY_ACH_BURST_HZ), device=dev, dtype=torch.float32),
            torch.tensor(float(fd.BURST_HZ[1] * athorny_burst_mult), device=dev, dtype=torch.float32),
        )
    else:
        # NREM slow-wave sleep: ACh off, full adaptation, full athorny 143 Hz burst, thorny burst 0
        beta = c.beta.to(device=dev, dtype=torch.float32) if c.beta is not None else None
        adapt_keep = float(c.adapt_keep)
        fi_gain = c.fi_gain.to(device=dev, dtype=torch.float32)
        fi_c = c.fi_c.to(device=dev, dtype=torch.float32)
        burst_hz = c.burst_hz.to(device=dev, dtype=torch.float32)

    rule_d = c.rule_d.to(device=dev)
    ruled = c.has_rule_d
    out_win = float(c.out)
    burst_steps = int(c.burst_steps)
    rearm_steps = int(c.rearm_steps)
    gain = float(base_fire.gain) * float(gain_mult)

    keep_i = math.exp(-fd.DT_MS / fd.IPSC_DECAY_MS)
    keep_e = math.exp(-fd.DT_MS / fd.EPSC_DECAY_MS)
    per_step = fd.DT_MS / 1000.0
    out_tol = float(fd.OUT_TOL)

    # State tensors (B, N)
    V = torch.zeros((batch, N_FULL), device=dev, dtype=torch.float32)
    age = torch.zeros((batch, N_FULL), device=dev, dtype=torch.long)
    inh = torch.zeros((batch, 1), device=dev, dtype=torch.float32)
    syn = torch.zeros((batch, N_FULL), device=dev, dtype=torch.float32)
    w = torch.zeros((batch, N_FULL), device=dev, dtype=torch.float32)
    since = torch.full((batch, N_FULL), rearm_steps, device=dev, dtype=torch.long)
    left = torch.zeros((batch, N_FULL), device=dev, dtype=torch.long)
    acc = torch.zeros((batch, N_FULL), device=dev, dtype=torch.float32)
    r = torch.zeros((batch, N_FULL), device=dev, dtype=torch.float32)
    out = torch.zeros((batch, N_FULL), device=dev, dtype=torch.float32)
    used = torch.zeros((batch, N_FULL), device=dev, dtype=torch.float32)
    R = torch.zeros((batch, N_FULL), device=dev, dtype=torch.float32)

    # Ornstein-Uhlenbeck noise for NREM spontaneous drive
    ou_a = math.exp(-fd.DT_MS / tau_noise_ms)
    ou_b = math.sqrt(max(0.0, 1.0 - ou_a * ou_a))
    mu_bg = mu_bg_frac * theta_T_med
    sig_bg = sigma_bg_frac * theta_T_med
    g_rng = torch.Generator(device=dev).manual_seed(seed)
    eta = torch.randn((batch, N_FULL), device=dev, generator=g_rng)

    def calc_rate(net, w_cur):
        ratio = net / theta
        if beta is not None:
            ratio = ratio - w_cur
        ratio = (ratio / fi_c).clamp(min=1.0)
        return (fi_gain * torch.log(ratio)).clamp(max=rmax)

    def calc_firing(rates, age_cur, win_cur):
        bursting = (rates > 0) & (age_cur < burst_steps)
        if win_cur is not None:
            bursting = torch.where(rule_d, win_cur, bursting)
        return torch.where(bursting, torch.maximum(rates, burst_hz), rates)

    n_samp = n_steps // sample_every
    tr_th_cnt = torch.empty((n_samp, batch), dtype=torch.int32)
    tr_ath_cnt = torch.empty((n_samp, batch), dtype=torch.int32)
    tr_th_rate = torch.empty((n_samp, batch), dtype=torch.float32)
    tr_ath_rate = torch.empty((n_samp, batch), dtype=torch.float32)
    tr_top1_id = torch.empty((n_samp, batch), dtype=torch.int16)
    tr_top1_ov = torch.empty((n_samp, batch), dtype=torch.float32)
    tr_top2_id = torch.empty((n_samp, batch), dtype=torch.int16)
    tr_top2_ov = torch.empty((n_samp, batch), dtype=torch.float32)
    tr_n15 = torch.empty((n_samp, batch), dtype=torch.int16)
    tr_n25 = torch.empty((n_samp, batch), dtype=torch.int16)
    tr_neff = torch.empty((n_samp, batch), dtype=torch.float32)

    si = 0
    for k in range(n_steps):
        if rem_ext_seq is not None:
            # rem_ext_seq is pre-computed (T_blocks, B, N) held on CPU, updated every 10 ms (5 steps)
            ext_d = rem_ext_seq[k // 5].to(device=dev, dtype=torch.float32)
            # Add small per-step synaptic jitter
            eta = ou_a * eta + ou_b * torch.randn((batch, N_FULL), device=dev, generator=g_rng)
            ext_d = ext_d + (0.05 * theta_T_med) * eta
        else:
            eta = ou_a * eta + ou_b * torch.randn((batch, N_FULL), device=dev, generator=g_rng)
            ext_d = (mu_bg + sig_bg * eta).clamp(min=0.0)

        E = R + ext_d
        syn = keep_e * syn + (1.0 - keep_e) * E
        inh = keep_i * inh + (1.0 - keep_i) * gain * out.sum(dim=1, keepdim=True)
        V = decay * V + (1.0 - decay) * (syn - inh * inh_scale)
        new = calc_rate(V, w)
        if silence_athorny:
            new = torch.where(ath_d, torch.zeros_like(new), new)

        age = torch.where(new > 0, torch.where(r > 0, age + 1, torch.zeros_like(age)),
                          torch.zeros_like(age))
        window = None
        if ruled:
            since = since + 1
            start = rule_d & (new > 0) & ~(r > 0) & (left == 0) & (since >= rearm_steps)
            left = torch.where(start, torch.full_like(left, burst_steps), left)
            window = rule_d & (left > 0) & (V > theta)
        rate_now = calc_firing(new, age, window)
        if silence_athorny:
            rate_now = torch.where(ath_d, torch.zeros_like(rate_now), rate_now)

        if ruled:
            acc = acc + rate_now * per_step
            whole = torch.floor(acc + 1e-6)
            acc = acc - whole
            since = torch.where(whole >= 1, torch.zeros_like(since), since)
            left = (left - 1).clamp_min(0)

        out = rate_now * out_win
        if beta is not None:
            w = w * adapt_keep + beta * rate_now * per_step

        diff = out - used
        move = (diff.abs() > out_tol) | ((out > 0) != (used > 0))
        if move.any():
            change = torch.where(move, diff, torch.zeros_like(diff))
            R = R + (change @ W_d)
            used = used + change
        r = new

        if (k + 1) % sample_every == 0:
            act_bin = (rate_now > 0).float()
            th_act = act_bin[:, th_d]
            ath_act = act_bin[:, ath_d]
            tr_th_cnt[si] = th_act.sum(dim=1).int().cpu()
            tr_ath_cnt[si] = ath_act.sum(dim=1).int().cpu()
            tr_th_rate[si] = rate_now[:, th_d].mean(dim=1).cpu()
            tr_ath_rate[si] = rate_now[:, ath_d].mean(dim=1).cpu()

            # Instantaneous memory overlap (B, 128)
            ov = (act_bin @ S_d.T) / S_sum[None, :]
            top2_v, top2_i = ov.topk(2, dim=1)
            tr_top1_ov[si] = top2_v[:, 0].cpu()
            tr_top1_id[si] = top2_i[:, 0].short().cpu()
            tr_top2_ov[si] = top2_v[:, 1].cpu()
            tr_top2_id[si] = top2_i[:, 1].short().cpu()
            tr_n15[si] = (ov >= 0.15).sum(dim=1).short().cpu()
            tr_n25[si] = (ov >= 0.25).sum(dim=1).short().cpu()
            # Participation ratio of overlaps above chance (0.04)
            ov_pos = (ov - 0.04).clamp(min=0.0)
            s2 = (ov_pos * ov_pos).sum(dim=1)
            s4 = (ov_pos.pow(4)).sum(dim=1)
            tr_neff[si] = torch.where(s4 > 1e-12, (s2 * s2) / s4.clamp_min(1e-12), torch.zeros_like(s2)).cpu()
            si += 1

    del W_d, S_d
    if dev.type == "mps":
        torch.mps.empty_cache()

    return {
        "dt_samp_ms": fd.DT_MS * sample_every,
        "th_cnt": tr_th_cnt,
        "ath_cnt": tr_ath_cnt,
        "th_rate": tr_th_rate,
        "ath_rate": tr_ath_rate,
        "top1_id": tr_top1_id,
        "top1_ov": tr_top1_ov,
        "top2_id": tr_top2_id,
        "top2_ov": tr_top2_ov,
        "n15": tr_n15,
        "n25": tr_n25,
        "neff": tr_neff,
    }


def analyze_sleep_traces(tr, burnin_ms=200.0, swr_thresh=150, swr_peak_min=250):
    """Extract SWR events, athorny lead times, replay fidelity, hybrid ratio, and sequential hopping."""
    dt = tr["dt_samp_ms"]
    t0 = int(round(burnin_ms / dt))
    T, B = tr["th_cnt"].shape
    total_s = (T - t0) * dt / 1000.0 * B

    events = []
    for b in range(B):
        th = tr["th_cnt"][t0:, b].tolist()
        ath = tr["ath_cnt"][t0:, b].tolist()
        o1 = tr["top1_ov"][t0:, b].tolist()
        i1 = tr["top1_id"][t0:, b].tolist()
        o2 = tr["top2_ov"][t0:, b].tolist()
        i2 = tr["top2_id"][t0:, b].tolist()
        n15 = tr["n15"][t0:, b].tolist()
        neff = tr["neff"][t0:, b].tolist()

        # Detect contiguous thorny bursts >= swr_thresh (merging gaps < 20 ms = 5 samples)
        in_ev = False
        start = 0
        raw_spans = []
        for idx, val in enumerate(th):
            if not in_ev and val >= swr_thresh:
                in_ev = True
                start = idx
            elif in_ev and val < swr_thresh:
                raw_spans.append([start, idx])
                in_ev = False
        if in_ev:
            raw_spans.append([start, len(th)])

        # Merge gaps <= 20 ms
        merged = []
        for sp in raw_spans:
            if merged and (sp[0] - merged[-1][1]) * dt <= 20.0:
                merged[-1][1] = sp[1]
            else:
                merged.append(sp)

        prev_mem = None
        for s_idx, e_idx in merged:
            seg_th = th[s_idx:e_idx]
            pk_rel = max(range(len(seg_th)), key=lambda k: seg_th[k])
            pk_th = seg_th[pk_rel]
            if pk_th < swr_peak_min:
                continue
            pk_abs = s_idx + pk_rel
            dur_ms = (e_idx - s_idx) * dt

            # Search athorny peak in [pk_abs - 120ms, pk_abs + 40ms]
            lo = max(0, pk_abs - int(120.0 / dt))
            hi = min(len(ath), pk_abs + int(40.0 / dt) + 1)
            ath_win = ath[lo:hi]
            ath_pk_rel = max(range(len(ath_win)), key=lambda k: ath_win[k])
            ath_pk_abs = lo + ath_pk_rel
            ath_pk = ath_win[ath_pk_rel]
            lead_ms = (pk_abs - ath_pk_abs) * dt  # positive => athorny peaked BEFORE thorny!

            # Best overlap inside event
            best_t = max(range(s_idx, e_idx), key=lambda k: o1[k])
            ov1 = o1[best_t]
            ov2 = o2[best_t]
            m1 = i1[best_t]
            m2 = i2[best_t]
            hyb = ov2 / max(ov1, 1e-6)
            events.append({
                "bout": b,
                "t_ms": round((pk_abs + t0) * dt, 1),
                "dur_ms": round(dur_ms, 1),
                "pk_th": int(pk_th),
                "pk_ath": int(ath_pk),
                "ath_lead_ms": round(lead_ms, 1),
                "m1": int(m1),
                "m2": int(m2),
                "O1": round(ov1, 3),
                "O2": round(ov2, 3),
                "H": round(hyb, 3),
                "n15": int(n15[best_t]),
                "neff": round(neff[best_t], 2),
                "same_as_prev": (prev_mem is not None and m1 == prev_mem),
            })
            prev_mem = m1

    # Also compute overall active-frame statistics (for REM continuous drift where firing may be sustained)
    th_all = tr["th_cnt"][t0:]
    ath_all = tr["ath_cnt"][t0:]
    o1_all = tr["top1_ov"][t0:]
    o2_all = tr["top2_ov"][t0:]
    n15_all = tr["n15"][t0:]
    neff_all = tr["neff"][t0:]
    active_mask = th_all >= 150

    def med(xs):
        if not xs:
            return None
        s = sorted(xs)
        return round(s[len(s) // 2], 3)

    def avg(xs):
        return round(sum(xs) / len(xs), 3) if xs else None

    faithful = [e for e in events if e["O1"] >= 0.35]
    hybrids = [e for e in events if e["O1"] >= 0.20 and e["H"] >= 0.45]
    uniq_all = len({e["m1"] for e in events})
    uniq_faith = len({e["m1"] for e in faithful})
    transitions = [e for e in events if e["same_as_prev"] is not None]
    # Exclude first event of each bout from same_as_prev
    trans_same = [e["same_as_prev"] for idx, e in enumerate(events)
                  if idx > 0 and events[idx - 1]["bout"] == e["bout"]]

    summary = {
        "total_sleep_s": round(total_s, 1),
        "mean_th_cnt": round(th_all.float().mean().item(), 1),
        "max_th_cnt": int(th_all.max().item()),
        "mean_ath_cnt": round(ath_all.float().mean().item(), 1),
        "max_ath_cnt": int(ath_all.max().item()),
        "active_frame_frac": round(active_mask.float().mean().item(), 4),
        "active_O1_mean": round(o1_all[active_mask].mean().item(), 3) if active_mask.any() else None,
        "active_O2_mean": round(o2_all[active_mask].mean().item(), 3) if active_mask.any() else None,
        "active_H_mean": round((o2_all[active_mask] / o1_all[active_mask].clamp_min(1e-6)).mean().item(), 3) if active_mask.any() else None,
        "active_n15_mean": round(n15_all[active_mask].float().mean().item(), 2) if active_mask.any() else None,
        "active_neff_mean": round(neff_all[active_mask].mean().item(), 2) if active_mask.any() else None,
        "n_swr": len(events),
        "swr_hz": round(len(events) / max(total_s, 1e-6), 3),
        "dur_med_ms": med([e["dur_ms"] for e in events]),
        "dur_mean_ms": avg([e["dur_ms"] for e in events]),
        "ath_lead_med_ms": med([e["ath_lead_ms"] for e in events]),
        "ath_lead_mean_ms": avg([e["ath_lead_ms"] for e in events]),
        "ath_lead_pos_frac": round(sum(1 for e in events if e["ath_lead_ms"] > 0) / len(events), 3) if events else None,
        "O1_med": med([e["O1"] for e in events]),
        "O1_mean": avg([e["O1"] for e in events]),
        "O2_mean": avg([e["O2"] for e in events]),
        "H_med": med([e["H"] for e in events]),
        "H_mean": avg([e["H"] for e in events]),
        "n15_mean": avg([e["n15"] for e in events]),
        "neff_mean": avg([e["neff"] for e in events]),
        "faithful_n": len(faithful),
        "faithful_frac": round(len(faithful) / len(events), 3) if events else 0.0,
        "hybrid_n": len(hybrids),
        "hybrid_frac": round(len(hybrids) / len(events), 3) if events else 0.0,
        "unique_memories_all": uniq_all,
        "unique_memories_faithful": uniq_faith,
        "repeat_back_to_back_frac": round(sum(1 for x in trans_same if x) / len(trans_same), 3) if trans_same else None,
        "sample_events": events[:25],
    }
    return summary


def build_rem_drifting_ec_drive(env, n_steps=3000, batch=8, tau_drift_ms=200.0,
                                use_dg=False, seed=950, block_steps=5):
    """Build slow-drifting internal cortical (EC) drive during REM sleep.

    Evolves an Ornstein-Uhlenbeck walk in D=2,048 EC feature space (plus independent neuron noise),
    maps to exact study firing-rate quantiles, and projects onto N=21,500 CA3 via direct perforant
    path (and optionally unlearned Dale-compliant DG mossy drive, scaled by REM ACh).
    Returns tensor (n_blocks, batch, N_FULL) on CPU.
    """
    n_blocks = n_steps // block_steps
    dt_blk = fd.DT_MS * block_steps  # 10 ms per block
    a_d = math.exp(-dt_blk / tau_drift_ms)
    b_d = math.sqrt(max(0.0, 1.0 - a_d * a_d))

    li0 = env["li0"]
    share, quantiles = inp.load_values()
    D = 2048
    M = inp.N_UNITS
    col_of = torch.arange(M) % D

    # Use study signal variance share so marginal EC activity matches awake cortical firing!
    u_rep = li0.u + 0.80 * (1.0 - li0.u)
    v_sig = inp.rho_for(u_rep, share)
    s1, s2 = math.sqrt(v_sig), math.sqrt(max(0.0, 1.0 - v_sig))

    g = torch.Generator().manual_seed(seed)
    # Initialize drifting feature state near random mixtures of studied items + novel drift
    z_feat = torch.randn((batch, D), generator=g)
    pp_obj = env["pp_obj"]
    lift_idx = env["lift_idx"]
    pp_ach = fd.ACH[2]  # 0.645 perforant ACh suppression during high-ACh REM

    out_seq = torch.empty((n_blocks, batch, N_FULL), dtype=torch.float32)
    for t in range(n_blocks):
        z_feat = a_d * z_feat + b_d * torch.randn((batch, D), generator=g)
        Z = s1 * z_feat[:, col_of] + s2 * torch.randn((batch, M), generator=g)
        ec_code = inp.to_code(Z, share, quantiles)  # (B, 20449)
        pp_3400 = fd.perforant_input(pp_obj, ec_code, env["pp_naive"], env["pp_ltp"]) * pp_ach
        out_seq[t] = pp_3400[:, lift_idx]

    if use_dg:
        # Also add weak REM-ACh mossy drive from drifting EC -> DG -> CA3
        # (Wait: compute in chunks to keep RAM light)
        dg_obj = env["dg_obj"]
        dg_gain = env["dg_gain"]
        mossy_ach = fd.ACH[1]  # 0.756
        # Rebuild exact lamellar mossy from study
        mf = e93.LamellarMossyFibres(30000, 3400, seed=0)
        g = torch.Generator().manual_seed(seed)
        z_feat = torch.randn((batch, D), generator=g)
        for t in range(n_blocks):
            z_feat = a_d * z_feat + b_d * torch.randn((batch, D), generator=g)
            Z = s1 * z_feat[:, col_of] + s2 * torch.randn((batch, M), generator=g)
            ec_code = inp.to_code(Z, share, quantiles)
            dg_act = e93.lamellar_dg_inhibition(dg_obj.drive(ec_code), dg_gain, N_LAM, 0)
            m_drive = mf.drive(dg_act) * mossy_ach * 0.5  # scaled mossy contribution
            out_seq[t] = out_seq[t] + m_drive[:, lift_idx]

    return out_seq


def run_nrem_suite(env, dev, out_path):
    """Part A: NREM slow-wave sleep, SWR replay, athorny ablation, Watson vs. Sammons."""
    res = json.loads(out_path.read_text()) if out_path.is_file() else {"experiment": "e95_nrem", "N": N_FULL, "runs": {}}
    runs = res["runs"]

    # Reference awake recall gain multipliers from E94: control=0.90, 0.74=1.00
    awake_m = {"control": 0.90, "0.74": 1.00}

    for rates_name in ("watson", "sammons"):
        for arm in ("control", "0.74"):
            t_w = time.time()
            W = build_W_for_rates(rates_name, arm, env["thorny"], env["stored"], env["ltp"], env["factor"])
            print(f"\n[NREM] Built W ({rates_name}, {arm}) in {time.time()-t_w:.1f}s", flush=True)

            # Sweep sub-thorny background drive & sleep inhibition level
            grid = [
                (0.35, 0.50), (0.45, 0.50), (0.55, 0.50), (0.65, 0.50),
                (0.45, 0.75), (0.55, 0.75),
                (0.45, 1.00), (0.55, 1.00),
            ]
            for mu_f, inh_scale_sleep in grid:
                for abl in ("intact", "no_athorny"):
                    key = f"{rates_name}_{arm}_mu{mu_f:.2f}_g{inh_scale_sleep:.2f}_{abl}"
                    if key in runs:
                        continue
                    t0 = time.time()
                    gm = awake_m[arm] * inh_scale_sleep
                    tr = run_continuous_sleep_mps(
                        W, env["stored"], env["thorny"], env["base_fire"], dev,
                        n_steps=3000, batch=8, gain_mult=gm,
                        mode="nrem", mu_bg_frac=mu_f, sigma_bg_frac=0.25,
                        tau_noise_ms=16.0, silence_athorny=(abl == "no_athorny"),
                        rec_scale=1.0, ach_rem=False, seed=95,
                    )
                    sm = analyze_sleep_traces(tr)
                    sm.update({
                        "rates": rates_name, "arm": arm, "mu_bg_frac": mu_f,
                        "inh_scale_sleep": inh_scale_sleep, "gain_mult": round(gm, 4),
                        "ablation": abl, "seconds": round(time.time() - t0, 1),
                    })
                    runs[key] = sm
                    print(f"  {key:46s} | SWR={sm['n_swr']:3d} ({sm['swr_hz']:.2f}Hz) dur={sm['dur_med_ms']}ms "
                          f"lead={sm['ath_lead_med_ms']}ms (pos={sm['ath_lead_pos_frac']}) "
                          f"O1={sm['O1_med']} H={sm['H_med']} faith={sm['faithful_n']} uniq={sm['unique_memories_faithful']} "
                          f"th={sm['mean_th_cnt']:.0f} ath={sm['mean_ath_cnt']:.0f} ({sm['seconds']}s)", flush=True)
                    out_path.write_text(json.dumps(res, indent=1))
            del W


def run_rem_suite(env, dev, out_path):
    """Part B: REM sleep (high ACh) drifting internal cortical drive & hybrid dream recombination."""
    res = json.loads(out_path.read_text()) if out_path.is_file() else {"experiment": "e95_rem", "N": N_FULL, "runs": {}}
    runs = res["runs"]

    print("\n[REM] Generating drifting internal EC cortical drive (8 bouts x 6s)...", flush=True)
    t0 = time.time()
    rem_ext_pp = build_rem_drifting_ec_drive(env, n_steps=3000, batch=8, tau_drift_ms=200.0, use_dg=False, seed=950)
    print(f"[REM] Generated PP drift tensor {tuple(rem_ext_pp.shape)} in {time.time()-t0:.1f}s "
          f"(mean={rem_ext_pp.mean():.2f}, max={rem_ext_pp.max():.2f})", flush=True)

    # Also build a drifting EC cue biased to wander smoothly across pairs of studied memories
    # (testing what happens when internal cortical associations drift through learned feature space!)
    rem_ext_assoc = build_rem_studied_manifold_drive(env, n_steps=3000, batch=8, tau_drift_ms=250.0, seed=951)
    print(f"[REM] Generated learned-manifold drift tensor {tuple(rem_ext_assoc.shape)} "
          f"(mean={rem_ext_assoc.mean():.2f}, max={rem_ext_assoc.max():.2f})", flush=True)

    awake_m = {"control": 0.90, "0.74": 1.00}

    for rates_name in ("watson", "sammons"):
        for arm in ("control", "0.74"):
            W = build_W_for_rates(rates_name, arm, env["thorny"], env["stored"], env["ltp"], env["factor"])
            for drive_name, ext_seq in (("novel_drift", rem_ext_pp), ("learned_drift", rem_ext_assoc)):
                for cond_name, ach_on, rec_sc, ath_bm, gm_fac in [
                    ("REM_highACh", True, fd.ACH[0], 0.5, 0.80),
                    ("REM_highACh_lowInh", True, fd.ACH[0], 0.5, 0.50),
                    ("REM_noRec_ctrl", True, 0.0, 0.5, 0.50),
                    ("NREM_lowACh_sameDrive", False, 1.0, 1.0, 0.80),
                ]:
                    key = f"{rates_name}_{arm}_{drive_name}_{cond_name}"
                    if key in runs:
                        continue
                    t1 = time.time()
                    gm = awake_m[arm] * gm_fac
                    tr = run_continuous_sleep_mps(
                        W, env["stored"], env["thorny"], env["base_fire"], dev,
                        n_steps=3000, batch=8, gain_mult=gm,
                        mode="rem", rec_scale=rec_sc, ach_rem=ach_on,
                        athorny_burst_mult=ath_bm, rem_ext_seq=ext_seq, seed=950,
                    )
                    sm = analyze_sleep_traces(tr)
                    sm.update({
                        "rates": rates_name, "arm": arm, "drive": drive_name,
                        "state": cond_name, "rec_scale": rec_sc, "ach_rem": ach_on,
                        "gain_mult": round(gm, 4), "seconds": round(time.time() - t1, 1),
                    })
                    runs[key] = sm
                    print(f"  {key:52s} | act={sm['active_frame_frac']:.2f} "
                          f"O1={sm['active_O1_mean']} O2={sm['active_O2_mean']} H={sm['active_H_mean']} "
                          f"n15={sm['active_n15_mean']} neff={sm['active_neff_mean']} "
                          f"th={sm['mean_th_cnt']:.0f} ath={sm['mean_ath_cnt']:.0f} ({sm['seconds']}s)", flush=True)
                    out_path.write_text(json.dumps(res, indent=1))
            del W


def build_rem_studied_manifold_drive(env, n_steps=3000, batch=8, tau_drift_ms=250.0,
                                     seed=951, block_steps=5):
    """Internal REM cortical drift wandering smoothly through the cortical manifold of studied
    items (random smooth linear mixtures of studied EC patterns + noise), testing whether
    high-ACh REM vs. low-ACh NREM produces hybrid recombinations vs. crisp single attractors."""
    n_blocks = n_steps // block_steps
    dt_blk = fd.DT_MS * block_steps
    a_d = math.exp(-dt_blk / tau_drift_ms)
    b_d = math.sqrt(max(0.0, 1.0 - a_d * a_d))

    li0 = env["li0"]
    study_ec = li0.study  # (128, 20449)
    pp_obj = env["pp_obj"]
    lift_idx = env["lift_idx"]
    pp_ach = fd.ACH[2]  # 0.645

    # Precompute perforant projection of all 128 studied items (128, 3400)
    pp_study_3400 = fd.perforant_input(pp_obj, study_ec, env["pp_naive"], env["pp_ltp"]) * pp_ach

    # Smoothly drift a sparse softmax mixture over 128 items (temperature so ~2-3 items blend softly!)
    g = torch.Generator().manual_seed(seed)
    logits = torch.randn((batch, 128), generator=g)
    out_seq = torch.empty((n_blocks, batch, N_FULL), dtype=torch.float32)
    for t in range(n_blocks):
        logits = a_d * logits + b_d * torch.randn((batch, 128), generator=g)
        # Top-3 soft mixture (normalized weights summing to 1 -> natural partial-cue blend)
        top_v, top_i = logits.topk(3, dim=1)
        wts = torch.softmax(top_v * 1.5, dim=1)  # (B, 3)
        mix = torch.zeros((batch, 3400), dtype=torch.float32)
        for j in range(3):
            mix = mix + wts[:, j:j + 1] * pp_study_3400[top_i[:, j]]
        out_seq[t] = mix[:, lift_idx]
    return out_seq


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("part", choices=["nrem", "rem", "all"])
    ap.add_argument("--threads", type=int, default=6)
    a = ap.parse_args()

    dev = mps_accel.get_device()
    print(f"E95 Sleep/SWR/REM starting ({a.part}) on device={dev}", flush=True)
    env = prepare_encoded_network("u0.07_T0.68", threads=a.threads)

    if a.part in ("nrem", "all"):
        run_nrem_suite(env, dev, RES / "e95_nrem_swr.json")
    if a.part in ("rem", "all"):
        run_rem_suite(env, dev, RES / "e95_rem_dream.json")
    print("\nE95 COMPLETE!", flush=True)


if __name__ == "__main__":
    main()
