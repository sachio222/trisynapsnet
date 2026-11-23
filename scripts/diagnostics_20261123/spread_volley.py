"""Arithmetic on one studied list (as backward_recall.py: list 0 of background seed 0, entorhinal
share kept 0.36, E 0.01, the nineteenth amendment's cell, rho 0.85 x 0.68 at recall, plateau share
0.09, study at gain 16,384), no network dynamics: the perforant drive without dentate input when each
active entorhinal unit of a whole cue fires one spike at a theta phase drawn from a von Mises
distribution (mean resultant length R; R = None puts every spike at the cycle's start, the
all-at-once volley), over a 125 ms cycle. Each spike gives every connected CA3 cell a PSP of 0.34 mV
(x 1.567 on potentiated synapses) whose time course is a difference of exponentials with time to peak
10.48 ms (Baker and colleagues 2011, Table 3, a lower bound) and decay 54.4 ms (the recurrent EPSP's,
Guzman and colleagues 2016; no perforant decay is recorded, so this is declared). The cortical
feedforward inhibition is rho x 0.68 x the mean drive over cells at each moment. No feedback
inhibition and no recurrent input: this is the input before the network responds.

Readings per R: the peak of each cell's net drive over 0 to 200 ms (mean, sd, stored-against-other
separation, share of thorny cells whose peak reaches a per-event distance 2.87 +- 1.29 mV); and, with
one distance drawn per cell and cue, each cell's first time of crossing, the share of the cue's own
stored cells among the first 68 cells to cross (chance: pattern size / 3,400), and the median first
crossing of stored and of other cells.

    python scripts/diagnostics_20261123/spread_volley.py R [R ...]    (use "none" for the volley)
"""
import importlib.util
import json
import math
import sys
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
spec = importlib.util.spec_from_file_location("de", REPO / "scripts" / "e10_dentate_event.py")
de = importlib.util.module_from_spec(spec)
spec.loader.exec_module(de)
s2, fd, ci, pl, sw, bh, rc = de.s2, de.fd, de.ci, de.pl, de.sw, de.bh, de.rc
from trisynapsnet.eval import ca1space  # noqa: E402

torch.set_num_threads(4)
CYCLE, T = 125.0, 200
TTP, DECAY = 10.48, 54.4
MU, SD = s2.DISTANCE_MV
MV = fd.RECURRENT_EPSP_MV


def rise_tau(ttp=TTP, d=DECAY):
    lo, hi = 1e-3, ttp
    for _ in range(100):
        r = 0.5 * (lo + hi)
        tp = r * d / (d - r) * math.log(d / r)
        lo, hi = (r, hi) if tp < ttp else (lo, r)
    return 0.5 * (lo + hi)


TR = rise_tau()
t = torch.arange(T, dtype=torch.float64)
kern = torch.exp(-t / DECAY) - torch.exp(-t / TR)
kern = (kern / kern.max()).float()
# Toeplitz: drive[:, t] = sum_s spikes[:, s] * kern[t - s]
idx = t[:, None] - t[None, :]
TOE = torch.where(idx >= 0, kern[idx.clamp_min(0).long()], torch.zeros(())).float()   # (t, s)


def kappa_of(R):
    """Inverse of A1(kappa) = I1/I0 (Fisher's approximation)."""
    if R < 0.53:
        return 2 * R + R ** 3 + 5 * R ** 5 / 6
    if R < 0.85:
        return -0.4 + 1.39 * R + 0.43 / (1 - R)
    return 1 / (R ** 3 - 4 * R ** 2 + 3 * R)


torch.manual_seed(0)
cfg = rc.scaled_model(rc.DENOMINATOR)
base = fd.load_gains(str(REPO / "results" / "e10_gains.json"))
codes = bh.Codes(bh.encode_split("background"))
baseline = ca1space.background_reference(str(bh.CACHE))[0]
X = sw.study_codes(codes, 0, de.SHARE)
pick = torch.arange(0, X.shape[0], 2)[:sw.ITEMS]
s = ci.settings("built", pl.BASE_F)
with pl.plateau_rule(0.09), ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION), s2.spiking2(**de.CELL), \
        de.dentate_events(0.01):
    gains = json.loads(json.dumps(base))
    gains["ca3"][ci.NAME] = {"gain": 16384.0}
    gains.setdefault("ca3_recall", {})[ci.NAME] = {"gain": 16384.0}
    shared = fd.Shared(X, X[pick], 0, cfg, baseline)
    st = fd.Study(shared, ci.NAME, cfg, gains)
    sset = fd.SETTINGS[ci.NAME]
    Wl = torch.zeros(cfg["ca3_units"], X.shape[1])
    Wl.scatter_(1, st.potentiated["idx"], st.potentiated["pp"])
    Wc = fd.PP_BASE * MV * shared.C.float() * (1.0 + (sset["pp_ltp"] - 1.0) * Wl)   # (n, ec) mV
    own = st.stored[pick] > 0
    thorny = st.thorny
rho = ci.RHO_AT_REST * ci.RECALL_REDUCTION
n = Wc.shape[0]
f_type = torch.where(thorny, torch.tensor(1.0), torch.tensor(float(fd.ATHORNY_THETA)))
nd = torch.distributions.Normal(0.0, 1.0)
P0 = nd.cdf(torch.tensor(-MU / SD)).item()


def run(R):
    g = torch.Generator().manual_seed(21)
    peaks, first = [], []
    for c in range(len(pick)):
        act = (X[pick][c] > 0).nonzero().flatten()
        if R is None:
            times = torch.zeros(len(act))
        else:
            k = kappa_of(R)
            vm = torch.distributions.VonMises(torch.tensor(math.pi), torch.tensor(float(k)))
            ph = vm.sample((len(act),)) % (2 * math.pi)
            times = ph / (2 * math.pi) * CYCLE
        onehot = torch.zeros(len(act), T)
        onehot[torch.arange(len(act)), times.long().clamp_max(T - 1)] = 1.0
        spikes_in = Wc[:, act] @ onehot                          # (n, T) mV arriving per ms bin
        drive = spikes_in @ TOE.T                                # (n, T) summed PSPs
        net = drive - rho * drive.mean(dim=0, keepdim=True)
        peaks.append(net.max(dim=1).values)
        u = torch.rand(n, generator=g).clamp_min(2.0 ** -24).double()
        m, sd = MU * f_type.double(), SD * f_type.double()
        lo = torch.special.ndtr(-m / sd)
        d = (m + sd * torch.special.ndtri(lo + (1 - lo) * u)).float()
        cross = net >= d[:, None]
        ft = torch.where(cross.any(1), cross.float().argmax(1).float(), torch.full((n,), float("inf")))
        first.append(ft)
    peaks, first = torch.stack(peaks), torch.stack(first)                 # (cues, n)
    th = thorny[None, :].expand_as(own)
    mine, other = own, ~own
    p_fire = ((nd.cdf((peaks.double() - MU) / SD) - P0).clamp_min(0) / (1 - P0))
    out = {"R": R, "kappa": None if R is None else kappa_of(R),
           "peak_mV": {"stored_mean": peaks[mine].mean().item(), "stored_sd": peaks[mine].std().item(),
                       "other_mean": peaks[other].mean().item(), "other_sd": peaks[other].std().item()},
           "separation_mV": peaks[mine].mean().item() - peaks[other].mean().item(),
           "separation_needed_mV_50_vs_2pct": 2.0537 * math.hypot(SD, peaks[other].std().item()),
           "thorny_share_reaching_threshold_at_peak": p_fire[th].mean().item(),
           "stored_share": p_fire[mine & th].mean().item(), "other_thorny_share": p_fire[other & th].mean().item()}
    prec, chance = [], []
    jitter = torch.rand(first.shape, generator=g) * 1e-3
    for c in range(first.shape[0]):
        order = torch.argsort(first[c] + jitter[c])[:68]
        ok = torch.isfinite(first[c][order])
        prec.append(own[c][order][ok].float().mean().item() if ok.any() else float("nan"))
        chance.append(own[c].float().mean().item())
    fin = torch.isfinite(first)
    out["first_68_stored_share"] = sum(prec) / len(prec)
    out["chance_stored_share"] = sum(chance) / len(chance)
    out["median_first_crossing_ms"] = {
        "stored": first[mine & fin].median().item() if (mine & fin).any() else None,
        "other": first[other & fin].median().item() if (other & fin).any() else None}
    out["share_crossing_by_ms"] = {str(ms): {"stored": (first[mine] <= ms).float().mean().item(),
                                             "other": (first[other] <= ms).float().mean().item()}
                                   for ms in (2, 4, 6, 10, 20, 40, 80, 125)}
    return out


res = {"setting": "as backward_recall.py; whole cues; one spike per active EC unit per cycle",
       "psp": {"time_to_peak_ms": TTP, "decay_ms": DECAY, "rise_tau_ms": TR}, "pattern_cells": own.float().sum(1).mean().item(),
       "rows": []}
for a in sys.argv[1:]:
    R = None if a == "none" else float(a)
    row = run(R)
    res["rows"].append(row)
    print(json.dumps({k: row[k] for k in ("R", "separation_mV", "separation_needed_mV_50_vs_2pct",
                                          "thorny_share_reaching_threshold_at_peak", "first_68_stored_share",
                                          "chance_stored_share", "median_first_crossing_ms")}),
          file=sys.stderr, flush=True)
json.dump(res, sys.stdout, indent=1)
print()
