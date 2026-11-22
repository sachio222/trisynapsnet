"""Round 3, read-only, unscored, study only, the gain set again for each change.
How much sharing in the EC code is needed for the overlap? Background seeds 0-3 list 0."""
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
M = fd._main
ONE = fd.SETTINGS["ko_celltypes"]
MODE = {"pot": None}
orig = fd.StudyRecurrent.potentiate


def potentiate(self, b, on, event=0, f=1.0, seed=None):
    if MODE["pot"] is None:
        return orig(self, b, on, event=event, f=f, seed=seed)
    rows, cols = on[:, None], on[None, :]
    t = self.t[b, on]
    conn = self.C[b][rows, cols]
    if f < 1.0:
        conn = conn & (fd.event_draws(seed, event, "recurrent", (len(on), len(on))) < f)
    conn = conn & (t == 1)[None, :]
    full = self.w2[t[:, None], t[None, :]] * self.potentiated
    self.W[b, rows, cols] = torch.where(conn, full, self.W[b, rows, cols])


fd.StudyRecurrent.potentiate = potentiate


def replace(a, i, drop, pool, g):
    add = pool[torch.randperm(len(pool), generator=g)[:len(drop)]]
    a[i, drop] = False
    a[i, add] = True


def mix(share):
    """Each drawing keeps a random share of its active units; the rest become random units."""
    def edit(p, seed):
        g = torch.Generator().manual_seed(2000 + seed)
        a = p["act"].clone()
        for i in range(a.shape[0]):
            on = a[i].nonzero().flatten()
            on = on[torch.randperm(len(on), generator=g)]
            replace(a, i, on[int(share * len(on)):], (~a[i]).nonzero().flatten(), g)
        p["act"] = a
    return edit


def swap_hubs(p, seed):
    """Units active in over half the list become random other units (count kept)."""
    g = torch.Generator().manual_seed(3000 + seed)
    a = p["act"].clone()
    hub = a.float().mean(0) > 0.5
    for i in range(a.shape[0]):
        drop = (a[i] & hub).nonzero().flatten()
        replace(a, i, drop, (~a[i] & ~hub).nonzero().flatten(), g)
    p["act"] = a


C = {
    "one type, hub units swapped": (ONE, swap_hubs, None),
    "one type, half the code kept": (ONE, mix(0.5), None),
    "one type, 3/4 of the code kept": (ONE, mix(0.75), None),
    "onto thorny only, hub units swapped": (M(), swap_hubs, "post"),
    "onto thorny only, half the code kept": (M(), mix(0.5), "post"),
    "onto thorny only, 3/4 kept": (M(), mix(0.75), "post"),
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
        edit(p, p["seed"])
    ec = fd.overlap_ratio(parts[0]["act"])
    with contextlib.redirect_stdout(io.StringIO()):
        g, mean, ok, r = fd.calibrate_study_gain(fd.batches_of(parts, 4), s, 68, name,
                                                 rel_tol=1e-2, start=1.0)
    P = r[0][0].bool()
    th = torch.stack([p["thorny"] for p in parts])
    rows = [dc.list_stats(P[b]) for b in range(4)]
    m = {k: dc.mean_of(rows, k) for k in ("ratio", "first", "last", "top6")}
    q = [round((P[:, a:a + 32] & th[:, None]).sum().item()
               / max(P[:, a:a + 32].sum().item(), 1), 2) for a in (0, 32, 64, 96)]
    m.update(gain=g, cells=mean, reached=ok, thorny_by_32=q, ec_ratio=ec)
    res[name] = m
    print("{:38s} EC {:.2f} | ratio {:6.2f} first {:5.2f} last {:6.2f} | gain {:.3f} cells {:5.1f}"
          " ok {} | thorny {} | {:.0f}s".format(name, ec, m["ratio"], m["first"], m["last"], g,
                                                mean, ok, q, time.time() - t0), flush=True)
    del r, P, parts
    fd.release_memory()
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1)
