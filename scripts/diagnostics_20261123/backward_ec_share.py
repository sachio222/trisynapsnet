"""Arithmetic on one studied list (as backward_recall.py: list 0 of background seed 0, entorhinal
share kept 0.36, E 0.01, the nineteenth amendment's cell, rho 0.85 x 0.68 at recall, plateau share
0.09, study at gain 16,384), no recall dynamics. The share of entorhinal units active in a recall cue
is scaled by k: each active unit of a whole cue is kept with probability k (sw.cue, the same rule as a
partial cue), drawn the same way at every k. For each k: the perforant drive without dentate input
(0.34 mV per active connected input, x 1.567 on potentiated synapses, less rho x 0.68 x the cue's
mean), its mean and sd over cells and cues, the share of thorny cells it fires at full level at the
per-event distance 2.87 +- 1.29 mV (cut at 0), and the separation of the cue's own stored cells from
the others against the separation needed for 50% of stored cells and 2% of others (normal
approximation). Then the k at which 2% of thorny cells fire, by bisection.

    python scripts/diagnostics_20261123/backward_ec_share.py > results/diagnostics_20261123/backward_ec_share.json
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

torch.set_num_threads(2)
s2.fit_rate_rule()
cfg = rc.scaled_model(rc.DENOMINATOR)
base = fd.load_gains(str(REPO / "results" / "e10_gains.json"))
codes = bh.Codes(bh.encode_split("background"))
baseline = ca1space.background_reference(str(bh.CACHE))[0]
MV = fd.RECURRENT_EPSP_MV
MU, SD = s2.DISTANCE_MV
Z98 = 2.0537
nd = torch.distributions.Normal(0.0, 1.0)
P0 = nd.cdf(torch.tensor(-MU / SD)).item()


def p_fire(drive):
    p = (nd.cdf((drive.double() - MU) / SD) - P0).clamp_min(0) / (1 - P0)
    return p.mean().item()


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
    W = torch.zeros(cfg["ca3_units"], X.shape[1])
    W.scatter_(1, st.potentiated["idx"], st.potentiated["pp"])
    learned_pp = W * shared.C.float()
    own = st.stored[pick] > 0
    thorny = st.thorny
rho = ci.RHO_AT_REST * ci.RECALL_REDUCTION
U = torch.rand(X[pick].shape, generator=torch.Generator().manual_seed(11))


def at(k):
    Xc = X[pick] * ((U < k) | (X[pick] <= 0))
    act = (Xc > 0).float()
    total = fd.PP_BASE * MV * (fd.perforant_counts(shared.C, Xc) + (sset["pp_ltp"] - 1.0) * (act @ learned_pp.T))
    net = total - rho * total.mean(dim=1, keepdim=True)
    t = net[:, thorny]
    mine, others = net[own], net[~own & thorny[None, :].expand_as(own)]
    sep = mine.mean().item() - others.mean().item()
    need = Z98 * math.hypot(SD, others.std().item())
    return {"k": k, "active_ec_share": act.mean().item(), "raw_mean_mV": total.mean().item(),
            "raw_sd_mV": total.std().item(), "net_mean_mV": net.mean().item(), "net_sd_mV": net.std().item(),
            "thorny_share_fired": p_fire(t), "stored_share_fired": p_fire(mine),
            "other_thorny_share_fired": p_fire(others), "separation_mV": sep,
            "separation_needed_mV_50_vs_2pct": need}


out = {"setting": "as backward_recall.py, rho 0.85 x 0.68, plateau share 0.09", "rows": []}
for k in (1.0, 0.75, 0.5, 0.35, 0.25, 0.15, 0.1, 0.05):
    out["rows"].append(at(k))
lo, hi = 0.0, 1.0
for _ in range(30):
    mid = 0.5 * (lo + hi)
    if at(mid)["thorny_share_fired"] > 0.02:
        hi = mid
    else:
        lo = mid
out["k_for_2pct_thorny"] = at(0.5 * (lo + hi))
json.dump(out, sys.stdout, indent=1)
print()
