"""Read-only, unscored, CA3 states only: is recall limited by the shared EC code? Each drawing's
code has its units permuted on its own (independent codes, same size and values), at study, in DG
and in the cue. Usage: sweep4.py out.json mv:f:mix ...; mix = share of units kept in place
(0 = independent codes, 1 = the vision network's code). One group inhibition. Seed 0 list 0."""
import contextlib
import importlib.util
import io
import json
import sys
import time

import torch

sys.path.insert(0, ".")
from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca1space, ca3space, foundations as fd, recognition as rc  # noqa: E402

spec = importlib.util.spec_from_file_location("dc", "scripts/e10_distinctness.py")
dc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc)
torch.set_num_threads(2)
out, points = sys.argv[1], [p.split(":") for p in sys.argv[2:]]
cfg = rc.scaled_model(rc.DENOMINATOR)
gains0 = fd.load_gains("results/e10_gains.json")
codes = bh.Codes(bh.encode_split("background"))
baseline = ca1space.background_reference(str(bh.CACHE))[0]


def ffi(counts, units, spread, thorny=None):
    t = torch.ones(counts.shape[1], dtype=torch.bool) if thorny is None else thorny
    return units * (counts.sum(dim=1, keepdim=True) > 0).float() * t.float()[None, :]


fd.feedforward_inhibition = ffi


def build(seed):
    lst = bh.build_list(codes.n_characters, rc.HUMAN_LOAD, 1,
                        ca3space.generator("e8 list", "background", rc.HUMAN_LOAD, 1, seed, 0))
    return codes.dense([codes.index(c, d) for c, d in lst["study"].tolist()])


def scramble(X, share, seed):
    """Permutes the values of a random (1 - share) of each drawing's units among themselves."""
    g = torch.Generator().manual_seed(4000 + seed)
    Y = X.clone()
    for i in range(X.shape[0]):
        pos = torch.randperm(X.shape[1], generator=g)[int(share * X.shape[1]):]
        Y[i, pos] = X[i, pos[torch.randperm(len(pos), generator=g)]]
    return Y


def lists_of(studies):
    r = []
    for seed, X in studies:
        dg = rc.StreamDG(X.shape[1], cfg["dg_units"], cfg["dg_k"], cfg["dg_gamma"],
                         cfg["dg_knockout"], seed=seed * 1000)
        r.append({"seed": seed * 1000, "drive": dg.drive(X), "act": X.float().cpu() > 0,
                  "idx": fd.perforant_inputs_of(rc.wire_perforant(cfg["ca3_units"], X.shape[1],
                                                                  seed * 1000))})
    return r


def gain_of(s, lists):
    fd.SETTINGS["_x"] = s
    parts = dc.sc.study_parts_of("_x", cfg, lists, gains0)
    with contextlib.redirect_stdout(io.StringIO()):
        g, mean, ok, r = fd.calibrate_study_gain(fd.batches_of(parts, len(lists)), s, 68, "x",
                                                 rel_tol=1e-2, start=1.0)
    P = r[0][0].bool()
    n = len(lists)
    stats = [dc.list_stats(P[b]) for b in range(n)]
    m = {k: dc.mean_of(stats, k) for k in ("ratio", "first", "last")}
    del r, parts
    fd.release_memory()
    return g, mean, ok, m


res = {}
for mv, f, mix in points:
    t0 = time.time()
    s = fd._main(mossy=fd.units(float(mv)), facilitation=(1.0, 1.0, 1.0), event_f=float(f))
    studies = [(sd, scramble(build(sd), float(mix), sd)) for sd in (0, 1)]
    lists = lists_of(studies)
    ec = fd.overlap_ratio(lists[0]["act"])
    g_study, c1, ok1, m = gain_of(s, lists)
    g_rec, c2, ok2, _ = gain_of(dict(s, ach=None, ach_recall=False), lists)
    fd.SETTINGS["_x"] = s
    gains = json.loads(json.dumps(gains0))
    gains["ca3"]["_x"] = {"gain": g_study}
    gains.setdefault("ca3_recall", {})["_x"] = {"gain": g_rec}
    print("=== {} mV f {} mix {} | EC ratio {:.2f} | stored ratio {:.2f} first {:.2f} last {:.2f} | "
          "study {:.1f} cells ok {} recall {:.1f} cells ok {} | {:.0f}s".format(
              mv, f, mix, ec, m["ratio"], m["first"], m["last"], c1, ok1, c2, ok2,
              time.time() - t0), flush=True)
    X = studies[0][1]
    pick = torch.arange(0, 128, 2)
    g = torch.Generator().manual_seed(77)
    rows, names = [X[pick]], ["whole"]
    for keep in (0.75, 0.5):
        rows.append(X[pick] * ((torch.rand(X[pick].shape, generator=g) < keep) | (X[pick] <= 0)))
        names.append("{:.0%} kept".format(keep))
    test = torch.cat(rows)
    shared = fd.Shared(X, test, 0, cfg, baseline)
    st = fd.Study(shared, "_x", cfg, gains)
    mem = fd.Memory(X, st.stored, shared.C, 0, baseline, cfg, shared, st.k, scale=st.S,
                    potentiated=st.potentiated)
    P = st.stored
    W = fd.recurrent_weights(mem.ca3.W, mem.S, s["naive"], s["rec_ltp"])
    W0 = fd.recurrent_weights(torch.zeros_like(mem.ca3.W), mem.S, s["naive"], s["rec_ltp"])
    keepW = mem.pp.W.clone()
    rr = {}
    for learned in (True, False):
        mem.pp.W = keepW if learned else torch.zeros_like(keepW)
        for arm in ("intact", "no_dg"):
            _, final, after, _ = fd.recall(mem, test, "_x", st, arm, W if learned else W0)
            for j, nm in enumerate(names):
                ff, a = final[j * 64:(j + 1) * 64], after[j * 64:(j + 1) * 64]
                cov = (ff @ P.T) / P.sum(1)[None].clamp_min(1)
                mine = cov[torch.arange(64), pick]
                ov = (ff @ P.T) / torch.maximum(ff.sum(1)[:, None], P.sum(1)[None]).clamp_min(1)
                v = (ff.sum(1).mean().item(), mine.mean().item(),
                     ((cov.sum(1) - mine) / 127).mean().item(),
                     (ov.argmax(1) == pick).float().mean().item(), int((a.sum(1) > 0).sum()))
                key = "{} {} {}".format("learned" if learned else "no-learning", arm, nm)
                rr[key] = v
                print("{:32s} cells {:6.1f} own {:.2f} others {:.2f} best {:.0%} active {}".format(
                    key, *v), flush=True)
    res[":".join((mv, f, mix))] = {"ec": ec, "m": m, "rows": rr}
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1)
    del st, mem, W, W0, shared
    fd.release_memory()
