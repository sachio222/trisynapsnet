"""MPS fp32 accelerator for foundations.step_dynamics (E91/E92/E93).

Runs the exact same equations as foundations.step_dynamics on Apple Silicon GPU
(torch.device("mps")) in float32, replacing CPU sparse CSR matmul with dense
fp32 matmul on MPS (10-50x faster at N=21,500, max diff ~1e-6 vs CPU).
"""
import math
import sys
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import e82_inhibition as e82  # noqa: E402

fd = e82.fd


def get_device():
    if torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")


def _to(x, dev):
    if torch.is_tensor(x):
        return x.to(dev)
    return x


class MPSRecurrent():
    """Holds W on MPS once per arm so repeated bisection calls pay zero transfer cost."""

    def __init__(self, W_cpu, dev=None):
        self.dev = dev or get_device()
        self.W = W_cpu.to(device=self.dev, dtype=torch.float32).contiguous()

    def full(self, out):
        return out @ self.W

    def delta(self, change):
        return change @ self.W


@torch.no_grad()
def step_dynamics_mps(state, ext, rec_mps, fire, n_steps, mossy=None, facilitation=None,
                      ffi=None, ffi_from=1, ffi_until=None, step0=0, count_from=0,
                      mossy_single=None):
    """Exact fp32 MPS equivalent of foundations.step_dynamics."""
    dev = rec_mps.dev
    c = fire.cells

    V = state.V.to(dev, dtype=torch.float32).clone()
    age = state.age.to(dev, dtype=torch.long).clone()
    inh = state.inh.to(dev, dtype=torch.float32).clone()
    syn = state.exc.to(dev, dtype=torch.float32).clone()
    w = state.w.to(dev, dtype=torch.float32).clone()
    ruled = c.has_rule_d
    since = state.since.to(dev, dtype=torch.long).clone()
    left = state.left.to(dev, dtype=torch.long).clone()
    acc = state.acc.to(dev, dtype=torch.float32).clone()

    ext_d = ext.to(dev, dtype=torch.float32)
    mossy_d = mossy.to(dev, dtype=torch.float32) if mossy is not None else None
    mossy_s_d = mossy_single.to(dev, dtype=torch.float32) if mossy_single is not None else None
    ffi_d = ffi.to(dev, dtype=torch.float32) if ffi is not None else None

    theta = _to(c.theta.float() if torch.is_tensor(c.theta) else float(c.theta), dev)
    inh_scale = _to(c.inh_scale, dev)
    decay = _to(c.decay, dev)
    rmax = _to(c.rmax, dev)
    burst_hz = _to(c.burst_hz, dev)
    fi_gain = _to(c.fi_gain, dev)
    fi_c = _to(c.fi_c, dev)
    beta = _to(c.beta, dev) if c.beta is not None else None
    rule_d = _to(c.rule_d, dev)
    out_win = float(c.out)
    burst_steps = int(c.burst_steps)
    rearm_steps = int(c.rearm_steps)
    adapt_keep = float(c.adapt_keep)
    gain = float(fire.gain) if fire.gain is not None else 0.0
    has_k = fire.k is not None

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

    assert not has_k, "step_dynamics_mps is for feedback inhibition (fire.k is None)"

    r = calc_rate(V, w)
    window = None
    if ruled:
        if state.fresh:
            left = torch.where(rule_d & (r > 0), torch.full_like(left, burst_steps - 1), left)
        window = rule_d & (r > 0) & (left > 0)
    out = calc_firing(r, age, window) * out_win
    used = out.clone()
    R = rec_mps.full(used) if used.any() else torch.zeros_like(V)
    last = torch.zeros(V.shape[0], dtype=torch.long, device=dev)
    spikes = torch.zeros_like(V)
    keep = math.exp(-fd.DT_MS / fd.IPSC_DECAY_MS)
    keep_e = math.exp(-fd.DT_MS / fd.EPSC_DECAY_MS)
    per_step = fd.DT_MS / 1000.0
    out_tol = float(fd.OUT_TOL)

    def excitation(step):
        E = R + ext_d
        if mossy_d is not None:
            if facilitation is not None:
                fk = int((step * fd.DT_MS) // fd.GRANULE_BURST_ISI_MS)
                E = E + mossy_d * facilitation[min(fk, len(facilitation) - 1)]
            else:
                E = E + mossy_d
        if mossy_s_d is not None:
            E = E + mossy_s_d
        if ffi_d is not None and ffi_from <= step and (ffi_until is None or step < ffi_until):
            E = E - ffi_d
        return E

    for k in range(n_steps):
        syn = keep_e * syn + (1.0 - keep_e) * excitation(step0 + k)
        inh = keep * inh + (1.0 - keep) * gain * out.sum(dim=1, keepdim=True)
        V = decay * V + (1.0 - decay) * (syn - inh * inh_scale)
        new = calc_rate(V, w)
        age = torch.where(new > 0, torch.where(r > 0, age + 1, torch.zeros_like(age)),
                          torch.zeros_like(age))
        if ruled:
            since = since + 1
            start = rule_d & (new > 0) & ~(r > 0) & (left == 0) & (since >= rearm_steps)
            left = torch.where(start, torch.full_like(left, burst_steps), left)
            window = rule_d & (left > 0) & (V > theta)
        rate_now = calc_firing(new, age, window)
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
            R = R + rec_mps.delta(change)
            used = used + change
        flipped = ((new > 0) != (r > 0)).any(dim=1)
        last = torch.where(flipped, torch.full_like(last, k + 1), last)
        if k >= count_from:
            spikes = spikes + rate_now * per_step
        r = new

    E = excitation(step0 + n_steps)
    target = calc_rate(E - gain * out.sum(dim=1, keepdim=True) * inh_scale, w)
    fixed = ((target - r).abs() <= fd.RATE_TOL_HZ).all(dim=1)
    joined = (spikes >= fd.SPIKES_TO_JOIN).cpu()
    final = fd.State(V.cpu(), age.cpu(), inh.cpu(), syn.cpu(), w.cpu(), since.cpu(), left.cpu(), acc.cpu())
    final.spikes = spikes.cpu()
    return final, last.cpu(), fixed.cpu(), joined


def window_mps(calls, rec_mps, m, n_steps=None, count_from=0, ach_rec=False):
    """Drop-in MPS replacement for e91.window_custom (keeps rec_mps resident on GPU)."""
    import copy
    joined = []
    for ext, _, fire, n0_steps, kw in calls:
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
            res = step_dynamics_mps(fd.State(torch.zeros_like(ext)), ext, rec_mps, fire, steps, **kw2)
        finally:
            fire.gain = g0
            fire.cells = cells0
        joined.append(res[3].float())
    return torch.cat(joined)


def fit_mps(calls, rec_mps, target, n_steps=None, count_from=0, ach_rec=False, start_lo=0.45):
    trace = []
    j_lo = window_mps(calls, rec_mps, start_lo, n_steps, count_from, ach_rec).sum(1).mean().item()
    trace.append((round(start_lo, 4), round(j_lo, 1)))
    if j_lo <= target:
        lo, hi = 0.0, start_lo
        cand = start_lo * 0.5
        while cand > 1e-4:
            jc = window_mps(calls, rec_mps, cand, n_steps, count_from, ach_rec).sum(1).mean().item()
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
            jh = window_mps(calls, rec_mps, hi, n_steps, count_from, ach_rec).sum(1).mean().item()
            trace.append((round(hi, 4), round(jh, 1)))
            if jh <= target:
                break
            lo, hi = hi, hi * 2.0
            if hi > 64.0:
                return hi, trace

    mid = 0.5 * (lo + hi)
    for _ in range(14):
        mid = 0.5 * (lo + hi)
        n = window_mps(calls, rec_mps, mid, n_steps, count_from, ach_rec).sum(1).mean().item()
        trace.append((round(mid, 4), round(n, 1)))
        if abs(n - target) <= max(1.0, 0.015 * target):
            break
        lo, hi = (lo, mid) if n < target else (mid, hi)
    return mid, trace


if __name__ == "__main__":
    # Quick exactness + speed verification against CPU step_dynamics at N=3,400
    import time
    dev = get_device()
    print("Device:", dev)
    g = torch.Generator().manual_seed(0)
    B, N = 32, 3400
    thorny = torch.rand(N, generator=g) > 0.24
    theta = fd.cell_thresholds(fd.THETA_IN_VIVO, thorny, fd.ATHORNY_THETA, fd.THETA_SPREAD, 0)
    cells = fd.Cells(theta, thorny, types=True, athorny_inhibition=fd.ATHORNY_INHIBITION,
                     adapt=fd.ADAPT, rearm=fd.REARM_MS)
    W = (torch.rand(N, N, generator=g) < 0.02).float() * 0.5
    W.fill_diagonal_(0)
    ext = torch.rand(B, N, generator=g) * 10.0
    mossy = (torch.rand(B, N, generator=g) < 0.05).float() * 40.0
    fire = fd.Fire(gain=0.05, cells=cells)
    st0 = fd.State(torch.zeros_like(ext))

    t0 = time.time()
    f_cpu, _, _, j_cpu = fd.step_dynamics(st0, ext, fd.DenseRecurrent(W), fire, 28,
                                          mossy=mossy, facilitation=fd.FACILITATION)
    t_cpu = time.time() - t0

    rec_m = MPSRecurrent(W, dev)
    t0 = time.time()
    f_mps, _, _, j_mps = step_dynamics_mps(st0, ext, rec_m, fire, 28,
                                           mossy=mossy, facilitation=fd.FACILITATION)
    t_mps = time.time() - t0
    diff_sp = (f_cpu.spikes - f_mps.spikes).abs().max().item()
    diff_j = (j_cpu != j_mps).sum().item()
    print(f"CPU: {t_cpu*1000:.1f} ms | MPS: {t_mps*1000:.1f} ms | max spike diff: {diff_sp:.2e} | joined mismatches: {diff_j}/{B*N}")
