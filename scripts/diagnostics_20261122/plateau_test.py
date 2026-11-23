"""Provisional diagnostic, unscored, on lists already used (gains on background seeds 0 to 3, list 0;
distinctness on the same four lists; recall on seeds 0 and 1). Does a one-shot plateau rule, as
measured in CA3 of running mice (Li, Briguglio, Romani and Magee 2024: a plateau in a cell
potentiates its active inputs within one experience), let CA3 recall? Each stored cell has a plateau
in a drawing with probability p (drawn from the list's seed and the drawing); a plateau cell
potentiates every eligible recurrent and perforant input at once (f = 1); other cells keep
f = 0.0785. The ±2 s window of the rule (which would also link neighbouring drawings) is not
modelled. Cell and inhibition as the fourteenth amendment's point: threshold in use, rho 0.85,
x0.68 at recall, dentate 9.6 mV with burst ratios. Writes JSON.
Usage: plateau_test.py out.json p ..."""
import importlib.util
import json
import sys
import time

import torch

sys.path.insert(0, ".")
from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca1space, ca3space, foundations as fd, recognition as rc  # noqa: E402

spec = importlib.util.spec_from_file_location("ci", "scripts/e10_cortical_inhibition.py")
ci = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ci)
sw = ci.sw
torch.set_num_threads(2)
out = sys.argv[1]
# each argument is p, or p:share (share of each entorhinal code kept in place; 1 = the code in use)
ps = [tuple(float(v) for v in (x.split(":") + ["1.0"])[:2]) for x in sys.argv[2:]]
P = {"p": 0.0}
BASE_F = 0.0785
_potentiate = fd.StudyRecurrent.potentiate
_hits = fd.perforant_hits


def plateau(seed, drawing, k):
    if P["p"] <= 0 or k == 0:
        return torch.zeros(k, dtype=torch.bool)
    g = ca3space.generator("e10 plateau", seed, drawing)
    return torch.rand(k, generator=g) < P["p"]


def potentiate(self, b, on, event=0, f=1.0, seed=None):
    rows, cols = on[:, None], on[None, :]
    t = self.t[b, on]
    conn = self.C[b][rows, cols]
    pl = plateau(seed, event, len(on))
    if f < 1.0:
        conn = conn & ((fd.event_draws(seed, event, "recurrent", (len(on), len(on))) < f)
                       | pl[None, :])
    full = self.w2[t[:, None], t[None, :]] * self.potentiated
    self.W[b, rows, cols] = torch.where(conn, full, self.W[b, rows, cols])


def hits(eligible, pf, seed, drawing):
    base = _hits(eligible, pf, seed, drawing)
    return base | (eligible & plateau(seed, drawing, eligible.shape[0])[:, None])


def potentiated_set(stored, act, conn, idx, s, seed):
    """fd.potentiated_set with the plateau rule (express off, as in the main settings)."""
    f, pf, d = s["event_f"], fd.perforant_fraction(s), stored.shape[0]
    n, deg = idx.shape
    rec_set = torch.zeros(n, n, dtype=torch.bool)
    pp_set = torch.zeros(n, deg, dtype=torch.bool)
    conn = conn & ~torch.eye(n, dtype=torch.bool)
    for i in range(d):
        on = (stored[i] > 0).nonzero().flatten()
        k = len(on)
        if k == 0:
            continue
        pl = plateau(seed, i, k)
        sub = conn[on[:, None], on[None, :]]
        if f < 1.0:
            sub = sub & ((fd.event_draws(seed, i, "recurrent", (k, k)) < f) | pl[None, :])
        active = hits(act[i][idx[on]], pf, seed, i)
        rec_set[on[:, None], on[None, :]] |= sub
        pp_set[on] |= active
    return {"rec": rec_set.float(), "pp": pp_set.float(), "rec_set": rec_set, "pp_set": pp_set}


cfg = rc.scaled_model(rc.DENOMINATOR)
base = fd.load_gains("results/e10_gains.json")
codes = bh.Codes(bh.encode_split("background"))
baseline = ca1space.background_reference(str(bh.CACHE))[0]
res = {}
for p, share in ps:
    t0 = time.time()
    P["p"] = p
    s = ci.settings("built", BASE_F)
    fd.StudyRecurrent.potentiate, fd.perforant_hits = potentiate, hits
    keep_ps = fd.potentiated_set
    fd.potentiated_set = potentiated_set
    try:
        with ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION):
            gin = sw.list_inputs([(sd, sw.study_codes(codes, sd, share)) for sd in range(4)], cfg)
            gs = sw.set_gain(s, cfg, gin, base)
            ci.STATE["phase"] = "recall"
            gr = sw.set_gain(dict(s, ach=None, ach_recall=False), cfg, gin, base)
            ci.STATE["phase"] = "study"
            gains = json.loads(json.dumps(base))
            gains["ca3"][ci.NAME] = {"gain": gs["gain"]}
            gains.setdefault("ca3_recall", {})[ci.NAME] = {"gain": gr["gain"]}
            dist = sw.distinctness(s, cfg, gin, gains, gs["gain"])
        per = []
        for sd in (0, 1):
            with ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION):
                per.append(ci.recall_list(s, cfg, gains, sw.study_codes(codes, sd, share), sd,
                                          baseline, True))
    finally:
        fd.StudyRecurrent.potentiate, fd.perforant_hits = _potentiate, _hits
        fd.potentiated_set = keep_ps
    rows = {k: {m: sum(r[k][m] for r in per) / len(per) for m in per[0][k]} for k in per[0]}
    res["{}:{}".format(p, share)] = {"p": p, "share": share, "study": gs, "recall": gr, "distinct": dist, "rows": rows,
                   "per_list": per, "seconds": time.time() - t0}
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1, default=str)
    w = rows
    print("p {:5.3f} share {} | ratio {:.2f} {} | DG on best 50% cue: learned {:.0%} none {:.0%} | DG off reset:"
          " best {:.0%} 75% {:.0%} 50% {:.0%} own {:.2f} others {:.2f} cells {:.0f} none {:.0%} | "
          "active after, DG on {:.0%} | {:.0f}s".format(
              p, share, dist["ratio"], "pass" if dist["verdict"]["pass"] else "fail",
              w["learned|intact|0.5"]["best"], w["none|intact|0.5"]["best"],
              w["learned|no_dg_reset|1.0"]["best"], w["learned|no_dg_reset|0.75"]["best"],
              w["learned|no_dg_reset|0.5"]["best"], w["learned|no_dg_reset|1.0"]["own"],
              w["learned|no_dg_reset|1.0"]["others"], w["learned|no_dg_reset|1.0"]["cells"],
              w["none|no_dg_reset|1.0"]["best"], w["learned|intact|1.0"]["active"],
              time.time() - t0), flush=True)
