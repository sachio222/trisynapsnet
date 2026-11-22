"""Read-only, unscored, study only, gain set again: does the threshold conversion (3.3 inputs at
50 Hz = 8.98 units, slice 19.86) change distinctness? Background seeds 0-3, list 0. Two forms:
the model as built (`full`), and the sweep's form (no burst ratio, one inhibitory response)."""
import contextlib
import importlib.util
import io
import sys
import time

import torch

sys.path.insert(0, ".")
from trisynapsnet.eval import foundations as fd, recognition as rc  # noqa: E402

spec = importlib.util.spec_from_file_location("dc", "scripts/e10_distinctness.py")
dc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc)
torch.set_num_threads(2)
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
FLAT = (1.0, 1.0, 1.0)
T = 3.3 * 50 * fd.OUTPUT_WINDOW_MS / 1000
runs = [("full, threshold 3.3 (in use)", fd._main(), False)]
for th in (T, 7.3 / 3.3 * T):
    runs.append(("full, threshold {:.1f}".format(th), fd._main(theta=th), False))
for mv in (1.28, 4.29, 9.6):
    for th in (3.3, T):
        runs.append(("sweep form {:.2f} mV, threshold {:.1f}".format(mv, th),
                     fd._main(mossy=fd.units(mv), facilitation=FLAT, theta=th), True))
for name, s, one in runs:
    t0 = time.time()
    MODE["one"] = one
    fd.SETTINGS["_x"] = s
    parts = dc.sc.study_parts_of("_x", cfg, lists, gains)
    with contextlib.redirect_stdout(io.StringIO()):
        g, mean, ok, r = fd.calibrate_study_gain(fd.batches_of(parts, 4), s, 68, "x",
                                                 rel_tol=1e-2, start=1.0)
    P = r[0][0].bool()
    th_ = torch.stack([p["thorny"] for p in parts])
    rows = [dc.list_stats(P[b]) for b in range(4)]
    m = {k: dc.mean_of(rows, k) for k in ("ratio", "first", "last", "top6")}
    v = dc.verdict(m["ratio"], m["first"], m["last"])
    print("{:42s} ratio {:6.2f} first {:5.2f} last {:6.2f} top6 {:.2f} | gain {:.3f} cells {:5.1f} "
          "ok {} thorny {:.2f} | {} | {:.0f}s".format(
              name, m["ratio"], m["first"], m["last"], m["top6"], g, mean, ok,
              (P & th_[:, None]).sum().item() / max(P.sum().item(), 1),
              "PASS" if v["pass"] else "fail", time.time() - t0), flush=True)
    del r, P, parts
    fd.release_memory()
