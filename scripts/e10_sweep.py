"""E10 sweep of three unmeasured quantities (docs/e10_protocol.md, thirteenth amendment).

Dentate strength per active input (mV, build-up counted once, feedforward inhibition one
response per event), potentiation per event (f, recurrent and perforant) and how much two
drawings' entorhinal codes share. Every point sets its own study and recall gains on
background seeds 0 to 3, then reads stored patterns (ten lists) and CA3 recall states (five
lists) on background seeds 20 to 29. CA3 activity only: no CA1 signal, answer or score.

    python scripts/e10_sweep.py --points 9.6:0.353:0.5 4.29:0.0785:1 --out results/logs/e10_sweep_1.json
    python scripts/e10_sweep.py --merge results/logs/e10_sweep_*.json
"""

import argparse
import contextlib
import importlib.util
import io
import json
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import torch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca1space, ca3space  # noqa: E402
from trisynapsnet.eval import foundations as fd  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402

_spec = importlib.util.spec_from_file_location("e10_distinctness",
                                               REPO / "scripts" / "e10_distinctness.py")
dt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dt)

OUT_JSON = REPO / "results" / "e10_sweep.json"
OUT_MD = REPO / "results" / "e10_sweep.md"
GAIN_SEEDS, TEST_SEEDS, RECALL_SEEDS = range(4), range(20, 30), range(20, 25)
ITEMS = 64                      # every second study drawing
KEEPS = (1.0, 0.75, 0.5)        # share of a cue's active EC units kept
# reported readings, not physiological limits (stated before any run)
IDENTIFY = 0.5                  # own pattern the best match, DG off, whole cue
COMPLETE = 0.5                  # own pattern returned, DG off, 75% cue
NAME = "_sweep"
_original_ffi = fd.feedforward_inhibition


def group_inhibition(counts, units, spread, thorny=None):
    """Feedforward inhibition as one response of the active granule cells to each thorny cell,
    whatever the number of active inputs it receives."""
    t = torch.ones(counts.shape[1], dtype=torch.bool) if thorny is None else thorny
    return units * (counts.sum(dim=1, keepdim=True) > 0).float() * t.float()[None, :]


def scramble(X, share, seed):
    """Each drawing's code with the values of a random (1 - share) of its units permuted among
    themselves. The number of active units and their values stay; which units are active does
    not. share 1 is the code itself, share 0 an independent code per drawing."""
    if share >= 1.0:
        return X.clone()
    g = torch.Generator().manual_seed(4000 + seed)
    Y = X.clone()
    for i in range(X.shape[0]):
        pos = torch.randperm(X.shape[1], generator=g)[int(share * X.shape[1]):]
        Y[i, pos] = X[i, pos[torch.randperm(len(pos), generator=g)]]
    return Y


def cue(X, keep, g):
    """The code with each active unit kept with probability keep; inactive values stay."""
    if keep >= 1.0:
        return X
    return X * ((torch.rand(X.shape, generator=g) < keep) | (X <= 0))


def similarity(ratio, p):
    """The Arc similarity score of two code sets of equal activity p from their overlap ratio
    (0 independent, 1 identical; Vazdarjanova and Guzowski 2004)."""
    return (ratio - 1.0) / (1.0 / p - 1.0)


def settings(mv, f):
    return fd._main(mossy=fd.units(float(mv)), facilitation=(1.0, 1.0, 1.0), event_f=float(f))


@contextlib.contextmanager
def sweep_rules(s):
    """Installs the one-response inhibition and the point's settings, and removes both."""
    fd.feedforward_inhibition = group_inhibition
    fd.SETTINGS[NAME] = s
    try:
        yield
    finally:
        fd.feedforward_inhibition = _original_ffi
        fd.SETTINGS.pop(NAME, None)


def study_codes(codes, seed, share):
    lst = bh.build_list(codes.n_characters, rc.HUMAN_LOAD, 1,
                        ca3space.generator("e8 list", "background", rc.HUMAN_LOAD, 1, seed, 0))
    return scramble(codes.dense([codes.index(c, d) for c, d in lst["study"].tolist()]), share, seed)


def list_inputs(studies, cfg):
    out = []
    for seed, X in studies:
        ls = seed * 1000
        dg = rc.StreamDG(X.shape[1], cfg["dg_units"], cfg["dg_k"], cfg["dg_gamma"],
                         cfg["dg_knockout"], seed=ls)
        out.append({"seed": ls, "drive": dg.drive(X), "act": X.detach().float().cpu() > 0,
                    "idx": fd.perforant_inputs_of(rc.wire_perforant(cfg["ca3_units"], X.shape[1],
                                                                    ls))})
    return out


def set_gain(s, cfg, inputs, gains):
    """The study gain at which the mean stored pattern reaches the target under settings s."""
    with sweep_rules(s):
        parts = dt.sc.study_parts_of(NAME, cfg, inputs, gains)
        with contextlib.redirect_stdout(io.StringIO()):
            g, mean, ok, res = fd.calibrate_study_gain(
                fd.batches_of(parts, len(inputs)), s, fd.target_count(s["target"],
                                                                      cfg["ca3_units"]),
                NAME, rel_tol=1e-2, start=1.0)
    del res, parts
    fd.release_memory()
    return {"gain": g, "cells": mean, "reached": ok}


def distinctness(s, cfg, inputs, gains, g, batch=5):
    rows = []
    with sweep_rules(s):
        parts = dt.sc.study_parts_of(NAME, cfg, inputs, gains)
        for bt in fd.batches_of(parts, batch):
            res = fd.run_batches([bt], s, g, None, NAME)
            for b in range(len(bt["seeds"])):
                rows.append(dt.list_stats(res[0][0][b].bool()))
            del res
            fd.release_memory()
    m = {k: dt.mean_of(rows, k) for k in ("ratio", "first", "last", "top6", "cells_mean")}
    m["verdict"] = dt.verdict(m["ratio"], m["first"], m["last"])
    return m


def recall_rows(s, cfg, gains, X, seed, baseline):
    """CA3 recall states for one list's cues: {(learned, arm, keep): numbers}."""
    ls = seed * 1000
    pick = torch.arange(0, X.shape[0], 2)[:ITEMS]
    g = torch.Generator().manual_seed(77 + seed)
    test = torch.cat([cue(X[pick], keep, g) for keep in KEEPS])
    with sweep_rules(s):
        shared = fd.Shared(X, test, ls, cfg, baseline)
        st = fd.Study(shared, NAME, cfg, gains)
        pp = rc.Perforant(X.shape[1], cfg["ca3_units"], st.k, "willshaw", seed=ls,
                          presynaptic=cfg["pp_presynaptic"], normalise=cfg["pp_normalise"],
                          emax=cfg["pp_emax"], connections=shared.C)
        W = torch.zeros(cfg["ca3_units"], X.shape[1])
        W.scatter_(1, st.potentiated["idx"], st.potentiated["pp"])
        learned_pp = W * shared.C.float()
        rec = st.potentiated["rec"] * st.S
        P, out = st.stored, {}
        for learned in (True, False):
            pp.W = learned_pp if learned else torch.zeros_like(learned_pp)
            w = fd.recurrent_weights((rec if learned else torch.zeros_like(rec)).clone(), st.S,
                                     s["naive"], s["rec_ltp"])
            for arm in ("intact", "no_dg"):
                _, final, after, _ = fd.recall(SimpleNamespace(pp=pp), test, NAME, st, arm, w)
                for j, keep in enumerate(KEEPS):
                    f = final[j * len(pick):(j + 1) * len(pick)]
                    a = after[j * len(pick):(j + 1) * len(pick)]
                    cov = (f @ P.T) / P.sum(1)[None].clamp_min(1)
                    mine = cov[torch.arange(len(pick)), pick]
                    ov = (f @ P.T) / torch.maximum(f.sum(1)[:, None], P.sum(1)[None]).clamp_min(1)
                    out["{}|{}|{}".format("learned" if learned else "none", arm, keep)] = {
                        "cells": f.sum(1).mean().item(), "own": mine.mean().item(),
                        "others": ((cov.sum(1) - mine) / (P.shape[0] - 1)).mean().item(),
                        "best": (ov.argmax(1) == pick).float().mean().item(),
                        "active": (a.sum(1) > 0).float().mean().item()}
        del pp, rec, w, shared, st
    fd.release_memory()
    return out


def run_point(point, cfg, codes, base_gains, baseline):
    mv, f, share = (float(x) for x in point.split(":"))
    t0 = time.time()
    s = settings(mv, f)
    gain_studies = [(sd, study_codes(codes, sd, share)) for sd in GAIN_SEEDS]
    gain_inputs = list_inputs(gain_studies, cfg)
    gs = set_gain(s, cfg, gain_inputs, base_gains)
    gr = set_gain(dict(s, ach=None, ach_recall=False), cfg, gain_inputs, base_gains)
    del gain_inputs
    gains = json.loads(json.dumps(base_gains))
    gains["ca3"][NAME] = {"gain": gs["gain"]}
    gains.setdefault("ca3_recall", {})[NAME] = {"gain": gr["gain"]}
    studies = [(sd, study_codes(codes, sd, share)) for sd in TEST_SEEDS]
    inputs = list_inputs(studies, cfg)
    ec = sum(fd.overlap_ratio(i["act"]) for i in inputs) / len(inputs)
    p_ec = sum(i["act"].float().mean().item() for i in inputs) / len(inputs)
    dist = distinctness(s, cfg, inputs, gains, gs["gain"])
    del inputs
    rows = [recall_rows(s, cfg, gains, dict(studies)[sd], sd, baseline) for sd in RECALL_SEEDS]
    mean = {k: {m: sum(r[k][m] for r in rows) / len(rows) for m in rows[0][k]} for k in rows[0]}
    return {"mv": mv, "f": f, "share": share, "study": gs, "recall": gr, "ec_ratio": ec,
            "ec_similarity": similarity(ec, p_ec), "distinct": dist, "rows": mean,
            "per_list": rows, "seconds": time.time() - t0}


def run(args):
    torch.set_num_threads(args.threads)
    cfg = rc.scaled_model(rc.DENOMINATOR)
    base = fd.load_gains(args.gains)
    codes = bh.Codes(bh.encode_split("background"))
    baseline = ca1space.background_reference(str(bh.CACHE))[0]
    out = {"points": {}, "peak_rss_gb": 0.0}
    for point in args.points:
        out["points"][point] = r = run_point(point, cfg, codes, base, baseline)
        out["peak_rss_gb"] = rc.peak_rss_gb()
        Path(args.out).write_text(json.dumps(out, indent=1))
        d, w = r["distinct"], r["rows"]
        print(point, "ratio {:.2f} ({})".format(d["ratio"], "pass" if d["verdict"]["pass"]
                                                else "fail"),
              "DG off whole best {:.0%}, 50% cue {:.0%}".format(
                  w["learned|no_dg|1.0"]["best"], w["learned|no_dg|0.5"]["best"]),
              "{:.0f}s".format(r["seconds"]), flush=True)


def merge(args):
    out = {"points": {}, "peak_rss_gb": 0.0}
    for f in args.merge:
        d = json.loads(Path(f).read_text())
        out["points"].update(d["points"])
        out["peak_rss_gb"] = max(out["peak_rss_gb"], d["peak_rss_gb"])
    Path(args.out_json).write_text(json.dumps(out, indent=1))
    rows = ["| dentate (mV) | f | EC similarity (ratio) | stored ratio (first 32, last 32) | "
            "distinct | best, DG off: whole | 75% cue | 50% cue | no learning, whole | own pattern "
            "returned, 75% cue, DG off | active after cue ends, DG on | off |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for _, r in sorted(out["points"].items(), key=lambda kv: (kv[1]["mv"], kv[1]["f"],
                                                              -kv[1]["share"])):
        d, w = r["distinct"], r["rows"]
        pct = lambda key, m: "{:.0%}".format(w[key][m])  # noqa: E731
        rows.append("| {} | {} | {:.2f} ({:.2f}) | {:.2f} ({:.2f}, {:.2f}) | {} | {} | {} | {} | "
                    "{} | {} | {} | {} |".format(
                        r["mv"], r["f"], r["ec_similarity"], r["ec_ratio"], d["ratio"],
                        d["first"], d["last"], "pass" if d["verdict"]["pass"] else "fail",
                        pct("learned|no_dg|1.0", "best"), pct("learned|no_dg|0.75", "best"),
                        pct("learned|no_dg|0.5", "best"), pct("none|no_dg|1.0", "best"),
                        pct("learned|no_dg|0.75", "own"), pct("learned|intact|1.0", "active"),
                        pct("learned|no_dg|1.0", "active")))
    text = ["# E10 sweep (thirteenth amendment)", "",
            "Dentate strength, potentiation per event and shared entorhinal input, one row per "
            "point. Gains set on background seeds 0 to 3; stored patterns from list 0 of seeds 20 "
            "to 29, recall states from seeds 20 to 24 (64 cues each). Activity only; no score.",
            "", *rows, ""]
    Path(args.out_md).write_text("\n".join(text))


def parser():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--points", nargs="+", default=[], help="mv:f:share of the code kept")
    p.add_argument("--threads", type=int, default=2)
    p.add_argument("--gains", default=str(REPO / "results" / "e10_gains.json"))
    p.add_argument("--out", default=str(REPO / "results" / "logs" / "e10_sweep.json"))
    p.add_argument("--out-json", default=str(OUT_JSON))
    p.add_argument("--out-md", default=str(OUT_MD))
    p.add_argument("--merge", nargs="+", default=None)
    return p


def main(argv=None):
    args = parser().parse_args(argv)
    return merge(args) if args.merge else run(args)


if __name__ == "__main__":
    main()
