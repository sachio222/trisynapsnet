"""E30 arithmetic, exact readouts (docs/e30_protocol.md, addition after the probe).

The Gaussian arithmetic in scripts/e30_arithmetic.py linearises P3, a ratio of two
population means. With a shared factor of r 0.13 the other cells' mean moves by about 30%
of itself from trial to trial, so the linearisation fails. This script draws the counts of
E29's cells with the model's own functions (prr.amplitudes, prr.loadings, prr.shared_trial,
prr.readouts) and random responder sets of share s in place of the TE wiring, and computes
each readout's pass rates at the foil anchor, the hippocampus-removed rates and the intact
rates under rule B with E10's answers by lure level.

    python scripts/e30_montecarlo.py      # writes results/e30_montecarlo.json
"""

import importlib.util
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.model import perirhinal_recorded as prr  # noqa: E402

spec = importlib.util.spec_from_file_location("ar", REPO / "scripts" / "e30_arithmetic.py")
AR = importlib.util.module_from_spec(spec)
spec.loader.exec_module(AR)

TRIALS = 2000
SEED = 30


def simulate(f, s, wms, r, k, gen):
    n = prr.N_CELLS
    dec = torch.zeros(n, dtype=torch.bool)
    dec[torch.randperm(n, generator=gen)[:round(f * n)]] = True
    b, A = prr.amplitudes(s)
    lam = prr.loadings(dec, r, k)
    keep = {"foil": 1.0, "repeat": 1 - prr.DECREMENT}
    for t in AR.T_LURES:
        keep["lure{}".format(t)] = 1 - prr.DECREMENT * t
    out = {st: {rd: [] for rd in ("p1", "p2", "p3")} for st in keep}
    for _ in range(TRIALS):
        resp = torch.rand(n, generator=gen) < s
        base = (b + A * resp.double()) * (wms / 200.0)
        for st, m in keep.items():
            mu = torch.where(dec, base * m, base)
            xi = torch.randn(n, generator=gen, dtype=torch.float64)
            z = torch.randn(1, generator=gen, dtype=torch.float64).item()
            gain = 1 + prr.SIGMA_GAIN * torch.randn(1, generator=gen, dtype=torch.float64).item()
            for rd, v in prr.readouts(prr.shared_trial(mu, xi, z, gain, lam), dec).items():
                out[st][rd].append(v)
    return {st: {rd: torch.tensor(v, dtype=torch.float64) for rd, v in d.items()} for st, d in out.items()}


def main():
    h = AR.hippocampus_by_level()
    gen = torch.Generator().manual_seed(SEED)
    res = {"trials": TRIALS, "ends": AR.ENDS, "cells": {}}
    for en, e in AR.ENDS.items():
        for f in AR.DEC_SHARES:
            for wn, wms in AR.WINDOWS.items():
                for s in AR.SHARES_S:
                    sim = simulate(f, s, wms, e["r"][wn], e["k"], gen)
                    for t in AR.T_LURES:
                        key = "{}_f{}_w{}_s{}_T{}".format(en, f, wn, s, t)
                        cell = {}
                        for rd in ("p1", "p2", "p3"):
                            fo, re, lu = sim["foil"][rd], sim["repeat"][rd], sim["lure{}".format(t)][rd]
                            th = torch.quantile(fo, 1 - AR.P_FOIL).item()
                            pr_, pl = (re > th).double().mean().item(), (lu > th).double().mean().item()
                            pf = (fo > th).double().mean().item()
                            lv = [l["old"] + l["new"] * pl for l in h["levels"]]
                            cell[rd] = {
                                "sep_repeat_foil_sd": ((re.mean() - fo.mean()) / fo.std()).item(),
                                "sep_lure_foil_sd": ((lu.mean() - fo.mean()) / fo.std()).item(),
                                "no_hippocampus": {"repeat": pr_, "lure": pl, "foil": pf,
                                                   "lure_minus_foil": pl - pf},
                                "intact": {"rec": h["repeat"]["old"] + h["repeat"]["new"] * pr_
                                           - (h["foil"]["old"] + h["foil"]["new"] * pf),
                                           "old_lure": h["lure"]["old"] + h["lure"]["new"] * pl,
                                           "old_lure_by_level": lv}}
                        res["cells"][key] = cell
                    print(en, f, wn, s, " | ".join("{} z {:.2f} noH {:.2f}/{:.2f} lure {:.3f}".format(
                        rd, c["sep_repeat_foil_sd"], c["no_hippocampus"]["repeat"], c["no_hippocampus"]["lure"],
                        c["intact"]["old_lure"]) for rd, c in res["cells"][key].items()), flush=True)
    (REPO / "results" / "e30_montecarlo.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
