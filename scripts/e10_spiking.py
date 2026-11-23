"""E10 seventeenth amendment: a spiking CA3 pyramidal cell (a spike response model) in place of
the rate rule. Each cell's potential above rest, in units (0.56 mV), is the sum of the
postsynaptic potentials it receives, each with its recorded peak and time course, less
inhibition and less its own afterhyperpolarizations; it spikes when that potential reaches its
own voltage threshold, outside its refractory period. Values and sources: docs/e10_protocol.md,
"Seventeenth amendment before any run on the lists it names".

    python scripts/e10_spiking.py --cell
    python scripts/e10_spiking.py --part 0 --of 3 --out results/logs/e10_spiking_1.json
    python scripts/e10_spiking.py --merge results/logs/e10_spiking_*.json
"""

import argparse
import contextlib
import importlib.util
import json
import math
import subprocess
import sys
import time
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca1space, ca3space  # noqa: E402
from trisynapsnet.eval import foundations as fd  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402

_spec = importlib.util.spec_from_file_location("e10_plateau", REPO / "scripts" / "e10_plateau.py")
pl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pl)
ci, sw = pl.ci, pl.sw

OUT_JSON = REPO / "results" / "e10_spiking.json"
OUT_MD = REPO / "results" / "e10_spiking.md"
CELL_JSON = REPO / "results" / "e10_spiking_cell.json"
CELL_MD = REPO / "results" / "e10_spiking_cell.md"
GAIN_SEEDS, TEST_SEEDS, RECALL_SEEDS, RESET_SEEDS = range(4), range(60, 70), range(60, 65), range(60, 62)

MV = fd.RECURRENT_EPSP_MV
# Voltage threshold above rest, mV: (thorny centre, thorny sd, athorny centre, athorny sd).
# Linaro, Levy and Hunt 2022, S1 Table: first-spike threshold thorny -44 [-48, -39], a-thorny
# -50 [-53, -47] mV; sd = (Q3 - Q1) / 1.349. "vivo": above the in-vivo whole-cell rest, -57 mV
# (Zucca and colleagues 2017). "slice": the fit to Vyleta and colleagues 2016 from -70 mV
# (21.0, sd 9.7; results/diagnostics_20261122/voltage_rule.txt), athorny 6 mV below the thorny
# centre as recorded.
THRESHOLDS = {"vivo": (-44.0 + 57.0, 9.0 / 1.349, -50.0 + 57.0, 6.0 / 1.349),
              "slice": (21.0, 9.7, 21.0 - 6.0, 6.0 / 1.349)}
REC_DECAY_MS = fd.OUTPUT_WINDOW_MS     # unitary CA3-CA3 EPSP decay at 34 C (Guzman 2016)
MOSSY_DECAY_MS = 134.0                 # unitary mossy EPSP decay (Vyleta and colleagues 2016)
MOSSY_RISE_2080_MS = 3.6               # its 20-80% rise time (same paper)
BURST_SPIKES = 3.3                     # spikes per granule-cell burst (Pernia-Andrade and Jonas 2014)
AHP_MV = (6.2, 1.2)                    # thorny, athorny (Linaro, Levy and Hunt 2022, S1 Table)
AHP_TAU_MS = fd.ADAPT_TAU_MS           # the model's adaptation decay (Ecker and colleagues 2022 fit)
AHP_TAU_RANGE_MS = 50.0                # Storm 1989, CA1 medium AHP (the model's range)
REFRACTORY_MS = 4.0                    # below the shortest in-vivo interval, 4.9 ms (Kowalski 2016)
REFRACTORY_RANGE_MS = 2.0              # one step
CONFIG = {"end": "vivo", "refractory_ms": REFRACTORY_MS, "ahp_tau_ms": AHP_TAU_MS}
DEFAULT = dict(CONFIG)
POINTS = [("vivo", p, share) for p in (0.09, 0.3, 1.0) for share in (0.5, 1.0)] + [("slice", 0.3, 0.5)]
LONG = 1_000_000
_orig_step, _orig_start, _orig_thresholds = fd.step_dynamics, fd.Fire.start, fd.cell_thresholds


def _rise_tau(decay=MOSSY_DECAY_MS, rise=MOSSY_RISE_2080_MS):
    """The rising time constant of exp(-t/decay) - exp(-t/tau_r) whose 20-80% rise is `rise`."""
    def t_at(level, tr):
        peak_t = tr * decay / (decay - tr) * math.log(decay / tr)
        k = lambda t: math.exp(-t / decay) - math.exp(-t / tr)  # noqa: E731
        top, lo, hi = k(peak_t), 0.0, peak_t
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if k(mid) < level * top else (lo, mid)
        return 0.5 * (lo + hi)
    lo, hi = 0.05, 20.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if t_at(0.8, mid) - t_at(0.2, mid) < rise:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


MOSSY_RISE_TAU_MS = _rise_tau()
_KD, _KR = math.exp(-fd.DT_MS / MOSSY_DECAY_MS), math.exp(-fd.DT_MS / MOSSY_RISE_TAU_MS)
# the mossy kernel's peak on the 2 ms grid, so that one input of x units peaks at x
MOSSY_NORM = 1.0 / max(_KD ** j - _KR ** j for j in range(1, 200))


def threshold_mv(thorny, seed, end=None):
    """Each cell's voltage threshold above rest (mV): normal by type, cut at rest (a draw at or
    below rest is replaced by the inverse-CDF draw of the normal above it), from the list's seed."""
    mu_t, sd_t, mu_a, sd_a = THRESHOLDS[end or CONFIG["end"]]
    mu = torch.where(thorny, torch.tensor(mu_t), torch.tensor(mu_a)).double()
    sd = torch.where(thorny, torch.tensor(sd_t), torch.tensor(sd_a)).double()
    g = ca3space.generator("e10 spiking thresholds", seed)
    u = torch.rand(thorny.shape, generator=g).double()
    lo = torch.special.ndtr(-mu / sd)
    return (mu + sd * torch.special.ndtri(lo + (1.0 - lo) * u)).float()


def cell_thresholds(theta, thorny, ratio, spread=None, seed=None):
    """Replaces fd.cell_thresholds: thresholds in units (mV / 0.56)."""
    t = torch.ones(1, dtype=torch.bool) if thorny is None else thorny
    return threshold_mv(t, seed) / MV


class SpikeState(fd.State):
    """The spiking state carried from one call of the dynamics to the next (recall to withdrawal)."""

    def __init__(self, **kw):
        for k, v in kw.items():
            setattr(self, k, v)
        self.fresh = False


def by_type(thorny, pair, like):
    t = thorny if torch.is_tensor(thorny) else torch.tensor(bool(thorny))
    return torch.where(t, torch.tensor(float(pair[0])), torch.tensor(float(pair[1]))).expand_as(like)


def simulate(state, ext, rec, fire, n_steps, arrivals=None, ffi=None, ffi_from=1, ffi_until=None,
             step0=0, count_from=0, trace=False):
    """Spike response dynamics for (rows, n) cells over n_steps steps of 2 ms.

    arrivals: {step: (rows, n) units} mossy PSP amplitudes arriving at that absolute step.
    ext: held input (units). Returns (state, last step with a spike, no spike in the last step,
    at least one spike from count_from on, and with trace the potential at every step)."""
    c = fire.cells
    rows, n = ext.shape
    z = torch.zeros(rows, n)
    if isinstance(state, SpikeState):
        st = state
        R, ma, mb, fpot, inh = st.R.clone(), st.ma.clone(), st.mb.clone(), st.fpot.clone(), st.inh.clone()
        y, w, since, left, acc, prev = (st.y.clone(), st.w.clone(), st.since.clone(), st.left.clone(),
                                        st.acc.clone(), st.prev.clone())
    else:
        R, ma, mb, fpot, y, w, acc, prev = z.clone(), z.clone(), z.clone(), z.clone(), z.clone(), \
            z.clone(), z.clone(), z.clone()
        inh = torch.zeros(rows, 1)
        since = torch.full((rows, n), LONG, dtype=torch.long)
        left = torch.zeros(rows, n, dtype=torch.long)
    theta = c.theta if torch.is_tensor(c.theta) else torch.tensor(float(c.theta))
    theta = theta.float().expand(rows, n)
    ahp = by_type(c.thorny, (AHP_MV[0] / MV, AHP_MV[1] / MV), z)
    burst_hz = c.burst_hz.float().expand(rows, n) if torch.is_tensor(c.burst_hz) else \
        torch.full((rows, n), float(c.burst_hz))
    scale = c.inh_scale.float().expand(rows, n) if torch.is_tensor(c.inh_scale) else 1.0
    kout = math.exp(-fd.DT_MS / REC_DECAY_MS)
    ki = math.exp(-fd.DT_MS / fd.IPSC_DECAY_MS)
    ka = math.exp(-fd.DT_MS / CONFIG["ahp_tau_ms"])
    ref = fd.steps_of(CONFIG["refractory_ms"])
    rearm = fd.steps_of(fd.REARM_MS)
    gain = 0.0 if fire.gain is None else float(fire.gain)
    dt_s = fd.DT_MS / 1000.0
    count = torch.zeros(rows, n)
    last = torch.zeros(rows, dtype=torch.long)
    out = []
    for k in range(n_steps):
        a = step0 + k
        since = since + 1
        if prev.any():
            R = R * kout + rec.delta(prev)
        else:
            R = R * kout
        ma, mb = ma * _KD, mb * _KR
        if arrivals and a in arrivals:
            ma, mb = ma + arrivals[a], mb + arrivals[a]
        inh = ki * inh + (1.0 - ki) * gain * y.sum(dim=1, keepdim=True)
        target = ffi if (ffi is not None and ffi_from <= a and (ffi_until is None or a < ffi_until)) else None
        fpot = ki * fpot + ((1.0 - ki) * target if target is not None else 0.0)
        u = R + (ma - mb) * MOSSY_NORM + ext - fpot - inh * scale - w
        thr = (u >= theta) & (since >= ref)
        onset = thr & (since >= rearm) & (burst_hz > 0)
        left = torch.where(onset, torch.full_like(left, fd.steps_of(fd.BURST_MS)), left)
        acc = torch.where(onset, torch.zeros_like(acc), acc)
        inburst = (left > 0) & ~onset & (u + w >= theta)
        acc = acc + torch.where(inburst, burst_hz * dt_s, torch.zeros_like(acc))
        bs = torch.floor(acc + 1e-6)
        acc = acc - bs
        left = (left - 1).clamp_min(0)
        spikes = torch.maximum(thr.float(), bs)
        fired_now = spikes > 0
        since = torch.where(fired_now, torch.zeros_like(since), since)
        w = w * ka + ahp * spikes
        y = y * kout + spikes
        if k >= count_from:
            count = count + spikes
        last[fired_now.any(dim=1)] = k + 1
        prev = spikes
        if trace:
            out.append(u.clone())
    final = SpikeState(V=u if n_steps else z, w=w, R=R, ma=ma, mb=mb, fpot=fpot, inh=inh, y=y,
                       since=since, left=left, acc=acc, prev=prev, exc=z, age=torch.zeros_like(since))
    final.spikes = count
    res = (final, last, ~(prev > 0).any(dim=1), count >= fd.SPIKES_TO_JOIN)
    return res + (torch.stack(out),) if trace else res


def mossy_arrivals(mossy, facilitation, mossy_single):
    """The PSPs one dentate event brings: a single-spike granule cell's at onset; a bursting
    one's at 0, 4.06, 8.12 and 12.18 ms with the burst ratios, the fourth weighted 0.3 (3.3 spikes
    per burst on average)."""
    arr = {}
    if mossy is not None:
        f = (1.0,) if facilitation is None else tuple(facilitation)
        factors = list(f) + ([(BURST_SPIKES - len(f)) * f[-1]] if len(f) == 3 else [])
        for j, x in enumerate(factors):
            s = fd.steps_of(j * fd.GRANULE_BURST_ISI_MS)
            arr[s] = arr.get(s, 0.0) + mossy * x
    if mossy_single is not None:
        arr[0] = arr.get(0, 0.0) + mossy_single
    return arr


def step(state, ext, rec, fire, n_steps, mossy=None, facilitation=None, ffi=None, ffi_from=1,
         ffi_until=None, step0=0, count_from=0, mossy_single=None):
    """Replaces fd.step_dynamics (same arguments and returns), with the cortical feedforward
    inhibition of the fourteenth amendment on the perforant input."""
    return simulate(state, ci.inhibited(ext), rec, fire, n_steps,
                    arrivals=mossy_arrivals(mossy, facilitation, mossy_single), ffi=ffi,
                    ffi_from=ffi_from, ffi_until=ffi_until, step0=step0, count_from=count_from)


def start(self, E, iters=60):
    """Replaces fd.Fire.start: recall starts at rest; V holds the perforant potential alone (net
    of cortical inhibition) for the logged starting state."""
    E = ci.inhibited(E)
    return fd.State(E.clone(), inh=torch.zeros(E.shape[0], 1), exc=torch.zeros_like(E))


@contextlib.contextmanager
def spiking(end="vivo", refractory_ms=REFRACTORY_MS, ahp_tau_ms=AHP_TAU_MS):
    """Installs the spike rule (dynamics, start of recall, thresholds) and removes it."""
    key = tuple(float(v) for v in fd.ADAPT) + (float(fd.REARM_MS),)
    if key not in fd._ADAPTED_RULES:
        # make_cells asks for the rate rule's fit; compute it with the unpatched dynamics
        saved = fd.step_dynamics
        fd.step_dynamics = _orig_step
        try:
            fd.adapted_rule(fd.ADAPT, fd.REARM_MS)
        finally:
            fd.step_dynamics = saved
    before = (fd.step_dynamics, fd.Fire.start, fd.cell_thresholds)
    CONFIG.update(end=end, refractory_ms=float(refractory_ms), ahp_tau_ms=float(ahp_tau_ms))
    fd.step_dynamics, fd.Fire.start, fd.cell_thresholds = step, start, cell_thresholds
    try:
        yield
    finally:
        fd.step_dynamics, fd.Fire.start, fd.cell_thresholds = before
        CONFIG.clear()
        CONFIG.update(DEFAULT)


# ---------------------------------------------------------------- single-cell checks

class _NoRecurrent():
    def delta(self, change):
        return torch.zeros_like(change)

    def full(self, out):
        return torch.zeros_like(out)


def population(n, thorny, end, seed=17):
    t = torch.full((n, 1), bool(thorny))
    theta = threshold_mv(t, seed, end) / MV
    cells = fd.Cells(theta, t, adapt=None)
    cells.burst_hz = torch.zeros(n, 1)
    return fd.Fire(0.0, cells)


def spike_share(fire, inputs_mv, window_ms, n_steps):
    """The share of cells with at least one spike in [window) ms, given mossy PSPs (mV) at times."""
    n = fire.cells.theta.shape[0]
    arr = {}
    for t_ms, mv in inputs_mv:
        s = fd.steps_of(t_ms)
        arr[s] = arr.get(s, 0.0) + torch.full((n, 1), mv / MV)
    st, _, _, _ = simulate(fd.State(torch.zeros(n, 1)), torch.zeros(n, 1), _NoRecurrent(), fire,
                           n_steps, arrivals=arr, count_from=fd.steps_of(window_ms[0]))
    # spikes counted from the window's start to n_steps (the window's end)
    return (st.spikes[:, 0] >= 1).float().mean().item()


def cell_checks(n=100_000):
    zucca = {0.18: 1.7, 0.48: 3.6, 0.89: 5.7, 1.69: 18.1}
    chance = 5.2
    out = {"n_cells": n, "mossy_rise_tau_ms": MOSSY_RISE_TAU_MS, "rows": []}
    for end in ("vivo", "slice"):
        for ref in (REFRACTORY_MS, REFRACTORY_RANGE_MS):
            for tau in (AHP_TAU_MS, AHP_TAU_RANGE_MS):
                with spiking(end, ref, tau):
                    for kind in ("thorny", "athorny"):
                        fire = population(n, kind == "thorny", end)
                        row = {"end": end, "refractory_ms": ref, "ahp_tau_ms": tau, "type": kind,
                               "one_9.6": spike_share(fire, [(0, 9.6)], (0, 50), fd.steps_of(50)),
                               "third_of_three_50hz": spike_share(
                                   fire, [(0, 9.6), (20, 9.6 * 2.57), (40, 9.6 * 3.12)], (40, 60),
                                   fd.steps_of(60))}
                        for mv in zucca:
                            row["one_{}".format(mv)] = spike_share(fire, [(0, mv)], (0, 50),
                                                                    fd.steps_of(50))
                        out["rows"].append(row)
    main = {(r["end"], r["refractory_ms"], r["ahp_tau_ms"], r["type"]): r for r in out["rows"]}
    v = main[("slice", REFRACTORY_MS, AHP_TAU_MS, "thorny")]
    z = main[("vivo", REFRACTORY_MS, AHP_TAU_MS, "thorny")]
    check1 = {"one": v["one_9.6"], "one_line": [0.04, 0.20],
              "third": v["third_of_three_50hz"], "third_line": [0.73, 0.91]}
    check1["pass"] = (0.04 <= v["one_9.6"] <= 0.20) and (0.73 <= v["third_of_three_50hz"] <= 0.91)
    check2 = {"rows": []}
    for mv, rec in zucca.items():
        evoked = max(0.0, rec - chance)
        got = 100.0 * z["one_{}".format(mv)]
        check2["rows"].append({"mv": mv, "recorded_pct": rec, "less_chance_pct": evoked,
                               "model_pct": got, "pass": abs(got - evoked) <= chance})
    check2["pass"] = all(r["pass"] for r in check2["rows"])
    out["check1_vyleta_slice_end"], out["check2_zucca_main"] = check1, check2
    # the stop rule is replaced (addition before any run): the network points run either way
    out["network_runs"] = True
    return out


def write_cell(out, path_json=CELL_JSON, path_md=CELL_MD):
    Path(path_json).write_text(json.dumps(out, indent=1))
    c1, c2 = out["check1_vyleta_slice_end"], out["check2_zucca_main"]
    pct = lambda x: "{:.1f}%".format(100 * x)  # noqa: E731
    lines = ["# E10 seventeenth amendment: single-cell checks of the spiking CA3 cell", "",
             "{:,} model cells of each type, thresholds drawn by the amendment's rule; input from "
             "rest with nothing else. The mossy PSP rises with a {:.2f} ms exponential (20 to 80% "
             "in 3.6 ms) and decays with 134 ms.".format(out["n_cells"], out["mossy_rise_tau_ms"]),
             "", "## Check 1: Vyleta and colleagues 2016 (slices), threshold 21.0 ± 9.7 mV above "
             "−70 mV", "",
             "| reading | model | recorded | pass line | pass |", "|---|---|---|---|---|",
             "| one 9.6 mV input | {} | 12% ± 8% | 4% to 20% | {} |".format(
                 pct(c1["one"]), "yes" if 0.04 <= c1["one"] <= 0.20 else "no"),
             "| third of three at 50 Hz | {} | 82% ± 9% | 73% to 91% | {} |".format(
                 pct(c1["third"]), "yes" if 0.73 <= c1["third"] <= 0.91 else "no"),
             "", "## Check 2: Zucca and colleagues 2017 (in vivo), threshold 13.0 ± 6.67 mV above "
             "−57 mV", "",
             "| EPSP | model | recorded | recorded less chance (5.2%) | pass line | pass |",
             "|---|---|---|---|---|---|"]
    for r in c2["rows"]:
        lines.append("| {} mV | {:.1f}% | {}% | {:.1f}% | {:.1f}% to {:.1f}% | {} |".format(
            r["mv"], r["model_pct"], r["recorded_pct"], r["less_chance_pct"],
            max(0.0, r["less_chance_pct"] - 5.2), r["less_chance_pct"] + 5.2,
            "yes" if r["pass"] else "no"))
    lines += ["", "Check 1 {}; check 2 {}. {}".format(
        "passes" if c1["pass"] else "fails", "passes" if c2["pass"] else "fails",
        "By the addition before any run, the network points run whatever the checks show, "
        "each labelled with this outcome."), "",
        "## Every condition (no pass lines)", "",
        "| threshold | refractory (ms) | AHP decay (ms) | type | 9.6 mV | third of three | 0.18 mV "
        "| 0.48 mV | 0.89 mV | 1.69 mV |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in out["rows"]:
        lines.append("| {} | {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
            "13.0 ± 6.67 mV above −57" if r["end"] == "vivo" else "21.0 ± 9.7 mV above −70",
            r["refractory_ms"], r["ahp_tau_ms"], r["type"], pct(r["one_9.6"]),
            pct(r["third_of_three_50hz"]), pct(r["one_0.18"]), pct(r["one_0.48"]),
            pct(r["one_0.89"]), pct(r["one_1.69"])))
    lines += ["", "Athorny cells receive no mossy input in the model; their rows show the same "
              "inputs given to their thresholds (7.0 or 15.0 ± 4.45 mV).", ""]
    Path(path_md).write_text("\n".join(lines))


# ---------------------------------------------------------------- network

def commit():
    try:
        return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=REPO, capture_output=True,
                              text=True).stdout.strip()
    except OSError:
        return None


def run_point(point, cfg, codes, base, baseline):
    end, p, share = point
    label = "threshold {} plateau {} share {}".format(end, p, share)
    t0 = time.time()
    s = ci.settings("built", pl.BASE_F)
    with pl.plateau_rule(p), ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION), spiking(end):
        gin = sw.list_inputs([(sd, sw.study_codes(codes, sd, share)) for sd in GAIN_SEEDS], cfg)
        gs = sw.set_gain(s, cfg, gin, base)
        ci.STATE["phase"] = "recall"
        gr = sw.set_gain(dict(s, ach=None, ach_recall=False), cfg, gin, base)
        ci.STATE["phase"] = "study"
        del gin
        gains = json.loads(json.dumps(base))
        gains["ca3"][ci.NAME] = {"gain": gs["gain"]}
        gains.setdefault("ca3_recall", {})[ci.NAME] = {"gain": gr["gain"]}
        studies = {sd: sw.study_codes(codes, sd, share) for sd in TEST_SEEDS}
        inputs = sw.list_inputs(list(studies.items()), cfg)
        ec = sum(fd.overlap_ratio(i["act"]) for i in inputs) / len(inputs)
        p_ec = sum(i["act"].float().mean().item() for i in inputs) / len(inputs)
        dist = sw.distinctness(s, cfg, inputs, gains, gs["gain"])
        del inputs
    per = []
    for sd in RECALL_SEEDS:
        with pl.plateau_rule(p), ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION), spiking(end):
            per.append(ci.recall_list(s, cfg, gains, studies[sd], sd, baseline, sd in RESET_SEEDS))
    mean = {}
    for k in sorted(set().union(*per)):
        have = [r[k] for r in per if k in r]
        mean[str(k)] = {m: sum(x[m] for x in have) / len(have) for m in have[0]}
        mean[str(k)]["lists"] = len(have)
    return label, {"label": label, "end": end, "p": p, "share": share, "ec_ratio": ec,
                   "ec_similarity": sw.similarity(ec, p_ec), "study": gs, "recall": gr,
                   "distinct": dist, "rows": mean, "per_list": per, "seconds": time.time() - t0,
                   "commit": commit()}


def run(args):
    torch.set_num_threads(args.threads)
    fd.adapted_rule(fd.ADAPT, fd.REARM_MS)      # outside every patch (see spiking)
    cfg = rc.scaled_model(rc.DENOMINATOR)
    base = fd.load_gains(args.gains)
    codes = bh.Codes(bh.encode_split("background"))
    baseline = ca1space.background_reference(str(bh.CACHE))[0]
    out = {"points": {}, "peak_rss_gb": 0.0}
    for j, point in enumerate(POINTS):
        if j % args.of != args.part:
            continue
        label, r = run_point(point, cfg, codes, base, baseline)
        out["points"][label] = json.loads(json.dumps(r, default=str))
        out["peak_rss_gb"] = rc.peak_rss_gb()
        Path(args.out).write_text(json.dumps(out, indent=1))
        w = r["rows"]
        print("{:36s} sim {:.2f} | gains {:.4g} {:.4g} ({} {}) | ratio {:.2f} {} | DG off reset best "
              "{:.0%} 75% {:.0%} own {:.2f} | none {:.0%} | DG on 50%: {:.0%} | {:.0f}s".format(
                  label, r["ec_similarity"], r["study"]["gain"], r["recall"]["gain"],
                  r["study"]["reached"], r["recall"]["reached"], r["distinct"]["ratio"],
                  "pass" if r["distinct"]["verdict"]["pass"] else "fail",
                  w["learned|no_dg_reset|1.0"]["best"], w["learned|no_dg_reset|0.75"]["best"],
                  w["learned|no_dg_reset|0.75"]["own"], w["none|no_dg_reset|1.0"]["best"],
                  w["learned|intact|0.5"]["best"], r["seconds"]), flush=True)


def merge(args):
    out = {"points": {}, "peak_rss_gb": 0.0}
    for f in args.merge:
        d = json.loads(Path(f).read_text())
        out["points"].update(d["points"])
        out["peak_rss_gb"] = max(out["peak_rss_gb"] or 0.0, d.get("peak_rss_gb") or 0.0)
    Path(args.out_json).write_text(json.dumps(out, indent=1))

    def pc(r, k, m):
        return "{:.0%}".format(r["rows"][k][m]) if k in r["rows"] else "n/a"

    def cells(r, k):
        return "{:.0f}".format(r["rows"][k]["cells"]) if k in r["rows"] else "n/a"

    rows = ["| threshold | plateau share | entorhinal similarity | gains reached | overlap (first, last) "
            "| distinct | DG off, gain reset: best match, whole | 75% cue | 50% cue | own pattern "
            "returned, 75% cue | other patterns | no learning, best match | DG off, recall gain: "
            "best match, whole (cells) | DG on: best match, whole | 50% cue: learned (none) | "
            "active after cue, DG on |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    order = {"vivo": 0, "slice": 1}
    for _, r in sorted(out["points"].items(), key=lambda kv: (order[kv[1]["end"]], kv[1]["p"],
                                                              -kv[1]["share"])):
        d = r["distinct"]
        rows.append("| {} | {} | {:.2f} | {} | {:.2f} ({:.2f}, {:.2f}) | {} | {} | {} | {} | {} | {} | "
                    "{} | {} ({}) | {} | {} ({}) | {} |".format(
                        "13.0 mV above −57" if r["end"] == "vivo" else "21.0 mV above −70",
                        r["p"], r["ec_similarity"],
                        "yes" if r["study"]["reached"] and r["recall"]["reached"] else "no",
                        d["ratio"], d["first"], d["last"], "pass" if d["verdict"]["pass"] else "fail",
                        pc(r, "learned|no_dg_reset|1.0", "best"),
                        pc(r, "learned|no_dg_reset|0.75", "best"),
                        pc(r, "learned|no_dg_reset|0.5", "best"),
                        pc(r, "learned|no_dg_reset|0.75", "own"),
                        pc(r, "learned|no_dg_reset|0.75", "others"),
                        pc(r, "none|no_dg_reset|1.0", "best"),
                        pc(r, "learned|no_dg|1.0", "best"), cells(r, "learned|no_dg|1.0"),
                        pc(r, "learned|intact|1.0", "best"),
                        pc(r, "learned|intact|0.5", "best"), pc(r, "none|intact|0.5", "best"),
                        pc(r, "learned|intact|1.0", "active")))
    label = ""
    if Path(args.cell_json).exists():
        c = json.loads(Path(args.cell_json).read_text())
        label = ("Single-cell checks (`results/e10_spiking_cell.md`): check 1 (Vyleta, threshold "
                 "21.0 mV above −70) {}; check 2 (Zucca, threshold 13.0 mV above −57) {}. Every "
                 "row below was run with these outcomes.".format(
                     "passed" if c["check1_vyleta_slice_end"]["pass"] else "failed",
                     "passed" if c["check2_zucca_main"]["pass"] else "failed"))
    Path(args.out_md).write_text("\n".join(
        ["# E10 seventeenth amendment: the spiking CA3 cell in the network", "", label, "",
         "Gains on background seeds 0 to 3; stored patterns on list 0 of seeds 60 to 69; recall on "
         "seeds 60 to 64 (64 cues each), with dentate input off and the gain set again on seeds 60 "
         "and 61. Plateau rule, cortical feedforward inhibition (ρ 0.85, × 0.68 at recall) and "
         "dentate input 9.6 mV with the burst ratios as the fifteenth amendment. Recorded plateau "
         "shares bearing on p: 0.05 to 0.09. Chance for the best match is 1/128. CA3 activity "
         "only; no score.", "", *rows, ""]))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--cell", action="store_true", help="the single-cell checks only")
    p.add_argument("--cells", type=int, default=100_000)
    p.add_argument("--part", type=int, default=0)
    p.add_argument("--of", type=int, default=1)
    p.add_argument("--threads", type=int, default=2)
    p.add_argument("--gains", default=str(REPO / "results" / "e10_gains.json"))
    p.add_argument("--out", default=str(REPO / "results" / "logs" / "e10_spiking.json"))
    p.add_argument("--out-json", default=str(OUT_JSON))
    p.add_argument("--out-md", default=str(OUT_MD))
    p.add_argument("--cell-json", default=str(CELL_JSON))
    p.add_argument("--merge", nargs="+", default=None)
    args = p.parse_args(argv)
    if args.cell:
        out = cell_checks(args.cells)
        write_cell(out)
        print(json.dumps({k: out[k] for k in ("check1_vyleta_slice_end", "check2_zucca_main",
                                              "network_runs")}, indent=1))
        return out
    return merge(args) if args.merge else run(args)


if __name__ == "__main__":
    main()
