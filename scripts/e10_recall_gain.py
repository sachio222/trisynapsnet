"""E10 twenty-second amendment, the method fix: the recall gain set on the recall circuit. Each gain
list is studied at the study gain; its own learned network (potentiated recurrent and perforant
synapses) then recalls the whole cues of its studied drawings with dentate input on, and the recall
gain is the one at which the mean recall state over the gain lists holds the target (68 cells). The
search is the study gain's (doubling from a start, then bisection; activity falls as the gain rises).

Used by the twenty-second amendment's points; by its stop rule (the probe in
results/diagnostics_20261123/learned_recall_probe_*.txt) no point runs, so this module is only tested.
"""

import json
from types import SimpleNamespace

import torch

from trisynapsnet.eval import foundations as fd
from trisynapsnet.eval import recognition as rc


def bisect_gain(mean_at, target, start=1.0, rel_tol=1e-2, cap=1e4):
    """The gain at which mean_at(gain), falling with the gain, comes closest to target: (gain, mean,
    reached within one cell). Doubles from start; a target no gain up to cap reaches is reported."""
    vals = {}

    def m(g):
        if g not in vals:
            vals[g] = mean_at(g)
        return vals[g]

    lo, hi = 0.0, start
    while m(hi) > target:
        lo, hi = hi, hi * 2.0
        if hi > cap:
            return hi, m(hi), False
    while hi - lo > rel_tol * hi:
        mid = 0.5 * (lo + hi)
        if m(mid) > target:
            lo = mid
        else:
            hi = mid
    best = min((lo, hi), key=lambda g: abs(m(g) - target)) if lo > 0 else hi
    return best, m(best), abs(m(best) - target) <= 1.0


def learned_recall_circuit(X, seed, cfg, gains, name, baseline, items=64):
    """One gain list's learned recall circuit: (study, perforant memory, recurrent weights, whole cues
    of every second studied drawing)."""
    s = fd.SETTINGS[name]
    ls = seed * 1000
    pick = torch.arange(0, X.shape[0], 2)[:items]
    shared = fd.Shared(X, X[pick], ls, cfg, baseline)
    st = fd.Study(shared, name, cfg, gains)
    pp = rc.Perforant(X.shape[1], cfg["ca3_units"], st.k, "willshaw", seed=ls,
                      presynaptic=cfg["pp_presynaptic"], normalise=cfg["pp_normalise"],
                      emax=cfg["pp_emax"], connections=shared.C)
    W = torch.zeros(cfg["ca3_units"], X.shape[1])
    W.scatter_(1, st.potentiated["idx"], st.potentiated["pp"])
    pp.W = W * shared.C.float()
    w = fd.recurrent_weights((st.potentiated["rec"] * st.S).clone(), st.S, s["naive"], s["rec_ltp"])
    return st, pp, w, X[pick], ls


def set_recall_gain(studies, cfg, gains, name, baseline, target, context, start=1.0, rel_tol=1e-2):
    """The recall gain on the learned recall circuits of the gain lists: studies {seed: codes}; context
    a callable giving the event context for a list seed (the spiking cell's draws). Returns
    {"gain", "cells", "reached"}."""
    gains = json.loads(json.dumps(gains))
    gains.setdefault("ca3_recall", {})[name] = {"gain": start}
    circuits = [learned_recall_circuit(X, sd, cfg, gains, name, baseline) for sd, X in studies.items()]

    def mean_at(g):
        gains["ca3_recall"][name]["gain"] = g
        cells = []
        for st, pp, w, cues, ls in circuits:
            st.gains = gains
            with context(ls):
                _, final, _, _ = fd.recall(SimpleNamespace(pp=pp), cues, name, st, "intact", w)
            cells.append(final.sum(1).float())
        return torch.cat(cells).mean().item()

    g, cells, ok = bisect_gain(mean_at, target, start=start, rel_tol=rel_tol)
    return {"gain": g, "cells": cells, "reached": ok}
