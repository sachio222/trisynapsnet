"""Round 2, read-only, unscored, study only, the gain set again for each change.
Which part of recurrent potentiation drives the overlap? Background seeds 0-3 list 0."""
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
ONE = fd.SETTINGS["ko_celltypes"]
MODE = {"pot": None}
orig = fd.StudyRecurrent.potentiate


def potentiate(self, b, on, event=0, f=1.0, seed=None):
    """The model's rule with the eligible pairs restricted by MODE["pot"]."""
    if MODE["pot"] is None:
        return orig(self, b, on, event=event, f=f, seed=seed)
    rows, cols = on[:, None], on[None, :]
    t = self.t[b, on]
    conn = self.C[b][rows, cols]
    if f < 1.0:
        conn = conn & (fd.event_draws(seed, event, "recurrent", (len(on), len(on))) < f)
    post, pre = (t == 1)[None, :], (t == 1)[:, None]
    conn = conn & {"post": post, "both": post & pre, "notAA": post | pre}[MODE["pot"]]
    full = self.w2[t[:, None], t[None, :]] * self.potentiated
    self.W[b, rows, cols] = torch.where(conn, full, self.W[b, rows, cols])


fd.StudyRecurrent.potentiate = potentiate


def permute_ec(p, seed):
    g = torch.Generator().manual_seed(1000 + seed)
    a = p["act"].clone()
    for i in range(a.shape[0]):
        a[i] = a[i][torch.randperm(a.shape[1], generator=g)]
    p["act"] = a


C = {
    "patched, no restriction": (M(), None, None),
    "recurrent potentiation onto thorny only": (M(), None, "post"),
    "recurrent potentiation thorny pairs only": (M(), None, "both"),
    "no athorny-athorny potentiation": (M(), None, "notAA"),
    "onto thorny only, EC independent": (M(), permute_ec, "post"),
    "onto thorny only, pp0": (M(pp_f=0.0), None, "post"),
    "one type, recurrent potentiation only": (dict(ONE, pp_f=0.0), None, None),
    "one type, perforant potentiation only": (dict(ONE, rec_ltp=1.0), None, None),
    "one type, recurrent only, EC independent": (dict(ONE, pp_f=0.0), permute_ec, None),
    "recurrent LTP 1.55 (low end)": (M(rec_ltp=1.55), None, None),
    "recurrent factor 0.2 at study": (M(ach=A(rec=0.2)), None, None),
    "onto thorny only, recurrent factor 0.2": (M(ach=A(rec=0.2)), None, "post"),
    "onto thorny only, no threshold spread": (M(theta_spread=None), None, "post"),
    "onto thorny only, n2": (M(event_f=fd.event_fraction(2)), None, "post"),
    "n2": (M(event_f=fd.event_fraction(2)), None, None),
    "mossy factor 1.0 (no ACh change)": (fd.SETTINGS["ach_mossy1"], None, None),
    "mossy factor 1.7 (range)": (fd.SETTINGS["ach_mossy1.7"], None, None),
    "mossy x3, pp0": (M(ach=A(mossy=3 * 0.756), pp_f=0.0), None, None),
    "mossy x3, EC independent": (M(ach=A(mossy=3 * 0.756)), permute_ec, None),
    "facilitation high (range)": (fd.SETTINGS["facil_high"], None, None),
    "mossy 10 Hz, no athorny-athorny pot.": (fd.SETTINGS["mossy3.02"], None, "notAA"),
}
res = {}
for j, (name, (s, edit, pot)) in enumerate(C.items()):
    if j % total != which:
        continue
    t0 = time.time()
    MODE["pot"] = pot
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
    print("{:42s} ratio {:6.2f} first {:5.2f} last {:6.2f} top6 {:.2f} | gain {:.3f} cells {:5.1f}"
          " ok {} | thorny {} size {} | lists {} | {:.0f}s".format(
              name, m["ratio"], m["first"], m["last"], m["top6"], g, mean, ok, q, sz,
              m["ratios"], m["sec"]), flush=True)
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1)
