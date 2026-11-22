"""Step 1, read-only, unscored, study only, gain set again at each point. Dentate strength per
active input 1.28 to 9.6 mV (log steps), no burst ratio (build-up counted once), feedforward
inhibition as built (per input) or one group response. Background seeds 0-3 list 0."""
import contextlib
import importlib.util
import io
import json
import sys
import time

import torch

sys.path.insert(0, ".")
from trisynapsnet.eval import foundations as fd, recognition as rc  # noqa: E402

spec = importlib.util.spec_from_file_location("dc", "scripts/e10_distinctness.py")
dc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc)
torch.set_num_threads(2)
which, total, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
cfg = rc.scaled_model(rc.DENOMINATOR)
gains = fd.load_gains("results/e10_gains.json")
lists = dc.lists_for(range(4), 0, cfg)
MODE = {"one": False}
orig = fd.feedforward_inhibition


def ffi(counts, units, spread, thorny=None):
    if not MODE["one"]:
        return orig(counts, units, spread, thorny)
    t = torch.ones(counts.shape[1], dtype=torch.bool) if thorny is None else thorny
    return units * (counts.sum(dim=1, keepdim=True) > 0).float() * t.float()[None, :]


fd.feedforward_inhibition = ffi
MV = [1.28, 1.92, 2.87, 4.29, 6.42, 9.6]
points = [(mv, one) for one in (False, True) for mv in MV]
res = {}
for j, (mv, one) in enumerate(points):
    if j % total != which:
        continue
    t0 = time.time()
    MODE["one"] = one
    s = fd._main(mossy=fd.units(mv), facilitation=(1.0, 1.0, 1.0))
    fd.SETTINGS["_x"] = s
    parts = dc.sc.study_parts_of("_x", cfg, lists, gains)
    with contextlib.redirect_stdout(io.StringIO()):
        g, mean, ok, r = fd.calibrate_study_gain(fd.batches_of(parts, 4), s, 68, "x",
                                                 rel_tol=1e-2, start=1.0)
    P = r[0][0].bool()
    th = torch.stack([p["thorny"] for p in parts])
    rows = [dc.list_stats(P[b]) for b in range(4)]
    m = {k: dc.mean_of(rows, k) for k in ("ratio", "first", "last", "top6")}
    m.update(mv=mv, one=one, gain=g, cells=mean, ok=ok,
             thorny=(P & th[:, None]).sum().item() / max(P.sum().item(), 1),
             passed=m["ratio"] <= 5.8 and m["last"] <= 2 * m["first"])
    res["{}_{}".format(mv, one)] = m
    print("{:4.2f} mV ffi {:8s} ratio {:6.2f} first {:5.2f} last {:6.2f} top6 {:.2f} | gain {:.3f} "
          "cells {:5.1f} ok {} thorny {:.2f} | {} | {:.0f}s".format(
              mv, "one" if one else "per input", m["ratio"], m["first"], m["last"], m["top6"], g,
              mean, ok, m["thorny"], "PASS" if m["passed"] else "fail", time.time() - t0),
          flush=True)
    del r, P, parts
    fd.release_memory()
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1)
