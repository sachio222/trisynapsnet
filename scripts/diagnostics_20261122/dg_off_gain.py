"""Diagnostic, unscored, background seeds 0 (recall) and 0, 1 (gains). With dentate input removed at
recall, the inhibition is set again so that as many CA3 cells fire as with it (68 on average), as
in rats whose dentate granule cells were destroyed (Lee and Lee 2020: mean and peak firing rates
and burst index of CA3 units not different from controls). Does the cue then bring back its own
stored pattern? Writes JSON.
Usage: dg_off_gain.py out.json label:mV:threshold_mV:f:share[:burst] ..."""
import importlib.util
import json
import sys
import time

import torch

sys.path.insert(0, ".")
from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca1space, foundations as fd, recognition as rc  # noqa: E402

spec = importlib.util.spec_from_file_location("sw", "scripts/e10_sweep.py")
sw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sw)
torch.set_num_threads(2)
out, points = sys.argv[1], [p.split(":") for p in sys.argv[2:]]
cfg = rc.scaled_model(rc.DENOMINATOR)
base = fd.load_gains("results/e10_gains.json")
codes = bh.Codes(bh.encode_split("background"))
baseline = ca1space.background_reference(str(bh.CACHE))[0]
TARGET = 68
res = {}


def settings(mv, th, f, burst):
    facil = fd.FACILITATION if burst else (1.0, 1.0, 1.0)
    return fd._main(mossy=fd.units(float(mv)), facilitation=facil, event_f=float(f),
                    theta=fd.THETA_IN_VIVO if th == "built" else float(th) / fd.RECURRENT_EPSP_MV)


for p in points:
    label, mv, th, f, share = p[:5]
    burst = len(p) > 5
    t0 = time.time()
    s = settings(mv, th, f, burst)
    studies = [(sd, sw.study_codes(codes, sd, float(share))) for sd in (0, 1)]
    inputs = sw.list_inputs(studies, cfg)
    gs = sw.set_gain(s, cfg, inputs, base)
    gr = sw.set_gain(dict(s, ach=None, ach_recall=False), cfg, inputs, base)
    gains = json.loads(json.dumps(base))
    gains["ca3"][sw.NAME] = {"gain": gs["gain"]}
    gains.setdefault("ca3_recall", {})[sw.NAME] = {"gain": gr["gain"]}
    X = studies[0][1]
    pick = torch.arange(0, 128, 2)
    g = torch.Generator().manual_seed(77)
    test = torch.cat([sw.cue(X[pick], k, g) for k in sw.KEEPS])
    with sw.sweep_rules(s):
        shared = fd.Shared(X, test, 0, cfg, baseline)
        st = fd.Study(shared, sw.NAME, cfg, gains)
        pp = rc.Perforant(X.shape[1], cfg["ca3_units"], st.k, "willshaw", seed=0,
                          presynaptic=cfg["pp_presynaptic"], normalise=cfg["pp_normalise"],
                          emax=cfg["pp_emax"], connections=shared.C)
        Wpp = torch.zeros(cfg["ca3_units"], X.shape[1])
        Wpp.scatter_(1, st.potentiated["idx"], st.potentiated["pp"])
        Wpp = Wpp * shared.C.float()
        rec = st.potentiated["rec"] * st.S
        P = st.stored

        def states(learned, arm, gain):
            gains["ca3_recall"][sw.NAME]["gain"] = gain
            pp.W = Wpp if learned else torch.zeros_like(Wpp)
            w = fd.recurrent_weights((rec if learned else torch.zeros_like(rec)).clone(), st.S,
                                     s["naive"], s["rec_ltp"])
            mem = type("M", (), {"pp": pp})()
            return fd.recall(mem, test, sw.NAME, st, arm, w)

        def read(final, after):
            r = {}
            for j, keep in enumerate(sw.KEEPS):
                ff, a = final[j * 64:(j + 1) * 64], after[j * 64:(j + 1) * 64]
                cov = (ff @ P.T) / P.sum(1)[None].clamp_min(1)
                mine = cov[torch.arange(64), pick]
                ov = (ff @ P.T) / torch.maximum(ff.sum(1)[:, None], P.sum(1)[None]).clamp_min(1)
                r[str(keep)] = {"cells": ff.sum(1).mean().item(), "own": mine.mean().item(),
                                "others": ((cov.sum(1) - mine) / 127).mean().item(),
                                "best": (ov.argmax(1) == pick).float().mean().item(),
                                "active": (a.sum(1) > 0).float().mean().item()}
            return r

        def size_off(learned, g):
            _, final, _, _ = states(learned, "no_dg", g)
            return final[:64].sum(1).mean().item()

        row = {"study_gain": gs, "recall_gain_dg_on": gr,
               "ratio": fd.overlap_ratio(P), "settings": {"mv": mv, "threshold_mV": th, "f": f,
                                                         "share": share, "burst": burst}}
        _, fin, aft, _ = states(True, "intact", gr["gain"])
        row["learned_dg_on"] = read(fin, aft)
        _, fin, aft, _ = states(True, "no_dg", gr["gain"])
        row["learned_dg_off_same_gain"] = read(fin, aft)
        for learned in (True, False):
            lo, hi = 0.0, gr["gain"]
            for _ in range(8):          # activity falls as the gain rises
                mid = 0.5 * (lo + hi)
                if size_off(learned, mid) > TARGET:
                    lo = mid
                else:
                    hi = mid
            ghat = 0.5 * (lo + hi)
            _, fin, aft, _ = states(learned, "no_dg", ghat)
            row["{}_dg_off_gain_reset".format("learned" if learned else "unlearned")] = {
                "gain": ghat, "read": read(fin, aft)}
        gains["ca3_recall"][sw.NAME]["gain"] = gr["gain"]
    res[label] = row
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1)
    a, b, c, d = (row["learned_dg_on"]["1.0"], row["learned_dg_off_same_gain"]["1.0"],
                  row["learned_dg_off_gain_reset"], row["unlearned_dg_off_gain_reset"])
    w = c["read"]
    print("{:34s} ratio {:.2f} | DG on cells {:.0f} best {:.0%} | DG off same gain cells {:.1f} best "
          "{:.0%} | DG off, gain reset {:.2f}: cells {:.0f} own {:.2f} others {:.2f} best {:.0%}, 75% "
          "cue {:.0%}, 50% {:.0%}, active {:.0%} | unlearned, reset: cells {:.0f} best {:.0%} | {:.0f}s"
          .format(label, row["ratio"], a["cells"], a["best"], b["cells"], b["best"], c["gain"],
                  w["1.0"]["cells"], w["1.0"]["own"], w["1.0"]["others"], w["1.0"]["best"],
                  w["0.75"]["best"], w["0.5"]["best"], w["1.0"]["active"],
                  d["read"]["1.0"]["cells"], d["read"]["1.0"]["best"], time.time() - t0), flush=True)
    del shared, st, pp, Wpp, rec
    fd.release_memory()
