"""Round 4, read-only, unscored, study only, the gain set again for each change. Sensitivity to
two misuses found in the mossy numbers, alone and together; all listed, none chosen by overlap.
 (a) burst facilitation multiplies an EPSP that already includes frequency facilitation:
     base at 1 Hz (0.48 mV) with the burst ratios, or 1.283 mV with no burst ratio;
 (b) the feedforward IPSP is a response of the lit group, not per input: one 3.044 mV response
     per thorny cell whatever the number of inputs. Background seeds 0-3 list 0."""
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
which, total = int(sys.argv[1]), int(sys.argv[2])
cfg = rc.scaled_model(rc.DENOMINATOR)
gains = fd.load_gains("results/e10_gains.json")
lists = dc.lists_for(range(4), 0, cfg)
M = fd._main
FLAT = (1.0, 1.0, 1.0)
BASE = fd.units(fd.ZUCCA_EPSP_MV[1])


def once(p, seed):
    """One group response per thorny cell, independent of the number of active inputs."""
    p["ffi"] = torch.where(p["ffi"] > 0, torch.tensor(fd._mossy(fd.GRANULE_FIELD_HZ)["ffi"]),
                           torch.tensor(0.0))


C = {
    "as built": (M(), None),
    "a1: EPSP 0.48 mV with burst ratios": (M(mossy=BASE), None),
    "a2: EPSP 1.283 mV, no burst ratio": (M(facilitation=FLAT), None),
    "b: one IPSP per event": (M(), once),
    "a1 + b": (M(mossy=BASE), once),
    "a2 + b": (M(facilitation=FLAT), once),
}
for j, (name, (s, edit)) in enumerate(C.items()):
    if j % total != which:
        continue
    t0 = time.time()
    fd.SETTINGS["_x"] = s
    parts = dc.sc.study_parts_of("_x", cfg, lists, gains)
    p0 = parts[0]
    th0 = p0["thorny"]
    pre = p0["ffi"][:, th0].mean().item()
    for p in parts:
        if edit:
            edit(p, p["seed"])
    info = "exc {:.1f}+{:.1f} ffi {:.1f} (built {:.1f}) units per thorny cell".format(
        p0["exc"][:, th0].mean().item(), p0["exc_single"][:, th0].mean().item(),
        p0["ffi"][:, th0].mean().item(), pre)
    with contextlib.redirect_stdout(io.StringIO()):
        g, mean, ok, r = fd.calibrate_study_gain(fd.batches_of(parts, 4), s, 68, name,
                                                 rel_tol=1e-2, start=1.0)
    P = r[0][0].bool()
    th = torch.stack([p["thorny"] for p in parts])
    rows = [dc.list_stats(P[b]) for b in range(4)]
    m = {k: dc.mean_of(rows, k) for k in ("ratio", "first", "last")}
    q = [round((P[:, a:a + 32] & th[:, None]).sum().item()
               / max(P[:, a:a + 32].sum().item(), 1), 2) for a in (0, 32, 64, 96)]
    print("{:36s} ratio {:6.2f} first {:5.2f} last {:6.2f} | gain {:.3f} cells {:5.1f} ok {} | "
          "thorny {} | {} | {:.0f}s".format(name, m["ratio"], m["first"], m["last"], g, mean, ok,
                                            q, info, time.time() - t0), flush=True)
    del r, P, parts
    fd.release_memory()
