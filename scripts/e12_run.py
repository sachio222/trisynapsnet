"""E12: the E10 hippocampus (cand_p0.30) and the E11b perirhinal module
(s20), both fed by a perirhinal stage and a lateral entorhinal layer II
stage between the vision code and them (docs/e12_protocol.md).

    vision code (TE stand-in) -> perirhinal stage -> layer II stage -> DG, CA3
                                                              |
                                                              +-> familiarity module (E11b, s20)
    vision code -> CA1 (EC3 input and the code R1 compares with), as in E10

Commands:
    probe    one background list (seed 9, list 0): overlap and share of each
             stage at both layer II ends, and the stop rule; timed
    gains    DG gain (background seeds 0 to 9, every list) and CA3 study and
             recall gains (seeds 0 to 3, list 0) for one declared end
    hippo    the hippocampus on background or evaluation lists (part file)
    eta      the module's eta on physiology seeds 400 to 409 (list 0)
    fam      the module's signals on background or evaluation lists (part file)

    python scripts/e12_run.py probe
    python scripts/e12_run.py gains --end picture_lo
    python scripts/e12_run.py hippo --end picture_lo --split evaluation --first-seed 300 --seeds 3 \
        --out-prefix results/e12_evaluation
    python scripts/e12_run.py eta --end picture_lo
    python scripts/e12_run.py fam --end picture_lo --split evaluation --seeds 300 301 302 --out results/logs/x.json
"""

import argparse
import contextlib
import importlib.util
import json
import math
import platform
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca3space  # noqa: E402
from trisynapsnet.eval import familiarity as fm  # noqa: E402
from trisynapsnet.eval import foundations as fd  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402
from trisynapsnet.model import entorhinal as ec  # noqa: E402
from trisynapsnet.model import modules  # noqa: E402
from trisynapsnet.model import perirhinal as pr  # noqa: E402


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


RESULTS = REPO / "results"
LOGS = RESULTS / "logs"
N = 20449                                  # E10's entorhinal unit count
K = ec.half_up(modules.PP_SHARE * N)       # 710 inputs per cell
# Per-event shares from median rates (Deshmukh, Johnson and Knierim 2012): perirhinal
# 0.27 Hz, lateral EC 0.22 Hz (low-rate half) and 0.6 Hz (all cells), in one 125 ms
# theta cycle or one 2 s picture (Poisson: 1 - exp(-rate x 2 s)). Each end is
# (perirhinal share, layer II share); both stages take the same window.
ENDS = {"cycle_lo": (0.27 * 0.125, 0.22 * 0.125), "cycle_hi": (0.27 * 0.125, 0.6 * 0.125),
        "picture_lo": (1 - math.exp(-0.27 * 2), 1 - math.exp(-0.22 * 2)),
        "picture_hi": (1 - math.exp(-0.27 * 2), 1 - math.exp(-0.6 * 2))}
RANGE = (0.07, 0.19)
SETTING = "s20"                            # E11b, response share 0.20
PROBE_LIST = (9, 0)


def condition(end):
    return "e12_lec_{}".format(end)


# ---------------------------------------------------------------- the stages

class Layers():
    """The two stages of one list (one animal), seeded by the list seed and
    kept for the last list seed only."""

    def __init__(self, end):
        self.prh_share, self.lec_share = ENDS[end]
        self.seed, self.chain = None, None

    def stages(self, list_seed):
        if self.seed != list_seed:
            self.chain = None
            self.chain = ec.Chain([
                ec.Stage(N, N, K, self.prh_share, seed=rc.derive("e12 prh", list_seed)),
                ec.Stage(N, N, K, self.lec_share, seed=rc.derive("e12 lec", list_seed))])
            self.seed = list_seed
        return self.chain

    def perirhinal(self, X, list_seed):
        return self.stages(list_seed).stages[0](X)

    def layer2(self, X, list_seed):
        return self.stages(list_seed)(X)[1]


@contextlib.contextmanager
def installed(layers):
    fd.LAYER2 = layers.layer2
    try:
        yield
    finally:
        fd.LAYER2 = None


def stage_report(layers, X, list_seed):
    P, L = layers.stages(list_seed)(X)
    return {"vision": {"score": ec.score(X > 0), "share": (X > 0).float().mean().item()},
            "perirhinal": {"score": ec.score(P), "share": P.mean().item()},
            "layer2": {"score": ec.score(L), "share": L.mean().item()}}


# ---------------------------------------------------------------- commands

def cmd_probe(args):
    torch.set_num_threads(args.threads)
    codes = bh.Codes(bh.encode_split("background"))
    seed, i = PROBE_LIST
    lst, study, _ = fm.build("background", seed, i, codes)
    out = {"list": "background seed {} list {}".format(seed, i), "range": RANGE, "ends": {}}
    for end in ENDS:
        t0 = time.time()
        r = stage_report(Layers(end), study, seed * 1000 + i)
        r["inside"] = RANGE[0] <= r["layer2"]["score"] <= RANGE[1]
        r["seconds"] = time.time() - t0
        out["ends"][end] = r
        print(end, json.dumps(r), flush=True)
    out["stop"] = not any(r["inside"] for r in out["ends"].values())
    out["peak_rss_gb"] = rc.peak_rss_gb()
    (RESULTS / "e12_probe.json").write_text(json.dumps(out, indent=1))
    print("stop rule met (do not score):" if out["stop"] else "stop rule not met:", out["stop"], flush=True)
    return out


def _scored():
    return _load("e10_scored", "e10_scored.py")


@contextlib.contextmanager
def registered(name):
    """cand_p0.30's rules and settings, registered under the E12 name."""
    sc = _scored()
    s = sc.ci.settings("built", sc.pl.BASE_F)
    with sc.pl.plateau_rule(0.30), sc.ci.rules(s, sc.ci.RHO_AT_REST, sc.ci.RECALL_REDUCTION):
        fd.SETTINGS[name] = s
        try:
            yield sc, s
        finally:
            fd.SETTINGS.pop(name, None)


def gains_path(end):
    return RESULTS / "e12_gains_{}.json".format(condition(end))


def cmd_gains(args):
    torch.set_num_threads(args.threads)
    sc = _scored()
    sc.ci.adapted_rule_unpatched(fd.ADAPT, fd.REARM_MS)
    cfg = rc.scaled_model(rc.DENOMINATOR)
    layers = Layers(args.end)
    base = fd.load_gains(str(RESULTS / "e10_gains.json"))
    t0 = time.time()
    # DG: every list of background seeds 0 to 9, as cmd_gains sets it
    n_dg = cfg["dg_units"]
    dg_k = fd.target_count(fd.DG_TARGET, n_dg)
    cap = fd.dg_cap(n_dg)
    keep = min(n_dg, 10 * dg_k)
    tops, drives = [], []
    for seed, i, study in fd.gain_drawings(seeds=range(10)):
        ls = seed * 1000 + i
        X = layers.layer2(study, ls)
        dg = rc.StreamDG(X.shape[1], n_dg, cfg["dg_k"], cfg["dg_gamma"], cfg["dg_knockout"], seed=ls)
        d = dg.drive(X)
        tops.append(d.topk(keep, dim=1).values)
        drives.append(d)
        print("DG drive seed {} list {} ({:.0f} s)".format(seed, i, time.time() - t0), flush=True)
    T = torch.cat(tops)
    g_dg, act_dg, ok_dg = fd.calibrate_gain(T, dg_k, fd.DG_THETA, cap=cap)
    counts = fd.active_counts(T, g_dg, fd.DG_THETA, cap=cap).float()
    g_r, act_r = fd.calibrate_dg_record(drives, dg_k, cfg["dg_gamma"])
    del tops, drives, T
    fd.release_memory()
    gains = json.loads(json.dumps(base))
    gains["dg"] = {"gain": g_dg, "target_cells": dg_k, "mean_cells": act_dg, "reached": ok_dg,
                   "cells_sd": counts.std().item(), "drawings_above_saturation": int((counts > cap).sum())}
    gains["dg_record"] = {"gain": g_r, "target_cells": dg_k, "mean_cells": act_r}
    print("DG", json.dumps(gains["dg"]), json.dumps(gains["dg_record"]), flush=True)
    # CA3: study and recall gains on list 0 of seeds 0 to 3, as E10's candidate
    name = condition(args.end)
    sw = sc.pl.sw
    codes = bh.Codes(bh.encode_split("background"))
    with registered(name) as (sc, s):
        gin = sw.list_inputs([(sd, layers.layer2(sw.study_codes(codes, sd, 1.0), sd * 1000)) for sd in range(4)],
                             cfg)
        gs = sw.set_gain(s, cfg, gin, gains)
        sc.ci.STATE["phase"] = "recall"
        gr = sw.set_gain(dict(s, ach=None, ach_recall=False), cfg, gin, gains)
        sc.ci.STATE["phase"] = "study"
        ec_ratio = sum(fd.overlap_ratio(x["act"]) for x in gin) / len(gin)
        del gin
        for key in (name, sc.ci.NAME, fd.gain_name(name)):
            gains["ca3"][key] = {"gain": gs["gain"]}
        for key in (name, sc.ci.NAME, fd.recall_name(name)):
            gains.setdefault("ca3_recall", {})[key] = {"gain": gr["gain"]}
    gains["e12"] = {"end": args.end, "shares": ENDS[args.end], "study": gs, "recall": gr,
                    "layer2_overlap_ratio_gain_lists": ec_ratio, "seconds": time.time() - t0,
                    "peak_rss_gb": rc.peak_rss_gb()}
    gains_path(args.end).write_text(json.dumps(gains, indent=1))
    print("CA3", json.dumps(gains["e12"]), flush=True)


def cmd_hippo(args):
    sc = _scored()
    sc.ci.adapted_rule_unpatched(fd.ADAPT, fd.REARM_MS)
    name = condition(args.end)
    layers = Layers(args.end)
    with registered(name), installed(layers):
        argv = ["run", "--split", args.split, "--first-seed", str(args.first_seed), "--seeds", str(args.seeds),
                "--conditions", "full", "--gains", str(gains_path(args.end)), "--threads", str(args.threads),
                "--max-gb", "8", "--out", str(Path(args.out_prefix))]
        if args.lists:
            argv += ["--lists", str(args.lists)]
        a = fd.build_parser().parse_args(argv)
        a.conditions = [name]
        return fd.cmd_run(a)


def eta_path(end):
    return RESULTS / "e12_eta_{}.json".format(end)


def fam_codes(layers, X, list_seed):
    """The module's input: layer II's code, the code DG and CA3 receive
    (protocol item on the module's input)."""
    return layers.layer2(X, list_seed)


def cmd_eta(args):
    torch.set_num_threads(args.threads)
    codes = bh.Codes(bh.encode_split("background"))
    layers = Layers(args.end)
    ms, xs = [], []
    for seed in fm.PHYSIOLOGY_SEEDS:
        _, study, _ = fm.build("background", seed, 0, codes)
        ms.append(fm.module_for(SETTING, N, seed * 1000))
        xs.append(list(fam_codes(layers, study, seed * 1000)))
    delta = fm.SETTINGS[SETTING]["delta"]
    eta = pr.calibrate_eta(ms, xs, delta)
    out = {"setting": SETTING, "eta": eta, "delta": delta, "drop": pr.immediate_drop(ms, xs, eta),
           "grand_mean_drop": pr.immediate_drop(ms, xs, eta, cells="all"),
           "lists": [[s, 0] for s in fm.PHYSIOLOGY_SEEDS], "input": "layer II stage"}
    out["end"] = args.end
    eta_path(args.end).write_text(json.dumps(out, indent=1))
    print(json.dumps(out), flush=True)


def cmd_fam(args):
    """The module's signals, item for item with E12's hippocampal files."""
    torch.set_num_threads(args.threads)
    eta = json.loads(eta_path(args.end).read_text())["eta"]
    codes = bh.Codes(bh.encode_split(args.split))
    layers = Layers(args.end)
    close = args.split == "evaluation"
    if close:
        enc = rc.Encoder(args.split, args.checkpoint)
        lv = json.loads((RESULTS / "e8b_lure_levels.json").read_text())
        mags = [x["magnitude"] for x in lv["levels"]]
    out = {"experiment": "e12", "split": args.split, "setting": SETTING, "eta": eta, "per_seed": {},
           "machine": platform.platform()}
    start = time.time()
    for seed in args.seeds:
        items = {"types": [], "paired": [], "level": [], "f": {SETTING: {k: [] for k in pr.READOUTS + ("fam_after", "fam_naive")}}}
        for i in range(args.lists):
            t0 = time.time()
            lst, study, test = fm.build(args.split, seed, i, codes)
            types, paired = lst["types"].clone(), lst["paired"].clone()
            level = torch.zeros(len(types), dtype=torch.long)
            if close:
                cc, cl, cp = rc.closer_lures(enc, codes, lst, mags, ca3space.generator(
                    "e8b distort", args.split, fm.LOAD, fm.PER_CHAR, seed, i))
                test = torch.cat([test, cc.float()])
                types = torch.cat([types, torch.full((len(cl),), 3, dtype=types.dtype)])
                paired = torch.cat([paired, cp])
                level = torch.cat([level, cl])
            ls = seed * 1000 + i
            m = fm.module_for(SETTING, N, ls)
            fm.study_list(m, fam_codes(layers, study, ls), eta)
            sig = fm.test_signals(m, fam_codes(layers, test, ls))
            for k, v in sig.items():
                items["f"][SETTING][k] += bh.round_list(v, 8)
            items["types"] += types.tolist()
            items["paired"] += paired.tolist()
            items["level"] += level.tolist()
            del m
            print("seed {} list {} ({:.0f} s, peak {:.2f} GB)".format(seed, i, time.time() - t0, rc.peak_rss_gb()),
                  flush=True)
        out["per_seed"][str(seed)] = items
        out["seconds"] = time.time() - start
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(json.dumps(out))
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="command", required=True)
    for n, f in (("probe", cmd_probe), ("gains", cmd_gains), ("hippo", cmd_hippo), ("eta", cmd_eta),
                 ("fam", cmd_fam)):
        q = sub.add_parser(n)
        q.add_argument("--threads", type=int, default=2)
        q.set_defaults(func=f)
        if n in ("gains", "hippo", "eta", "fam"):
            q.add_argument("--end", choices=list(ENDS), required=True)
        if n == "hippo":
            q.add_argument("--split", choices=("background", "evaluation"), required=True)
            q.add_argument("--first-seed", type=int, required=True)
            q.add_argument("--seeds", type=int, required=True)
            q.add_argument("--lists", type=int, default=None)
            q.add_argument("--out-prefix", required=True)
        if n == "fam":
            q.add_argument("--split", choices=("background", "evaluation"), required=True)
            q.add_argument("--seeds", nargs="+", type=int, required=True)
            q.add_argument("--lists", type=int, default=8)
            q.add_argument("--checkpoint", default=str(rc.omniglot.DEFAULT_CHECKPOINT))
            q.add_argument("--out", required=True)
    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    main()
