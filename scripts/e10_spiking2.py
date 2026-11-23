"""E10 nineteenth amendment: the seventeenth amendment's spiking CA3 cell with three changes, each
from a recording (docs/e10_protocol.md, "Nineteenth amendment before any run on the lists it names").

Change 30: the perforant input of an event rises in proportion to time to its held level at a time
to peak of 10.48 or 23.85 ms (Baker and colleagues 2011, Tables 3 and 4).
Change 31: each cell's distance to threshold is drawn from the normal fitted to Zucca and
colleagues' in-vivo spike probabilities, 2.87 +- 1.29 mV (results/diagnostics_20261123/
backward_cell.json), cut at 0, per event (main) or per cell; athorny cells x 0.40 (main) or x 1.
Change 32: linear summation kept; check 1 gives each cell one mossy connection drawn from the
network's weight rule (uniform, mean 9.6 mV).

    python scripts/e10_spiking2.py --cell
    python scripts/e10_spiking2.py --part 0 --of 3 --out results/logs/e10_spiking2_1.json
    python scripts/e10_spiking2.py --merge results/logs/e10_spiking2_*.json
"""

import argparse
import contextlib
import importlib.util
import json
import math
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import torch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca1space, ca3space  # noqa: E402
from trisynapsnet.eval import foundations as fd  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402

_spec = importlib.util.spec_from_file_location("e10_spiking", REPO / "scripts" / "e10_spiking.py")
sp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sp)
ci, pl, sw = sp.ci, sp.pl, sp.sw

OUT_JSON = REPO / "results" / "e10_spiking2.json"
OUT_MD = REPO / "results" / "e10_spiking2.md"
CELL_JSON = REPO / "results" / "e10_spiking2_cell.json"
CELL_MD = REPO / "results" / "e10_spiking2_cell.md"
GAIN_SEEDS, TEST_SEEDS, RECALL_SEEDS, RESET_SEEDS = range(4), range(80, 90), range(80, 85), range(80, 82)

_fit = json.loads((REPO / "results" / "diagnostics_20261123" / "backward_cell.json").read_text())
DISTANCE_MV = (_fit["in_vivo"]["distance_to_threshold_mean_mV"], _fit["in_vivo"]["sd_mV"])
ATHORNY = (fd.ATHORNY_THETA, 1.0)          # fix 7's rule (100 / 250 pA), and its range end
TTP_MS = (10.48, 23.85)                    # Baker and colleagues 2011, Tables 3 and 4
MOSSY_MV = 9.6
CONFIG = {"ttp_ms": TTP_MS[0], "draw": "event", "athorny": ATHORNY[0]}
DEFAULT = dict(CONFIG)
# (time to peak ms, plateau share, entorhinal share kept, draw, athorny factor)
POINTS = ([(t, p, sh, "event", ATHORNY[0]) for t in TTP_MS for p in (0.09, 0.3) for sh in (0.36, 1.0)]
          + [(0.0, 0.3, 0.36, "event", ATHORNY[0]), (TTP_MS[0], 0.3, 0.36, "cell", ATHORNY[0]),
             (TTP_MS[0], 0.3, 0.36, "event", ATHORNY[1])])
CTX = []          # the event context: study (lists' seeds, drawing index) or recall (list seed, row)
FIRST = []        # cells that spike in the first step of each fresh recall call, per row
_study_sequence = fd.study_sequence


# ---------------------------------------------------------------- change 31: distance to threshold

def distance_mv(thorny, key):
    """Distances to threshold (mV) for one row of cells: normal by type, cut at 0 (a draw at or
    below 0 is replaced by the inverse-CDF draw of the normal above it), from key."""
    mu_t, sd_t = DISTANCE_MV
    f = CONFIG["athorny"]
    mu = torch.where(thorny, torch.tensor(mu_t), torch.tensor(mu_t * f)).double()
    sd = torch.where(thorny, torch.tensor(sd_t), torch.tensor(sd_t * f)).double()
    g = ca3space.generator("e10 spiking2 distance", *key)
    # a uniform draw of exactly 0 (probability 2^-24) would give a distance of exactly 0, a cell
    # that fires with no input; it is moved to the next representable draw (correction, twentieth
    # amendment)
    u = torch.rand(thorny.shape, generator=g).clamp_min(2.0 ** -24).double()
    lo = torch.special.ndtr(-mu / sd)
    return (mu + sd * torch.special.ndtri(lo + (1.0 - lo) * u)).float()


@contextlib.contextmanager
def context(**kw):
    CTX.append(dict(kw))
    try:
        yield CTX[-1]
    finally:
        CTX.pop()


def event_thetas(thorny, rows):
    """Thresholds (units) for the rows of one fresh call of the dynamics, from the event context."""
    if not CTX:
        raise RuntimeError("no event context for the distance draws")
    c = CTX[-1]
    t = thorny if thorny.dim() == 2 else thorny[None]
    t = t.expand(rows, t.shape[-1]) if t.shape[0] == 1 else t
    keys = []
    if c["phase"] == "study":
        if c.get("seeds") is None:
            raise ValueError("a study under the distance draws needs the lists' seeds")
        for b in range(rows):
            ls = int(c["seeds"][b])
            keys.append((ls, "cell") if CONFIG["draw"] == "cell" else (ls, "study", c["i"]))
        c["i"] += 1
    else:
        for r in range(rows):
            keys.append((int(c["ls"]), "cell") if CONFIG["draw"] == "cell"
                        else (int(c["ls"]), "recall", c["row"] + r))
        c["row"] += rows
    return torch.stack([distance_mv(t[r], keys[r]) for r in range(rows)]) / sp.MV


def cell_thresholds(theta, thorny, ratio, spread=None, seed=None):
    """Replaces fd.cell_thresholds: the mean distance by type (units), for the logged starting
    state only; the dynamics draw each event's distances."""
    t = torch.ones(1, dtype=torch.bool) if thorny is None else thorny
    mu = DISTANCE_MV[0]
    return torch.where(t, torch.tensor(mu), torch.tensor(mu * CONFIG["athorny"])) / sp.MV


# ---------------------------------------------------------------- dynamics

def simulate(state, ext, rec, fire, n_steps, theta=None, arrivals=None, ffi=None, ffi_from=1,
             ffi_until=None, step0=0, count_from=0, trace=False):
    """sp.simulate with each row's thresholds given (theta, (rows, n) units) and the held input
    ext rising in proportion to time to CONFIG["ttp_ms"] from the event's onset (change 30).
    Also counts the cells that spike in the event's first step (state.first)."""
    c = fire.cells
    rows, n = ext.shape
    z = torch.zeros(rows, n)
    if isinstance(state, sp.SpikeState):
        st = state
        R, ma, mb, fpot, inh = st.R.clone(), st.ma.clone(), st.mb.clone(), st.fpot.clone(), st.inh.clone()
        y, w, since, left, acc, prev = (st.y.clone(), st.w.clone(), st.since.clone(), st.left.clone(),
                                        st.acc.clone(), st.prev.clone())
    else:
        R, ma, mb, fpot, y, w, acc, prev = z.clone(), z.clone(), z.clone(), z.clone(), z.clone(), \
            z.clone(), z.clone(), z.clone()
        inh = torch.zeros(rows, 1)
        since = torch.full((rows, n), sp.LONG, dtype=torch.long)
        left = torch.zeros(rows, n, dtype=torch.long)
    if theta is None:
        theta = c.theta if torch.is_tensor(c.theta) else torch.tensor(float(c.theta))
    theta = theta.float().expand(rows, n)
    ahp = sp.by_type(c.thorny, (sp.AHP_MV[0] / sp.MV, sp.AHP_MV[1] / sp.MV), z)
    burst_hz = c.burst_hz.float().expand(rows, n) if torch.is_tensor(c.burst_hz) else \
        torch.full((rows, n), float(c.burst_hz))
    scale = c.inh_scale.float().expand(rows, n) if torch.is_tensor(c.inh_scale) else 1.0
    kout = math.exp(-fd.DT_MS / sp.REC_DECAY_MS)
    ki = math.exp(-fd.DT_MS / fd.IPSC_DECAY_MS)
    ka = math.exp(-fd.DT_MS / sp.CONFIG["ahp_tau_ms"])
    ref = fd.steps_of(sp.CONFIG["refractory_ms"])
    rearm = fd.steps_of(fd.REARM_MS)
    gain = 0.0 if fire.gain is None else float(fire.gain)
    dt_s = fd.DT_MS / 1000.0
    ttp = float(CONFIG["ttp_ms"])
    count = torch.zeros(rows, n)
    first = torch.zeros(rows)
    last = torch.zeros(rows, dtype=torch.long)
    out = []
    for k in range(n_steps):
        a = step0 + k
        since = since + 1
        if prev.any():
            R = R * kout + rec.delta(prev)
        else:
            R = R * kout
        ma, mb = ma * sp._KD, mb * sp._KR
        if arrivals and a in arrivals:
            ma, mb = ma + arrivals[a], mb + arrivals[a]
        inh = ki * inh + (1.0 - ki) * gain * y.sum(dim=1, keepdim=True)
        target = ffi if (ffi is not None and ffi_from <= a and (ffi_until is None or a < ffi_until)) else None
        fpot = ki * fpot + ((1.0 - ki) * target if target is not None else 0.0)
        rise = 1.0 if ttp <= 0 else min(1.0, a * fd.DT_MS / ttp)
        u = R + (ma - mb) * sp.MOSSY_NORM + ext * rise - fpot - inh * scale - w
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
        if a == 0:
            first = fired_now.float().sum(dim=1)
        since = torch.where(fired_now, torch.zeros_like(since), since)
        w = w * ka + ahp * spikes
        y = y * kout + spikes
        if k >= count_from:
            count = count + spikes
        last[fired_now.any(dim=1)] = k + 1
        prev = spikes
        if trace:
            out.append(u.clone())
    final = sp.SpikeState(V=u if n_steps else z, w=w, R=R, ma=ma, mb=mb, fpot=fpot, inh=inh, y=y,
                          since=since, left=left, acc=acc, prev=prev, exc=z,
                          age=torch.zeros_like(since))
    final.spikes, final.theta, final.first = count, theta, first
    res = (final, last, ~(prev > 0).any(dim=1), count >= fd.SPIKES_TO_JOIN)
    return res + (torch.stack(out),) if trace else res


def step(state, ext, rec, fire, n_steps, mossy=None, facilitation=None, ffi=None, ffi_from=1,
         ffi_until=None, step0=0, count_from=0, mossy_single=None):
    """Replaces fd.step_dynamics: a fresh state is a new event (new distances, rising input); a
    carried state (the withdrawal) keeps its event's distances."""
    fresh = not isinstance(state, sp.SpikeState)
    theta = event_thetas(fire.cells.thorny, ext.shape[0]) if fresh else state.theta
    res = simulate(state, ci.inhibited(ext), rec, fire, n_steps, theta=theta,
                   arrivals=sp.mossy_arrivals(mossy, facilitation, mossy_single), ffi=ffi,
                   ffi_from=ffi_from, ffi_until=ffi_until, step0=step0, count_from=count_from)
    if fresh and CTX and CTX[-1]["phase"] == "recall":
        FIRST.append(res[0].first)
    return res


def study_sequence(*a, **k):
    seeds = k.get("seeds", a[9] if len(a) > 9 else None)
    with context(phase="study", seeds=seeds, i=0):
        return _study_sequence(*a, **k)


def fit_rate_rule():
    """The rate rule's single-cell fit (make_cells asks for it), made on the model's own dynamics
    outside every patch (the dated correction to the fourteenth to eighteenth amendments)."""
    return ci.adapted_rule_unpatched(fd.ADAPT, fd.REARM_MS)


@contextlib.contextmanager
def spiking2(ttp_ms=TTP_MS[0], draw="event", athorny=ATHORNY[0], refractory_ms=sp.REFRACTORY_MS,
             ahp_tau_ms=sp.AHP_TAU_MS):
    key = tuple(float(v) for v in fd.ADAPT) + (float(fd.REARM_MS),)
    if key not in fd._ADAPTED_RULES:
        saved = fd.step_dynamics
        fd.step_dynamics = sp._orig_step
        try:
            ci._adapted_rule(fd.ADAPT, fd.REARM_MS)
        finally:
            fd.step_dynamics = saved
    with sp.spiking("vivo", refractory_ms, ahp_tau_ms):
        before = (fd.step_dynamics, fd.cell_thresholds, fd.study_sequence)
        CONFIG.update(ttp_ms=float(ttp_ms), draw=draw, athorny=float(athorny))
        fd.step_dynamics, fd.cell_thresholds, fd.study_sequence = step, cell_thresholds, study_sequence
        try:
            yield
        finally:
            fd.step_dynamics, fd.cell_thresholds, fd.study_sequence = before
            CONFIG.clear()
            CONFIG.update(DEFAULT)
            CTX.clear()
            FIRST.clear()


# ---------------------------------------------------------------- single-cell checks

def network_mossy_mv(n, seed):
    """One mossy connection per cell by the network's weight rule (rc.MossyFibres: uniform in
    [0, 1); dr.mossy_units: scaled so the mean weight is the strength, 9.6 mV)."""
    w = torch.rand(n, 1, generator=torch.Generator().manual_seed(seed))
    return w * (MOSSY_MV / w.mean().item())


def slice_share(n, amp_mv, train, window_ms, n_steps, ref, tau):
    """The seventeenth amendment's slice-end cell (rest -70 mV, 21.0 +- 9.7 mV): the share with a
    spike in the window, given per-cell PSP amplitudes amp_mv (n, 1) times the train's ratios."""
    with sp.spiking("slice", ref, tau):
        fire = sp.population(n, True, "slice")
        arr = {}
        for t_ms, x in train:
            s = fd.steps_of(t_ms)
            arr[s] = arr.get(s, 0.0) + amp_mv * x / sp.MV
        st, _, _, _ = sp.simulate(fd.State(torch.zeros(n, 1)), torch.zeros(n, 1), sp._NoRecurrent(),
                                  fire, n_steps, arrivals=arr, count_from=fd.steps_of(window_ms))
    return (st.spikes[:, 0] >= 1).float().mean().item()


def zucca_share(n, mv, seed=17, thorny=True, ref=sp.REFRACTORY_MS, tau=sp.AHP_TAU_MS, **cfg):
    """The main cell (change 31): one input of mv from rest-at-distance, the share with a spike
    within 50 ms. One event per cell, so per event and per cell give the same draw rule."""
    with spiking2(refractory_ms=ref, ahp_tau_ms=tau, **cfg):
        t = torch.full((n,), bool(thorny))
        theta = distance_mv(t, ("check", seed))[:, None] / sp.MV
        cells = fd.Cells(theta, t[:, None], adapt=None)
        cells.burst_hz = torch.zeros(n, 1)
        st, _, _, _ = simulate(fd.State(torch.zeros(n, 1)), torch.zeros(n, 1), sp._NoRecurrent(),
                               fd.Fire(0.0, cells), fd.steps_of(50), theta=theta,
                               arrivals={0: torch.full((n, 1), mv / sp.MV)})
    return (st.spikes[:, 0] >= 1).float().mean().item()


def cell_checks(n=100_000):
    zucca = {0.18: 1.7, 0.48: 3.6, 0.89: 5.7, 1.69: 18.1}
    chance = 5.2
    train = [(0, 1.0), (20, 2.57), (40, 3.12)]
    out = {"n_cells": n, "distance_mv": DISTANCE_MV, "rows": [], "slice_rows": []}
    for ref in (sp.REFRACTORY_MS, sp.REFRACTORY_RANGE_MS):
        for tau in (sp.AHP_TAU_MS, sp.AHP_TAU_RANGE_MS):
            for inp, amp in (("network weights", network_mossy_mv(n, 23)),
                             ("every cell 9.6 mV", torch.full((n, 1), MOSSY_MV))):
                out["slice_rows"].append({
                    "refractory_ms": ref, "ahp_tau_ms": tau, "input": inp,
                    "one": slice_share(n, amp, train[:1], 0, fd.steps_of(50), ref, tau),
                    "third": slice_share(n, amp, train, 40, fd.steps_of(60), ref, tau)})
            for f in ATHORNY:
                for kind in ("thorny", "athorny"):
                    row = {"refractory_ms": ref, "ahp_tau_ms": tau, "athorny_factor": f, "type": kind}
                    for mv in list(zucca) + [MOSSY_MV]:
                        row["one_{}".format(mv)] = zucca_share(n, mv, thorny=kind == "thorny", ref=ref,
                                                               tau=tau, athorny=f)
                    out["rows"].append(row)
    sl = {(r["refractory_ms"], r["ahp_tau_ms"], r["input"]): r for r in out["slice_rows"]}

    def check1(r):
        return {"one": r["one"], "one_line": [0.04, 0.20], "third": r["third"],
                "third_line": [0.73, 0.91],
                "pass": (0.04 <= r["one"] <= 0.20) and (0.73 <= r["third"] <= 0.91)}

    out["check1_vyleta_slice_end"] = check1(sl[(sp.REFRACTORY_MS, sp.AHP_TAU_MS, "network weights")])
    out["check1_as_seventeenth"] = check1(sl[(sp.REFRACTORY_MS, sp.AHP_TAU_MS, "every cell 9.6 mV")])
    main = [r for r in out["rows"] if r["refractory_ms"] == sp.REFRACTORY_MS
            and r["ahp_tau_ms"] == sp.AHP_TAU_MS and r["athorny_factor"] == ATHORNY[0]
            and r["type"] == "thorny"][0]
    check2 = {"rows": []}
    for mv, rec in zucca.items():
        evoked = max(0.0, rec - chance)
        got = 100.0 * main["one_{}".format(mv)]
        check2["rows"].append({"mv": mv, "recorded_pct": rec, "less_chance_pct": evoked,
                               "model_pct": got, "pass": abs(got - evoked) <= chance})
    check2["pass"] = all(r["pass"] for r in check2["rows"])
    out["check2_zucca_main"] = check2
    out["network_runs"] = True
    return out


def write_cell(out, path_json=CELL_JSON, path_md=CELL_MD):
    Path(path_json).write_text(json.dumps(out, indent=1))
    pct = lambda x: "{:.1f}%".format(100 * x)  # noqa: E731
    yn = lambda b: "yes" if b else "no"  # noqa: E731
    c1, c0, c2 = out["check1_vyleta_slice_end"], out["check1_as_seventeenth"], out["check2_zucca_main"]
    mu, sd = out["distance_mv"]
    lines = ["# E10 nineteenth amendment: single-cell checks of the spiking CA3 cell", "",
             "{:,} model cells per reading; input from rest (or from the in-vivo distance) with "
             "nothing else.".format(out["n_cells"]), "",
             "## Check 1: Vyleta and colleagues 2016 (slices), threshold 21.0 ± 9.7 mV above −70 mV", "",
             "Each cell has one mossy connection. Declared form (change 32): its unitary EPSP drawn "
             "from the network's mossy weight rule, uniform with a mean of 9.6 mV (0 to 19.2 mV). "
             "The seventeenth amendment's form: every cell 9.6 mV. Burst ratios 1, 2.57 and 3.12 at "
             "0, 20 and 40 ms, linear summation.", "",
             "| reading | input | model | recorded | pass line | pass |", "|---|---|---|---|---|---|"]
    for c, name in ((c1, "network weights (declared)"), (c0, "every cell 9.6 mV (seventeenth)")):
        lines.append("| one input | {} | {} | 12% ± 8% | 4% to 20% | {} |".format(
            name, pct(c["one"]), yn(0.04 <= c["one"] <= 0.20)))
        lines.append("| third of three at 50 Hz | {} | {} | 82% ± 9% | 73% to 91% | {} |".format(
            name, pct(c["third"]), yn(0.73 <= c["third"] <= 0.91)))
    lines += ["", "## Check 2: Zucca and colleagues 2017 (in vivo), distance to threshold "
              "{:.2f} ± {:.2f} mV, per event, cut at 0".format(mu, sd), "",
              "The distance was fitted to these four points, so this check tests only the entry into "
              "the cell (the cut at 0 and the mossy PSP), not the cell against independent data.", "",
              "| EPSP | model | recorded | recorded less chance (5.2%) | pass line | pass |",
              "|---|---|---|---|---|---|"]
    for r in c2["rows"]:
        lines.append("| {} mV | {:.1f}% | {}% | {:.1f}% | {:.1f}% to {:.1f}% | {} |".format(
            r["mv"], r["model_pct"], r["recorded_pct"], r["less_chance_pct"],
            max(0.0, r["less_chance_pct"] - 5.2), r["less_chance_pct"] + 5.2, yn(r["pass"])))
    lines += ["", "Check 1 (declared form) {}; check 1 as the seventeenth amendment wrote it {}; check 2 "
              "{}. The network points run whatever the checks show.".format(
                  "passes" if c1["pass"] else "fails", "passes" if c0["pass"] else "fails",
                  "passes" if c2["pass"] else "fails"), "",
              "## Check 1 at every refractory period and AHP decay (no pass lines)", "",
              "| refractory (ms) | AHP decay (ms) | input | one input | third of three |",
              "|---|---|---|---|---|"]
    for r in out["slice_rows"]:
        lines.append("| {} | {} | {} | {} | {} |".format(r["refractory_ms"], r["ahp_tau_ms"], r["input"],
                                                       pct(r["one"]), pct(r["third"])))
    lines += ["", "## The in-vivo cell at every setting (no pass lines)", "",
              "One input of each size, the share with a spike within 50 ms. The time to peak of change "
              "30 does not enter (no perforant input), and with one event per cell the per-event and "
              "per-cell draws are the same rule.", "",
              "| refractory (ms) | AHP decay (ms) | athorny factor | type | 0.18 mV | 0.48 mV | 0.89 mV "
              "| 1.69 mV | 9.6 mV |", "|---|---|---|---|---|---|---|---|---|"]
    for r in out["rows"]:
        lines.append("| {} | {} | {:.2f} | {} | {} | {} | {} | {} | {} |".format(
            r["refractory_ms"], r["ahp_tau_ms"], r["athorny_factor"], r["type"], pct(r["one_0.18"]),
            pct(r["one_0.48"]), pct(r["one_0.89"]), pct(r["one_1.69"]), pct(r["one_9.6"])))
    lines += ["", "Athorny cells receive no mossy input in the network; their rows give the same "
              "inputs to their distances.", ""]
    Path(path_md).write_text("\n".join(lines))


# ---------------------------------------------------------------- network

def recall_list(s, cfg, gains, X, seed, baseline, reset):
    """ci.recall_list with the event context for the distance draws (list seed, cue row), and two
    added readings: (v) the share of cues whose final state with dentate input off equals the one
    with it on at the same gain ("same"), (vi) cells spiking in the first step ("first")."""
    ls = seed * 1000
    pick = torch.arange(0, X.shape[0], 2)[:sw.ITEMS]
    g = torch.Generator().manual_seed(77 + seed)
    test = torch.cat([sw.cue(X[pick], k, g) for k in sw.KEEPS])
    shared = fd.Shared(X, test, ls, cfg, baseline)
    st = fd.Study(shared, ci.NAME, cfg, gains)
    pp = rc.Perforant(X.shape[1], cfg["ca3_units"], st.k, "willshaw", seed=ls,
                      presynaptic=cfg["pp_presynaptic"], normalise=cfg["pp_normalise"],
                      emax=cfg["pp_emax"], connections=shared.C)
    W = torch.zeros(cfg["ca3_units"], X.shape[1])
    W.scatter_(1, st.potentiated["idx"], st.potentiated["pp"])
    learned_pp = W * shared.C.float()
    rec = st.potentiated["rec"] * st.S
    g0 = gains["ca3_recall"][ci.NAME]["gain"]
    n = len(pick)
    rows = {}

    def run(learned, arm, gain):
        gains["ca3_recall"][ci.NAME]["gain"] = gain
        pp.W = learned_pp if learned else torch.zeros_like(learned_pp)
        w = fd.recurrent_weights((rec if learned else torch.zeros_like(rec)).clone(), st.S,
                                 s["naive"], s["rec_ltp"])
        FIRST.clear()
        with context(phase="recall", ls=ls, row=0):
            _, final, after, _ = fd.recall(SimpleNamespace(pp=pp), test, ci.NAME, st, arm, w)
        first = torch.cat(FIRST) if FIRST else torch.zeros(final.shape[0])
        FIRST.clear()
        return final, after, first

    def add(tag, arm, final, after, first, same=None):
        for j, (k, v) in enumerate(ci.read(final, after, st.stored, pick).items()):
            v["first"] = first[j * n:(j + 1) * n].mean().item()
            if same is not None:
                v["same"] = same[j * n:(j + 1) * n].float().mean().item()
            rows["{}|{}|{}".format(tag, arm, k)] = v

    for learned in (True, False):
        tag = "learned" if learned else "none"
        f_on, a_on, first_on = run(learned, "intact", g0)
        add(tag, "intact", f_on, a_on, first_on)
        f_off, a_off, first_off = run(learned, "no_dg", g0)
        add(tag, "no_dg", f_off, a_off, first_off, same=(f_off == f_on).all(dim=1))
        if reset:
            target = f_on[:n].sum(1).mean().item()
            lo, hi = 0.0, g0
            for _ in range(7):
                mid = 0.5 * (lo + hi)
                f, _, _ = run(learned, "no_dg", mid)
                if f[:n].sum(1).mean().item() > target:
                    lo = mid
                else:
                    hi = mid
            gr = 0.5 * (lo + hi)
            f, a, fi = run(learned, "no_dg", gr)
            add(tag, "no_dg_reset", f, a, fi)
            for k in sw.KEEPS:
                rows["{}|no_dg_reset|{}".format(tag, k)]["gain"] = gr
    gains["ca3_recall"][ci.NAME]["gain"] = g0
    del shared, st, pp, rec
    fd.release_memory()
    return rows


def label_of(point):
    ttp, p, share, draw, af = point
    return "ttp {} plateau {} share {} draw {} athorny {}".format(ttp, p, share, draw, af)


def run_point(point, cfg, codes, base, baseline):
    ttp, p, share, draw, af = point
    label = label_of(point)
    t0 = time.time()
    s = ci.settings("built", pl.BASE_F)
    rules = lambda: contextlib.ExitStack()  # noqa: E731

    def installed():
        stack = rules()
        stack.enter_context(pl.plateau_rule(p))
        stack.enter_context(ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION))
        stack.enter_context(spiking2(ttp_ms=ttp, draw=draw, athorny=af))
        return stack

    with installed():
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
    t_study = time.time() - t0
    per = []
    for sd in RECALL_SEEDS:
        with installed():
            per.append(recall_list(s, cfg, gains, studies[sd], sd, baseline, sd in RESET_SEEDS))
    mean = {}
    for k in sorted(set().union(*per)):
        have = [r[k] for r in per if k in r]
        mean[str(k)] = {m: sum(x[m] for x in have) / len(have) for m in have[0]}
        mean[str(k)]["lists"] = len(have)
    return label, {"label": label, "ttp_ms": ttp, "p": p, "share": share, "draw": draw, "athorny": af,
                   "ec_ratio": ec, "ec_similarity": sw.similarity(ec, p_ec), "study": gs, "recall": gr,
                   "distinct": dist, "rows": mean, "per_list": per, "seconds": time.time() - t0,
                   "seconds_gains_and_distinctness": t_study, "commit": sp.commit()}


def run(args):
    torch.set_num_threads(args.threads)
    fit_rate_rule()                 # outside every patch
    cfg = rc.scaled_model(rc.DENOMINATOR)
    base = fd.load_gains(args.gains)
    codes = bh.Codes(bh.encode_split("background"))
    baseline = ca1space.background_reference(str(bh.CACHE))[0]
    out = {"points": {}, "peak_rss_gb": 0.0}
    chosen = [POINTS[int(i)] for i in args.points] if args.points else \
        [pt for j, pt in enumerate(POINTS) if j % args.of == args.part]
    for point in chosen:
        label, r = run_point(point, cfg, codes, base, baseline)
        out["points"][label] = json.loads(json.dumps(r, default=str))
        out["peak_rss_gb"] = rc.peak_rss_gb()
        Path(args.out).write_text(json.dumps(out, indent=1))
        w = r["rows"]
        print("{:52s} sim {:.2f} | gains {:.4g} {:.4g} ({} {}) cells {:.1f} {:.1f} | ratio {:.2f} {} | "
              "DG off reset best {:.0%} 75% {:.0%} own {:.2f} | none {:.0%} | same {:.0%} first {:.1f} | "
              "{:.0f}s".format(
                  label, r["ec_similarity"], r["study"]["gain"], r["recall"]["gain"],
                  r["study"]["reached"], r["recall"]["reached"], r["study"]["cells"],
                  r["recall"]["cells"], r["distinct"]["ratio"],
                  "pass" if r["distinct"]["verdict"]["pass"] else "fail",
                  w["learned|no_dg_reset|1.0"]["best"], w["learned|no_dg_reset|0.75"]["best"],
                  w["learned|no_dg_reset|0.75"]["own"], w["none|no_dg_reset|1.0"]["best"],
                  w["learned|no_dg|1.0"]["same"], w["learned|intact|1.0"]["first"], r["seconds"]),
              flush=True)


def merge(args):
    out = {"points": {}, "peak_rss_gb": 0.0}
    for f in args.merge:
        d = json.loads(Path(f).read_text())
        out["points"].update(d["points"])
        out["peak_rss_gb"] = max(out["peak_rss_gb"] or 0.0, d.get("peak_rss_gb") or 0.0)
    Path(args.out_json).write_text(json.dumps(out, indent=1))

    def pc(r, k, m):
        return "{:.0%}".format(r["rows"][k][m]) if k in r["rows"] and m in r["rows"][k] else "n/a"

    def num(r, k, m, fmt="{:.0f}"):
        return fmt.format(r["rows"][k][m]) if k in r["rows"] and m in r["rows"][k] else "n/a"

    head = ("| time to peak (ms) | plateau share | entorhinal similarity | distance draw | athorny factor "
            "| cells stored (study gain) | gains reached | overlap (first, last) | distinct | DG off, gain "
            "reset: best match, whole | 75% cue | 50% cue | own pattern returned, 75% cue | other "
            "patterns | no learning, best match | DG off, recall gain: best match, whole (cells) | "
            "same cells DG on and off, whole | cells spiking in step 1, DG on | DG on: best match, whole "
            "| 50% cue: learned (none) | active after cue, DG on | seconds |")
    rows = [head, "|" + "---|" * (head.count("|") - 1)]
    for _, r in sorted(out["points"].items(), key=lambda kv: (kv[1]["draw"], kv[1]["athorny"] != 0.4,
                                                              kv[1]["ttp_ms"] == 0, kv[1]["ttp_ms"],
                                                              kv[1]["p"], kv[1]["share"])):
        d = r["distinct"]
        rows.append("| {} | {} | {:.2f} | {} | {} | {:.1f} | {} | {:.2f} ({:.2f}, {:.2f}) | {} | {} | {} | {} "
                    "| {} | {} | {} | {} ({}) | {} | {} | {} | {} ({}) | {} | {:.0f} |".format(
                        "0 (on in full)" if r["ttp_ms"] == 0 else r["ttp_ms"], r["p"],
                        r["ec_similarity"], "per " + r["draw"], r["athorny"], r["study"]["cells"],
                        "yes" if r["study"]["reached"] and r["recall"]["reached"] else "no",
                        d["ratio"], d["first"], d["last"], "pass" if d["verdict"]["pass"] else "fail",
                        pc(r, "learned|no_dg_reset|1.0", "best"),
                        pc(r, "learned|no_dg_reset|0.75", "best"),
                        pc(r, "learned|no_dg_reset|0.5", "best"),
                        pc(r, "learned|no_dg_reset|0.75", "own"),
                        pc(r, "learned|no_dg_reset|0.75", "others"),
                        pc(r, "none|no_dg_reset|1.0", "best"),
                        pc(r, "learned|no_dg|1.0", "best"), num(r, "learned|no_dg|1.0", "cells"),
                        pc(r, "learned|no_dg|1.0", "same"), num(r, "learned|intact|1.0", "first", "{:.1f}"),
                        pc(r, "learned|intact|1.0", "best"),
                        pc(r, "learned|intact|0.5", "best"), pc(r, "none|intact|0.5", "best"),
                        pc(r, "learned|intact|1.0", "active"), r.get("seconds", 0.0)))
    label = ""
    if Path(args.cell_json).exists():
        c = json.loads(Path(args.cell_json).read_text())
        word = lambda b: "passed" if b else "failed"  # noqa: E731
        label = ("Single-cell checks (`results/e10_spiking2_cell.md`): check 1 (Vyleta, slice end, each "
                 "cell one connection from the network's mossy weights) {}; check 1 as the seventeenth "
                 "amendment wrote it (every cell 9.6 mV) {}; check 2 (Zucca, the in-vivo distance, "
                 "fitted to the same points) {}. Every row below was run with these outcomes.".format(
                     word(c["check1_vyleta_slice_end"]["pass"]), word(c["check1_as_seventeenth"]["pass"]),
                     word(c["check2_zucca_main"]["pass"])))
    Path(args.out_md).write_text("\n".join(
        ["# E10 nineteenth amendment: the spiking CA3 cell in the network", "", label, "",
         "Gains on background seeds 0 to 3; stored patterns on list 0 of seeds 80 to 89; recall on "
         "seeds 80 to 84 (64 cues each), with dentate input off and the gain set again on seeds 80 "
         "and 81. Plateau rule, cortical feedforward inhibition (ρ 0.85, × 0.68 at recall) and "
         "dentate input 9.6 mV with the burst ratios as the fifteenth amendment; refractory 4 ms, AHP "
         "decay 84.93 ms. Time to peak 0 is the seventeenth amendment's onset (control for the "
         "inferred cause). Recorded plateau shares bearing on p: 0.05 to 0.09. Chance for the best "
         "match is 1/128. CA3 activity only; no score.", "", *rows, ""]))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--cell", action="store_true", help="the single-cell checks only")
    p.add_argument("--cells", type=int, default=100_000)
    p.add_argument("--part", type=int, default=0)
    p.add_argument("--of", type=int, default=1)
    p.add_argument("--points", nargs="+", default=None, help="indices into POINTS")
    p.add_argument("--threads", type=int, default=2)
    p.add_argument("--gains", default=str(REPO / "results" / "e10_gains.json"))
    p.add_argument("--out", default=str(REPO / "results" / "logs" / "e10_spiking2.json"))
    p.add_argument("--out-json", default=str(OUT_JSON))
    p.add_argument("--out-md", default=str(OUT_MD))
    p.add_argument("--cell-json", default=str(CELL_JSON))
    p.add_argument("--merge", nargs="+", default=None)
    args = p.parse_args(argv)
    if args.cell:
        out = cell_checks(args.cells)
        write_cell(out)
        print(json.dumps({k: out[k] for k in ("check1_vyleta_slice_end", "check1_as_seventeenth",
                                              "check2_zucca_main")}, indent=1))
        return out
    return merge(args) if args.merge else run(args)


if __name__ == "__main__":
    main()
