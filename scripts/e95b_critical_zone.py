"""E95b: Critical inhibition zone (g in 0.78..0.92) + physiological 1 Hz cortical Up/Down
slow-oscillation gating in NREM sleep at N=21,500 (Watson wiring, control & 0.74).

Tests whether:
  1) Autonomous self-terminating SWR ripples emerge inside the critical zone g in [0.78, 0.92]
     without adding any slow inhibition.
  2) A physiological 1 Hz cortical Up/Down slow oscillation (300 ms Up / 700 ms Down)
     drives discrete, high-fidelity sequential memory replay across distinct stored memories
     and tests intact vs. no_athorny ablation.
"""
import json
import math
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import e95_sleep_swr_rem as e95   # noqa: E402
import e91_mps as mps_accel       # noqa: E402

torch, fd = e95.torch, e95.fd


def make_slow_osc_drive(theta_T_med, n_steps=3000, batch=8, up_frac=0.60, down_frac=0.10,
                        sig_frac=0.35, period_ms=1000.0, up_ms=300.0, seed=952, block_steps=5):
    """1 Hz cortical slow oscillation (300 ms Up state, 700 ms Down state) with spatial noise."""
    n_blocks = n_steps // block_steps
    dt_blk = fd.DT_MS * block_steps
    g = torch.Generator().manual_seed(seed)
    out = torch.empty((n_blocks, batch, e95.N_FULL), dtype=torch.float32)
    for t in range(n_blocks):
        phase = (t * dt_blk) % period_ms
        mu = (up_frac if phase < up_ms else down_frac) * theta_T_med
        sig = (sig_frac if phase < up_ms else 0.08) * theta_T_med
        out[t] = (mu + sig * torch.randn((batch, e95.N_FULL), generator=g)).clamp(min=0.0)
    return out


def main():
    dev = mps_accel.get_device()
    env = e95.prepare_encoded_network("u0.07_T0.68", threads=6)
    theta_T_med = float(env["base_fire"].cells.theta[env["thorny"]].median().item())
    out_path = e95.RES / "e95b_swr_critical_zone.json"
    res = {"experiment": "e95b_critical_zone", "N": e95.N_FULL, "runs": {}}
    awake_m = {"control": 0.90, "0.74": 1.00}

    so_drive = make_slow_osc_drive(theta_T_med, n_steps=3000, batch=8)

    for arm in ("0.74", "control"):
        W = e95.build_W_for_rates("watson", arm, env["thorny"], env["stored"], env["ltp"], env["factor"])

        # 1) Constant-noise critical inhibition sweep (g = 0.78..0.92)
        for g_sc in (0.78, 0.82, 0.85, 0.88, 0.92):
            for abl in ("intact", "no_athorny"):
                key = f"watson_{arm}_const_g{g_sc:.2f}_{abl}"
                t0 = time.time()
                tr = e95.run_continuous_sleep_mps(
                    W, env["stored"], env["thorny"], env["base_fire"], dev,
                    n_steps=3000, batch=8, gain_mult=awake_m[arm] * g_sc,
                    mode="nrem", mu_bg_frac=0.50, sigma_bg_frac=0.35, tau_noise_ms=20.0,
                    silence_athorny=(abl == "no_athorny"), rec_scale=1.0, ach_rem=False, seed=95,
                )
                sm = e95.analyze_sleep_traces(tr)
                sm["seconds"] = round(time.time() - t0, 1)
                res["runs"][key] = sm
                print("  %-36s | SWR=%3d (%.2fHz) dur=%s lead=%s O1=%s H=%s faith=%d uniq=%d rep2=%s th=%.0f ath=%.0f (%.1fs)" % (
                    key, sm["n_swr"], sm["swr_hz"], sm["dur_med_ms"], sm["ath_lead_med_ms"],
                    sm["O1_med"], sm["H_med"], sm["faithful_n"], sm["unique_memories_faithful"],
                    sm["repeat_back_to_back_frac"], sm["mean_th_cnt"], sm["mean_ath_cnt"], sm["seconds"]), flush=True)
                out_path.write_text(json.dumps(res, indent=1))

        # 2) 1 Hz Cortical Up/Down Slow Oscillation gating (g = 0.70, 0.75, 0.80)
        for g_sc in (0.70, 0.75, 0.80):
            for abl in ("intact", "no_athorny"):
                key = f"watson_{arm}_slowosc_g{g_sc:.2f}_{abl}"
                t0 = time.time()
                tr = e95.run_continuous_sleep_mps(
                    W, env["stored"], env["thorny"], env["base_fire"], dev,
                    n_steps=3000, batch=8, gain_mult=awake_m[arm] * g_sc,
                    mode="nrem", rem_ext_seq=so_drive,
                    silence_athorny=(abl == "no_athorny"), rec_scale=1.0, ach_rem=False, seed=952,
                )
                sm = e95.analyze_sleep_traces(tr)
                sm["seconds"] = round(time.time() - t0, 1)
                res["runs"][key] = sm
                print("  %-36s | SWR=%3d (%.2fHz) dur=%s lead=%s O1=%s H=%s faith=%d uniq=%d rep2=%s th=%.0f ath=%.0f (%.1fs)" % (
                    key, sm["n_swr"], sm["swr_hz"], sm["dur_med_ms"], sm["ath_lead_med_ms"],
                    sm["O1_med"], sm["H_med"], sm["faithful_n"], sm["unique_memories_faithful"],
                    sm["repeat_back_to_back_frac"], sm["mean_th_cnt"], sm["mean_ath_cnt"], sm["seconds"]), flush=True)
                out_path.write_text(json.dumps(res, indent=1))
        del W

    print("E95b COMPLETE!", flush=True)


if __name__ == "__main__":
    main()
