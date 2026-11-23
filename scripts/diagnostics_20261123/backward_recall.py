"""Arithmetic on one studied list (list 0 of background seed 0, entorhinal share kept 0.36, E 0.01, the
nineteenth amendment's cell), no recall dynamics: the drive at recall without dentate input onto the
cue's own stored cells against every other cell, from a whole cue and a 75% cue, at rho 0.85 and 2.7
(x 0.68 at recall) and plateau share 0.09 and 0.3. The study runs at the study gain each rho's point
reached (16,384 at 0.85, the twentieth amendment; 0.984 at 2.7, the twenty-first).

Per cell and cue, in mV: perforant drive on unpotentiated synapses (0.34 mV per active connected
input) and its added part on potentiated ones (x (1.567 - 1)); the cortical feedforward inhibition
(rho x 0.68 x the cue's mean perforant drive, the same for every cell); recurrent drive if the cued
stored cells each fire once (all of them for a whole cue, a random 75% for a 75% cue); feedback
inhibition per spike in the circuit (gain x 0.56 mV, pooled, the same for every thorny cell). Then the
separation of the group means and the separation needed for the stored cells to fire at 50% while
the others fire at 2%, at the per-event distance 2.87 +- 1.29 mV (normal approximation, the drive's
own spread added in quadrature).

    python scripts/diagnostics_20261123/backward_recall.py > results/diagnostics_20261123/backward_recall.json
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
Z98 = 2.0537
STUDY_GAIN = {0.85: 16384.0, 2.7: 0.984375}
RECALL_GAIN = {0.85: 16384.0, 2.7: 3.6875}


def stats(x):
    return {"mean": x.mean().item(), "sd": x.std().item()}


out = {"list": "background seed 0, list 0, share kept 0.36, 64 cues", "E": 0.01, "distance_mV": s2.DISTANCE_MV,
       "points": []}
X = sw.study_codes(codes, 0, de.SHARE)
pick = torch.arange(0, X.shape[0], 2)[:sw.ITEMS]
g = torch.Generator().manual_seed(77)
cues = {1.0: X[pick], 0.75: sw.cue(X[pick], 0.75, g)}
for rho in (0.85, 2.7):
    for p in (0.09, 0.3):
        s = ci.settings("built", pl.BASE_F)
        with pl.plateau_rule(p), ci.rules(s, rho, ci.RECALL_REDUCTION), s2.spiking2(**de.CELL), \
                de.dentate_events(0.01):
            gains = json.loads(json.dumps(base))
            gains["ca3"][ci.NAME] = {"gain": STUDY_GAIN[rho]}
            gains.setdefault("ca3_recall", {})[ci.NAME] = {"gain": RECALL_GAIN[rho]}
            shared = fd.Shared(X, X[pick], 0, cfg, baseline)
            st = fd.Study(shared, ci.NAME, cfg, gains)
            sset = fd.SETTINGS[ci.NAME]
            P = st.stored > 0                                     # (drawings, n)
            W = torch.zeros(cfg["ca3_units"], X.shape[1])
            W.scatter_(1, st.potentiated["idx"], st.potentiated["pp"])
            learned_pp = W * shared.C.float()
            Wrec = fd.recurrent_weights((st.potentiated["rec"] * st.S).clone(), st.S, sset["naive"],
                                        sset["rec_ltp"])
            pp_share = st.potentiated["pp_set"].float().mean().item()
            rec_share = (st.potentiated["rec_set"].sum() / (st.S > 0).sum()).item()
            row = {"rho": rho, "plateau": p, "pattern_cells": P[pick].float().sum(1).mean().item(),
                   "recurrent_connected_pair_share": (st.S > 0).float().mean().item(),
                   "recurrent_unpotentiated_units_mean": st.S[st.S > 0].mean().item(),
                   "potentiated_perforant_share": pp_share, "potentiated_recurrent_share": rec_share,
                   "pp_ltp": sset["pp_ltp"], "rec_ltp": sset["rec_ltp"],
                   "feedback_inhibition_per_spike_mV": RECALL_GAIN[rho] * MV, "cues": {}}
            gk = torch.Generator().manual_seed(5)
            for keep, Xc in cues.items():
                act = (Xc > 0).float()
                counts = fd.perforant_counts(shared.C, Xc)
                base_mv = fd.PP_BASE * counts * MV
                add_mv = fd.PP_BASE * (sset["pp_ltp"] - 1.0) * (act @ learned_pp.T) * MV
                total = base_mv + add_mv
                cortical = ci.RECALL_REDUCTION * rho * total.mean(dim=1, keepdim=True)
                own = P[pick].float()
                sub = own * (torch.rand(own.shape, generator=gk) < keep).float()
                rec_mv = (sub @ Wrec) * MV
                net = total - cortical + rec_mv
                mine = own > 0
                others = ~mine
                grp = {}
                for name, m in (("stored", mine), ("others", others)):
                    grp[name] = {"perforant_unpotentiated": stats(base_mv[m]), "perforant_added": stats(add_mv[m]),
                                 "recurrent_from_cued": stats(rec_mv[m]), "net_before_feedback": stats(net[m]),
                                 "perforant_only_net": stats((total - cortical)[m])}
                grp["cortical_feedforward_mV"] = stats(cortical)
                sep = grp["stored"]["net_before_feedback"]["mean"] - grp["others"]["net_before_feedback"]["mean"]
                sig_o = math.hypot(s2.DISTANCE_MV[1], grp["others"]["net_before_feedback"]["sd"])
                grp["separation_mV"] = sep
                psep = grp["stored"]["perforant_only_net"]["mean"] - grp["others"]["perforant_only_net"]["mean"]
                grp["perforant_only_separation_mV"] = psep
                grp["perforant_only_separation_needed_mV_50_vs_2pct"] = Z98 * math.hypot(
                    s2.DISTANCE_MV[1], grp["others"]["perforant_only_net"]["sd"])
                grp["perforant_only_stored_share_firing"] = 0.5 * math.erfc(-(
                    grp["stored"]["perforant_only_net"]["mean"] - s2.DISTANCE_MV[0]) / math.sqrt(2) / math.hypot(
                    s2.DISTANCE_MV[1], grp["stored"]["perforant_only_net"]["sd"]))
                grp["perforant_only_others_share_firing"] = 0.5 * math.erfc(-(
                    grp["others"]["perforant_only_net"]["mean"] - s2.DISTANCE_MV[0]) / math.sqrt(2) / math.hypot(
                    s2.DISTANCE_MV[1], grp["others"]["perforant_only_net"]["sd"]))
                grp["separation_needed_mV_50_vs_2pct"] = Z98 * sig_o
                grp["separation_parts_mV"] = {
                    k: grp["stored"][k]["mean"] - grp["others"][k]["mean"]
                    for k in ("perforant_unpotentiated", "perforant_added", "recurrent_from_cued")}
                row["cues"][str(keep)] = grp
            out["points"].append(row)
            print(json.dumps({k: row[k] for k in ("rho", "plateau", "pattern_cells")}), file=sys.stderr, flush=True)
json.dump(out, sys.stdout, indent=1)
print()
