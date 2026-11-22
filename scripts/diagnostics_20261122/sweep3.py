"""Step 2, read-only, unscored: CA3 states only. At the dentate strengths given as "mv:form", the
recall gain is set without the encoding state (as ca3_recall is), then whole, partial and altered
cues are shown with the dentate input on and off, and with no potentiation (control).
Usage: sweep2.py out.json mv:form [mv:form ...], form "per" or "one". Background seeds 0, 1."""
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
lists = dc.lists_for(range(2), 0, cfg)
codes = bh.Codes(bh.encode_split("background"))
baseline = ca1space.background_reference(str(bh.CACHE))[0]
MODE = {"one": False}
orig = fd.feedforward_inhibition


def ffi(counts, units, spread, thorny=None):
    if not MODE["one"]:
        return orig(counts, units, spread, thorny)
    t = torch.ones(counts.shape[1], dtype=torch.bool) if thorny is None else thorny
    return units * (counts.sum(dim=1, keepdim=True) > 0).float() * t.float()[None, :]


fd.feedforward_inhibition = ffi


def quiet_gain(s):
    fd.SETTINGS["_x"] = s
    parts = dc.sc.study_parts_of("_x", cfg, lists, gains0)
    with contextlib.redirect_stdout(io.StringIO()):
        g, mean, ok, r = fd.calibrate_study_gain(fd.batches_of(parts, 2), s, 68, "x",
                                                 rel_tol=1e-2, start=1.0)
    ratio = sum(fd.overlap_ratio(r[0][0][b].bool()) for b in range(2)) / 2
    del r, parts
    fd.release_memory()
    return g, mean, ok, ratio


def cues(seed):
    lst = bh.build_list(codes.n_characters, rc.HUMAN_LOAD, 1,
                        ca3space.generator("e8 list", "background", rc.HUMAN_LOAD, 1, seed, 0))
    pairs = lst["study"].tolist()
    study = codes.dense([codes.index(c, d) for c, d in pairs])
    pick = list(range(0, 128, 2))
    base = study[pick]
    g = torch.Generator().manual_seed(77 + seed)
    rows, names = [base], ["whole"]
    for keep in (0.75, 0.5, 0.25):
        m = (torch.rand(base.shape, generator=g) < keep) | (base <= 0)
        rows.append(base * m)
        names.append("{:.0%} kept".format(keep))
    rows.append(codes.dense([codes.index(pairs[i][0], (pairs[i][1] + 1) % 20) for i in pick]))
    names.append("same character, other drawer")
    return study, torch.cat(rows), names, torch.tensor(pick)


res = {}
for mv, form, ef, ltp in points:
    t0 = time.time()
    MODE["one"] = form == "one"
    s = fd._main(mossy=fd.units(float(mv)), facilitation=(1.0, 1.0, 1.0), event_f=float(ef), rec_ltp=float(ltp)); last = []
    g_study, c1, ok1, ratio = quiet_gain(s)
    g_rec, c2, ok2, _ = quiet_gain(dict(s, ach=None, ach_recall=False))
    fd.SETTINGS["_x"] = s
    gains = json.loads(json.dumps(gains0))
    gains["ca3"]["_x"] = {"gain": g_study}
    gains.setdefault("ca3_recall", {})["_x"] = {"gain": g_rec}
    assert fd.gain_name("_x") == "_x" and fd.recall_name("_x") == "_x"
    print("=== {} mV {} f {} ltp {} | study gain {:.3f} ({:.1f} cells, ok {}) ratio {:.2f} | recall gain {:.3f} "
          "({:.1f} cells, ok {}) | {:.0f}s".format(mv, form, ef, ltp, g_study, c1, ok1, ratio, g_rec, c2, ok2,
                                                   time.time() - t0), flush=True)
    acc = {}
    for seed in (0,):
        study_codes, test, names, pick = cues(seed)
        shared = fd.Shared(study_codes, test, seed * 1000, cfg, baseline)
        st = fd.Study(shared, "_x", cfg, gains)
        mem = fd.Memory(study_codes, st.stored, shared.C, seed * 1000, baseline, cfg, shared, st.k,
                        scale=st.S, potentiated=st.potentiated)
        P = st.stored
        W = fd.recurrent_weights(mem.ca3.W, mem.S, s["naive"], s["rec_ltp"])
        W0 = fd.recurrent_weights(torch.zeros_like(mem.ca3.W), mem.S, s["naive"], s["rec_ltp"])
        keepW = mem.pp.W.clone()
        for learned in (True, False):
            mem.pp.W = keepW if learned else torch.zeros_like(keepW)
            for arm in ("intact", "no_dg"):
                _, final, after, _ = fd.recall(mem, test, "_x", st, arm, W if learned else W0)
                for j, nm in enumerate(names):
                    f, a = final[j * 64:(j + 1) * 64], after[j * 64:(j + 1) * 64]
                    cov = (f @ P.T) / P.sum(1)[None].clamp_min(1)
                    mine = cov[torch.arange(64), pick]
                    other = (cov.sum(1) - mine) / (P.shape[0] - 1)
                    ov = (f @ P.T) / torch.maximum(f.sum(1)[:, None], P.sum(1)[None]).clamp_min(1)
                    key = ("learned" if learned else "no learning", arm, nm)
                    acc.setdefault(key, []).append((
                        f.sum(1).mean().item(), mine.mean().item(), other.mean().item(),
                        (ov.argmax(1) == pick).float().mean().item(),
                        (a.sum(1) > 0).float().sum().item(), a.sum(1).mean().item()))
        del st, mem, W, W0, shared
        fd.release_memory()
    res["{}:{}:{}:{}".format(mv, form, ef, ltp)] = {"ratio": ratio, "g_study": g_study, "g_rec": g_rec,
                                     "rows": {" | ".join(k): v for k, v in acc.items()}}
    for k, v in acc.items():
        m = [sum(x[i] for x in v) / len(v) for i in range(6)]
        print("{:11s} {:7s} {:29s} cells {:6.1f} own pattern back {:.2f} other patterns {:.2f} own is"
              " best {:.0%} | still active {:.0f}/64 ({:.1f} cells)".format(*k, *m), flush=True)
    print("   {:.0f}s".format(time.time() - t0), flush=True)
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1)
