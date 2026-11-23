"""Unscored diagnostic of the seventeenth amendment's cell at the slice end (rest -70 mV, threshold
21.0 +- 9.7 mV): Vyleta's two readings with every cell given the mean unitary mossy EPSP (9.6 mV, as
the seventeenth check did) and with each cell given one connection drawn from the network's mossy
weight rule (rc.MossyFibres: weights uniform in [0, 1) scaled to a mean of 9.6 mV, so 0 to 19.2 mV).
Also the summed third peak with linear summation, and with each increment scaled by the driving
force (reversal 0 mV, the value Baker and colleagues 2011 use; rest -70 mV) at its arrival.

    python scripts/diagnostics_20261123/burst_spread.py > results/diagnostics_20261123/burst_spread.json
"""
import importlib.util
import json
import sys
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
from trisynapsnet.eval import foundations as fd  # noqa: E402

spec = importlib.util.spec_from_file_location("sp", REPO / "scripts" / "e10_spiking.py")
sp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sp)

N = 200_000
TRAIN = [(0, 1.0), (20, 2.57), (40, 3.12)]


def shares(amp):
    out = {}
    with sp.spiking("slice"):
        fire = sp.population(N, True, "slice")
        for name, train, win, steps in (("one", TRAIN[:1], 0, 25), ("third", TRAIN, 40, 30)):
            arr = {}
            for t, x in train:
                s = fd.steps_of(t)
                arr[s] = arr.get(s, 0.0) + amp * x / sp.MV
            st, _, _, _ = sp.simulate(fd.State(torch.zeros(N, 1)), torch.zeros(N, 1),
                                      sp._NoRecurrent(), fire, steps, arrivals=arr,
                                      count_from=fd.steps_of(win))
            out[name] = (st.spikes[:, 0] >= 1).float().mean().item()
    return out


def kernel(t_ms):
    """The mossy PSP (peak 1) t_ms after its arrival."""
    if t_ms < 0:
        return 0.0
    j = t_ms / fd.DT_MS
    return (sp._KD ** j - sp._KR ** j) * sp.MOSSY_NORM


def third_peak(driving_force):
    amps = []
    for k, (t, x) in enumerate(TRAIN):
        v_at = sum(a * kernel(t - t0) for a, (t0, _) in zip(amps, TRAIN))
        a = 9.6 * x * ((70.0 - v_at) / 70.0 if driving_force else 1.0)
        amps.append(a)
    return max(sum(a * kernel(t - t0) for a, (t0, _) in zip(amps, TRAIN))
               for t in [40 + 0.1 * i for i in range(400)])


g = torch.Generator().manual_seed(5)
out = {"n_cells": N, "threshold": "slice end, 21.0 +- 9.7 mV above -70 mV (seventeenth amendment)",
       "fixed_9.6_mV": shares(torch.full((N, 1), 9.6)),
       "network_weight_rule_uniform_0_to_19.2_mV": shares(torch.rand(N, 1, generator=g) * 19.2),
       "third_peak_linear_mV": third_peak(False),
       "third_peak_driving_force_reversal_0mV_mV": third_peak(True),
       "recorded": {"one": "0.12 +- 0.08", "third": "0.82 +- 0.09"}}
json.dump(out, sys.stdout, indent=1)
print()
