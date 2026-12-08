"""E91 (docs/e91_protocol.md): CA3 recall dynamics at human input count (N=21,500, Watson wiring)
with drive-determined granule bursting and settled viewing window / active-task excitability.

    python -I scripts/e91_ca3_dynamics.py u0.07 R1.0
    python -I scripts/e91_ca3_dynamics.py u0.07 R0.8
    python -I scripts/e91_ca3_dynamics.py u0.19 R1.0
    python -I scripts/e91_ca3_dynamics.py u0.19 R0.8
"""
import copy
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e82_inhibition as e82  # noqa: E402
import e91_mps as mps_accel   # noqa: E402

torch, fd, e81 = e82.torch, e82.fd, e82.e81
DYN = e82.DYN
S_MODEL = e82.S_MODEL
OUT_DIR = e82.r37.RESULTS
USE_MPS = torch.backends.mps.is_available()


def install_drive_bursts():
    """Replace independent random 65% granule bursting with drive-determined 65% bursting:
    for each event, the top 65% most strongly driven active granule cells burst (x3.12),
    and the bottom 35% fire single spikes (x1.0). Preserves exact 65% burst share."""
    orig_dg = fd.dg_responses

    def drive_burst_mask(drive, active):
        # active: (events, n_dg) float 0/1; drive: (events, n_dg)
        out = torch.zeros_like(active, dtype=torch.bool)
        for i in range(active.shape[0]):
            on = (active[i] > 0).nonzero().flatten()
            if len(on) == 0:
                continue
            n_burst = max(1, int(round(fd.GRANULE_BURST_SHARE * len(on))))
            top = drive[i, on].topk(n_burst).indices
            out[i, on[top]] = True
        return out

    orig_study_init = fd.Study.__init__

    def study_init_drive_bursts(self, shared, condition, cfg, gains, keep_weights=False):
        s = fd.SETTINGS[condition]
        dg_s, dg_t = orig_dg(s, shared.drive_study, shared.drive_test, gains, cfg)
        old_bs, old_bt = shared.bursts_study, shared.bursts_test
        shared.bursts_study = drive_burst_mask(shared.drive_study, dg_s)
        shared.bursts_test = drive_burst_mask(shared.drive_test, dg_t)
        try:
            orig_study_init(self, shared, condition, cfg, gains, keep_weights=keep_weights)
        finally:
            shared.bursts_study, shared.bursts_test = old_bs, old_bt

    fd.Study.__init__ = study_init_drive_bursts


def window_custom(calls, m, n_steps=None, count_from=0, ach_rec=False):
    joined = []
    for ext, rec, fire, n0_steps, kw in calls:
        g0 = fire.gain
        fire.gain = g0 * m
        kw2 = dict(kw)
        if count_from:
            kw2["count_from"] = count_from
        cells0 = fire.cells
        if ach_rec:
            c2 = copy.copy(cells0)
            c2.beta = None
            c2.adapt_keep = 1.0
            c2.fi_gain = fd.FI_GAIN_HZ
            c2.fi_c = 1.0
            c2.burst_hz = torch.where(
                c2.thorny,
                torch.tensor(float(fd.THORNY_ACH_BURST_HZ)),
                torch.tensor(float(fd.BURST_HZ[1] * 0.5)),
            )
            fire.cells = c2
        try:
            steps = n0_steps if n_steps is None else n_steps
            res = DYN(fd.State(torch.zeros_like(ext)), ext, rec, fire, steps, **kw2)
        finally:
            fire.gain = g0
            fire.cells = cells0
        joined.append(res[3].float())
    return torch.cat(joined)


def fit_custom(calls, target, n_steps=None, count_from=0, ach_rec=False, start_lo=0.45):
    """Fast bracketed bisection on gain multiplier m so mean joined cells matches target."""
    trace = []
    # Check start_lo first to avoid evaluating 21,500 active cells at m=0
    j_lo = window_custom(calls, start_lo, n_steps, count_from, ach_rec).sum(1).mean().item()
    trace.append((round(start_lo, 4), round(j_lo, 1)))
    if j_lo <= target:
        lo, hi = 0.0, start_lo
        if lo == 0.0:
            # halve down until > target
            cand = start_lo * 0.5
            while cand > 1e-4:
                jc = window_custom(calls, cand, n_steps, count_from, ach_rec).sum(1).mean().item()
                trace.append((round(cand, 4), round(jc, 1)))
                if jc > target:
                    lo = cand
                    break
                hi = cand
                cand *= 0.5
    else:
        lo = start_lo
        hi = max(1.0, start_lo * 2.0)
        while True:
            jh = window_custom(calls, hi, n_steps, count_from, ach_rec).sum(1).mean().item()
            trace.append((round(hi, 4), round(jh, 1)))
            if jh <= target:
                break
            lo, hi = hi, hi * 2.0
            if hi > 64.0:
                return hi, trace

    mid = 0.5 * (lo + hi)
    for _ in range(14):
        mid = 0.5 * (lo + hi)
        n = window_custom(calls, mid, n_steps, count_from, ach_rec).sum(1).mean().item()
        trace.append((round(mid, 4), round(n, 1)))
        if abs(n - target) <= max(1.0, 0.015 * target):
            break
        lo, hi = (lo, mid) if n < target else (mid, hi)
    return mid, trace


def run_arm(c, arm, cond, variant):
    idx, thorny, _, stored, W = e82.build(c, arm)
    d = round(e81.separation(W, stored, thorny), 2)
    calls = e81.scaled_calls(idx, c["n0"], W, c["factor"])
    e82.set_s(calls, thorny, S_MODEL)
    e82.set_mossy(calls, 5.0)  # mossy x 1.0 at recall (5.0 * 0.2)

    if variant == "burst_only":
        kw = dict(n_steps=None, count_from=0, ach_rec=False, start_lo=0.60)
    elif variant == "burst_win150":
        kw = dict(n_steps=fd.steps_of(150.0), count_from=fd.steps_of(94.0), ach_rec=False, start_lo=0.80)
    elif variant == "burst_ach_rec":
        kw = dict(n_steps=None, count_from=0, ach_rec=True, start_lo=0.90)
    else:
        raise ValueError(variant)

    t0 = time.time()
    if USE_MPS:
        rec_mps = mps_accel.MPSRecurrent(W * c["factor"])
        m, trace = mps_accel.fit_mps(calls, rec_mps, stored.sum(1).mean().item(), **kw)
        J = mps_accel.window_mps(calls, rec_mps, m, kw["n_steps"], kw["count_from"], kw["ach_rec"])
        del rec_mps
        if torch.backends.mps.is_available():
            torch.mps.empty_cache()
    else:
        m, trace = fit_custom(calls, stored.sum(1).mean().item(), **kw)
        J = window_custom(calls, m, kw["n_steps"], kw["count_from"], kw["ach_rec"])
    r = {"N": e82.N, "arm": arm, "variant": variant, "s": round(S_MODEL, 3),
         "d_measured": d, "m": round(m, 4), "bisection": trace}
    r.update(e82.scores(c, J, stored, thorny))
    r.update(e82.keep_ratio(c, J, stored, cond))
    r["rates"] = "watson"
    r["mossy_recall"] = 1.0
    r["repeat_R"] = 1.0 if e82.REPEAT_R["value"] is None else e82.REPEAT_R["value"]
    r["backend"] = "mps_fp32" if USE_MPS else "cpu"
    r["seconds"] = round(time.time() - t0, 1)
    del W, calls
    return r


def main():
    level = sys.argv[1]  # u0.07 or u0.19
    r_arg = sys.argv[2]  # R1.0 or R0.8
    R_val = float(r_arg[1:])
    cond = f"{level}_T0.68"

    e82.inp.keep_fractions = e82.qk.keep_recorded
    e82.r47.install()
    e82.e78.install()
    install_drive_bursts()
    torch.set_num_threads(5)

    if R_val < 1.0:
        e82.REPEAT_R["value"] = R_val
    else:
        e82.REPEAT_R["value"] = None

    out_path = OUT_DIR / f"e91_ca3_{level}_{r_arg}.json"
    res = json.loads(out_path.read_text()) if out_path.is_file() else {}
    row = res.setdefault(cond, {})

    c = e82.capture(cond)
    c["rates"] = fd.WATSON_RATES

    variants = ["burst_only", "burst_win150", "burst_ach_rec"]
    arms = ["control", "0.74"]
    for variant in variants:
        for arm in arms:
            key = f"{variant}_{arm}"
            if key in row:
                print(cond, r_arg, key, "already done", flush=True)
                continue
            r = run_arm(c, arm, cond, variant)
            row[key] = r
            summary = {k: v for k, v in r.items() if k != "bisection"}
            print(cond, r_arg, key, json.dumps(summary), flush=True)
            out_path.write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
