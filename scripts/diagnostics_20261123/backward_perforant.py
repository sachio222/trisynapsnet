"""Arithmetic on the model's own values, no dynamics: the perforant drive per CA3 cell from a whole
cue with no learning, at recall (cortical feedforward inhibition rho 0.85 x 0.68, no encoding-state
factor) and at study (rho 0.85, x 0.645), on list 0 of background seed 90 with the entorhinal share
kept 0.36 (the twentieth amendment's codes). Drive in mV = 0.34 mV x active EC units on a cell's
connected synapses, less rho x its mean over cells. Then the share of thorny (and athorny) cells whose
drive at its full level reaches the in-vivo distance to threshold, 2.87 +- 1.29 mV per event cut at 0
(athorny x 0.40), and the mean drive that would let 2% of thorny cells fire with the drive's own sd.

    python scripts/diagnostics_20261123/backward_perforant.py > results/diagnostics_20261123/backward_perforant.json
"""
import importlib.util
import json
import sys
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
spec = importlib.util.spec_from_file_location("s2", REPO / "scripts" / "e10_spiking2.py")
s2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s2)
fd, ci, sw, bh, rc = s2.fd, s2.ci, s2.sw, s2.bh, s2.rc
from trisynapsnet.model import modules  # noqa: E402

cfg = rc.scaled_model(rc.DENOMINATOR)
codes = bh.Codes(bh.encode_split("background"))
X = sw.study_codes(codes, 90, 0.36)
cue = X[torch.arange(0, X.shape[0], 2)[:sw.ITEMS]]
C = rc.wire_perforant(cfg["ca3_units"], X.shape[1], 90 * 1000)
counts = fd.perforant_counts(C, cue)                          # (cues, n_ca3)
unit_mv = fd.PP_BASE * fd.RECURRENT_EPSP_MV
thorny = fd.thorny_cells(cfg["ca3_units"], fd.SETTINGS["full"]["athorny"], 90 * 1000)
mu, sd = s2.DISTANCE_MV
nd = torch.distributions.Normal(0.0, 1.0)


def p_fire(drive, f):
    """P(distance <= drive) under N(mu f, sd f) cut at 0, per cell and cue, averaged."""
    m, s = mu * f, sd * f
    p0 = nd.cdf(torch.tensor(-m / s))
    p = (nd.cdf((drive.double() - m) / s) - p0).clamp_min(0) / (1 - p0)
    return p.mean().item()


out = {"source": "list 0 of background seed 90, entorhinal share kept 0.36, 64 whole cues",
       "unitary_perforant_epsp_mV": unit_mv, "fan_in": int(C[0].sum().item()),
       "ec_units": int(X.shape[1]), "pp_share": modules.PP_SHARE,
       "active_ec_share_per_cue": (cue > 0).float().mean().item(),
       "active_inputs_per_cell": {"mean": counts.mean().item(), "sd": counts.std().item()},
       "distance_mV": [mu, sd], "phases": {}}
for phase, rho, f_pp in (("recall", ci.RHO_AT_REST * ci.RECALL_REDUCTION, 1.0),
                         ("study", ci.RHO_AT_REST, fd.ACH[fd.ACH_PARTS.index("pp")])):
    raw = counts * unit_mv * f_pp
    net = raw - rho * raw.mean(dim=1, keepdim=True)
    t = net[:, thorny]
    a = net[:, ~thorny]
    row = {"rho": rho, "pp_factor": f_pp,
           "raw_mean_mV": raw.mean().item(), "raw_sd_mV": raw.std().item(),
           "net_mean_mV": net.mean().item(), "net_sd_mV": net.std().item(),
           "net_sd_within_cue_mV": net.std(dim=1).mean().item(),
           "thorny_share_fired_at_full_level": p_fire(t, 1.0),
           "athorny_share_fired_at_full_level": p_fire(a, fd.ATHORNY_THETA),
           "cells_fired_at_full_level": (p_fire(t, 1.0) * thorny.sum().item()
                                         + p_fire(a, fd.ATHORNY_THETA) * (~thorny).sum().item())}
    # mean drive m* (sd kept) at which 2% of thorny cells fire, by bisection on a shift
    lo, hi = -40.0, 0.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if p_fire(t - t.mean() + mid, 1.0) > 0.02:
            hi = mid
        else:
            lo = mid
    row["mean_drive_for_2pct_thorny_with_this_sd_mV"] = 0.5 * (lo + hi)
    out["phases"][phase] = row
json.dump(out, sys.stdout, indent=1)
print()
