"""Read-only, unscored, study only: one change at a time, the study gain set again for
each change (mean 68 stored cells over the same four lists), background seeds 0-3 list 0."""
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
M, A = fd._main, fd._ach


def permute_ec(p, seed):  # independent code per drawing, same number of active units
    g = torch.Generator().manual_seed(1000 + seed)
    a = p["act"].clone()
    for i in range(a.shape[0]):
        a[i] = a[i][torch.randperm(a.shape[1], generator=g)]
    p["act"] = a


def drop_hubs(p, seed, cut=0.5):  # EC units active in more than half of the drawings
    a = p["act"].clone()
    a[:, a.float().mean(0) > cut] = False
    p["act"] = a


NOPOT = dict(rec_ltp=1.0, pp_ltp=1.0)
ONE = fd.SETTINGS["ko_celltypes"]
C = {
    "full": (M(), None),
    "no potentiation": (M(**NOPOT), None),
    "perforant potentiation only": (M(rec_ltp=1.0), None),
    "recurrent potentiation only (pp0)": (M(pp_f=0.0), None),
    "EC codes independent": (M(), permute_ec),
    "EC independent, no potentiation": (M(**NOPOT), permute_ec),
    "EC independent, pp0": (M(pp_f=0.0), permute_ec),
    "EC hub units dropped": (M(), drop_hubs),
    "no threshold spread": (M(theta_spread=None), None),
    "no threshold spread, no potentiation": (M(theta_spread=None, **NOPOT), None),
    "one cell type": (ONE, None),
    "one cell type, EC independent": (ONE, permute_ec),
    "one cell type, no threshold spread": (dict(ONE, theta_spread=None), None),
    "one cell type, no potentiation": (dict(ONE, **NOPOT), None),
    "no recurrent input at study": (M(ach=A(rec=0.0)), None),
    "no perforant input at study": (M(ach=A(pp=0.0)), None),
    "mossy at 10 Hz": (fd.SETTINGS["mossy3.02"], None),
    "mossy x3": (M(ach=A(mossy=3 * 0.756)), None),
    "athorny inhibition x2": (M(athorny_inhibition=2 * fd.ATHORNY_INHIBITION), None),
    "no athorny burst": (M(burst=False), None),
    "mossy inhibition local": (fd.SETTINGS["localffi"], None),
    "no mossy feedforward inhibition": (M(ffi=None, spread=None), None),
}
res = {}
if which == 0:
    for x in lists[:1]:
        print("INPUT EC ratio", round(fd.overlap_ratio(x["act"]), 2), "in-degree",
              x["idx"].shape[1], flush=True)
        D, _ = fd.dg_responses(fd.SETTINGS["full"], x["drive"].float(),
                               x["drive"][:1].float(), gains, cfg)
        print("INPUT DG ratio", round(fd.overlap_ratio(D > 0), 2), "cells",
              (D > 0).sum(1).float().mean().item(), flush=True)
for j, (name, (s, edit)) in enumerate(C.items()):
    if j % total != which:
        continue
    t0 = time.time()
    fd.SETTINGS["_x"] = s
    parts = dc.sc.study_parts_of("_x", cfg, lists, gains)
    for p in parts:
        if edit:
            edit(p, p["seed"])
    with contextlib.redirect_stdout(io.StringIO()):
        g, mean, ok, r = fd.calibrate_study_gain(fd.batches_of(parts, 4), s, 68, name,
                                                 rel_tol=1e-2, start=1.0)
    P = r[0][0].bool()
    th = torch.stack([p["thorny"] for p in parts])
    rows = [dc.list_stats(P[b]) for b in range(4)]
    m = {k: dc.mean_of(rows, k) for k in ("ratio", "first", "last", "top6", "cells_sd")}
    Q = (0, 32, 64, 96)
    q = [round((P[:, a:a + 32] & th[:, None]).sum().item()
               / max(P[:, a:a + 32].sum().item(), 1), 2) for a in Q]
    sz = [round(P[:, a:a + 32].sum(2).float().mean().item(), 1) for a in Q]
    m.update(gain=g, cells=mean, reached=ok, thorny_by_32=q, size_by_32=sz,
             ratios=[round(x["ratio"], 2) for x in rows], sec=time.time() - t0)
    res[name] = m
    del r, P, parts
    fd.release_memory()
    print("{:38s} ratio {:6.2f} first {:5.2f} last {:6.2f} top6 {:.2f} | gain {:.3f} cells {:5.1f}"
          " ok {} | thorny {} size {} | lists {} | {:.0f}s".format(
              name, m["ratio"], m["first"], m["last"], m["top6"], g, mean, ok, q, sz,
              m["ratios"], m["sec"]), flush=True)
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1)
