"""E35 probes (docs/e35_protocol.md): DG at 4% active and dentate drive at recall
x0.4 and x0.2, on E34's synthetic entorhinal input, one probe list per condition.

    python -I scripts/e35_probe.py gains --variant dg4 --u 0.07
    python -I scripts/e35_probe.py run --variant base --cond u0.07_T0.29

Gains: results/e35_gains_<variant>_u<u>.json (base uses E34's gains files).
Runs: results/e35_probe_<variant>_<cond>.json with the probe list (split probe,
seed 0, list 0) and background seed 0, list 0 (for one-list thresholds).
"""

import argparse
import contextlib
import json
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

import torch  # noqa: E402

import e34_inputs as inp  # noqa: E402
import e34_run as e34  # noqa: E402
from trisynapsnet.model import entorhinal as ec  # noqa: E402

fd, ci, rc, sc = e34.fd, e34.ci, e34.rc, e34.sc
RESULTS = REPO / "results"
READ_SHARES = (0.14, 0.19)   # recorded half-peak read share, HC monkey 1 and 2 (E25 a_u)
VARIANTS = {"base": {}, "dg4": {"dg_target": 0.04}, "mr0.4": {"mossy_recall": 0.4},
            "mr0.2": {"mossy_recall": 0.2}}
DRIVE = {}


@contextlib.contextmanager
def patched(v):
    keep_t, keep_ach = fd.DG_TARGET, fd.ach_at
    m = v.get("mossy_recall")
    if "dg_target" in v:
        fd.DG_TARGET = v["dg_target"]
    if m is not None:
        def ach_at(s, phase, _orig=keep_ach):
            f = _orig(s, phase)
            if phase == "recall":
                f = dict(f, mossy=f["mossy"] * m, ffi=f["ffi"] * m)
            return f
        fd.ach_at = ach_at
    try:
        yield
    finally:
        fd.DG_TARGET, fd.ach_at = keep_t, keep_ach


def install_read_check():
    """Logged only: DG drive read at the recordings' share (top share of granule
    cells by drive), phi with the source's and a reference's read pattern."""
    init0 = fd.Study.__init__
    over0 = fd.Study.dg_paired_overlap

    def init(self, shared, *a, **k):
        DRIVE["study"], DRIVE["test"] = shared.drive_study, shared.drive_test
        init0(self, shared, *a, **k)

    def over(self, paired):
        out = over0(self, paired)
        src, ref = e34.STATE["src"], e34.STATE["ref"]
        rd = {}
        for f in READ_SHARES:
            n = DRIVE["test"].shape[1]
            k = int(round(f * n))

            def top(X):
                X = X.float()
                idx = X.topk(k, dim=1).indices
                B = torch.zeros_like(X)
                B.scatter_(1, idx, 1.0)
                return B
            D, S = top(DRIVE["test"]), top(DRIVE["study"])
            rd[str(f)] = {"phi_paired": [ec.pair_score(D[i], S[src[i]]) if src[i] >= 0 else float("nan")
                                         for i in range(D.shape[0])],
                          "phi_ref": e34.phi_rows(D, S[ref])}
        e34.STATE["dg"]["read"] = rd
        return out

    fd.Study.__init__ = init
    fd.Study.dg_paired_overlap = over


def gains_file(variant, u):
    if variant == "base":
        return RESULTS / "e34_gains_u{}.json".format(u)
    return RESULTS / "e35_gains_{}_u{}.json".format(variant, u)


def cmd_gains(args):
    """As E34's gains command (S2 there), under the variant: DG gain to the variant's
    share, CA3 study and recall gains to 68 cells; the recall gain with the recall
    mossy drive (E13 probe rule)."""
    v = VARIANTS[args.variant]
    cfg, base = e34.setup(args.threads)
    cd = sc.cd
    cond = "u{}_T0.29".format(args.u)   # study codes depend only on u
    t0 = time.time()
    with patched(v):
        n_dg = cfg["dg_units"]
        dg_k = fd.target_count(fd.DG_TARGET, n_dg)
        keep_n = min(n_dg, 10 * dg_k)
        tops = []
        for seed in range(5):
            for i in range(inp.LISTS_PER_SEED):
                g = inp.ListInputs(cond, "background", seed, i)
                dg = rc.StreamDG(g.study.shape[1], n_dg, cfg["dg_k"], cfg["dg_gamma"], cfg["dg_knockout"],
                                 seed=seed * 1000 + i)
                tops.append(dg.drive(g.study).float().topk(keep_n, dim=1).values)
        tops = torch.cat(tops)
        g_dg, act_dg, ok_dg = fd.calibrate_gain(tops, dg_k, fd.DG_THETA, cap=fd.dg_cap(n_dg))
        del tops
        print("DG gain {:.4g}, cells {:.1f} of target {}, reached {}".format(g_dg, act_dg, dg_k, ok_dg),
              flush=True)
        base2 = json.loads(json.dumps(base))
        base2["dg"]["gain"] = g_dg
        gin = cd.sw.list_inputs([(sd, inp.ListInputs(cond, "background", sd, 0).study)
                                 for sd in range(4)], cfg)
        m = v.get("mossy_recall")
        with cd.candidate(0.30) as s:
            gs = cd.sw.set_gain(s, cfg, gin, base2)
            ci.STATE["phase"] = "recall"
            sr = dict(s, ach=None, ach_recall=False)
            if m is not None:
                sr.update(mossy=s["mossy"] * m, ffi=None if s["ffi"] is None else s["ffi"] * m)
            gr = cd.sw.set_gain(sr, cfg, gin, base2)
            ci.STATE["phase"] = "study"
    out = {"variant": args.variant, "u": args.u,
           "dg": {"gain": g_dg, "cells": act_dg, "reached": ok_dg, "target_cells": dg_k},
           "study": gs, "recall": gr, "seconds": time.time() - t0}
    gains_file(args.variant, args.u).write_text(json.dumps(out, indent=1, default=str))
    print(json.dumps(out, default=str), flush=True)


def gains_for(name, base, variant, u):
    r = json.loads(gains_file(variant, u).read_text())
    g = sc.gains_for(name, base)
    g["dg"]["gain"] = r["dg"]["gain"]
    for key in (name, ci.NAME, fd.gain_name(name)):
        g["ca3"][key] = {"gain": r["study"]["gain"]}
    for key in (name, ci.NAME, fd.recall_name(name)):
        g.setdefault("ca3_recall", {})[key] = {"gain": r["recall"]["gain"]}
    return g


def cmd_run(args):
    v = VARIANTS[args.variant]
    cfg, base = e34.setup(args.threads)
    install_read_check()
    e34.ARMS[:] = ["intact"]
    u = inp.parse(args.cond)[0]
    pairs = inp.mst_pairs()
    rec = {"experiment": "e35", "variant": args.variant, "condition": args.cond,
           "gains_file": gains_file(args.variant, u).name, "lists": {}}
    with patched(v), sc.registered(e34.ARM_INDEX) as (name, s):
        gains = gains_for(name, base, args.variant, u)
        for split, seed in (("probe", 0), ("background", 0)):
            out = e34.one_list(args.cond, split, seed, 0, cfg, gains, name, pairs)
            rec["lists"][split] = out
            print(args.variant, args.cond, split, "{:.0f} s".format(out["seconds"]), flush=True)
    p = RESULTS / "e35_probe_{}_{}.json".format(args.variant, args.cond)
    p.write_text(json.dumps(rec))
    print("Wrote", p)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    gp = sub.add_parser("gains")
    gp.add_argument("--variant", required=True, choices=[k for k in VARIANTS if k != "base"])
    gp.add_argument("--u", required=True, choices=["0.07", "0.19"])
    gp.add_argument("--threads", type=int, default=3)
    r = sub.add_parser("run")
    r.add_argument("--variant", required=True, choices=list(VARIANTS))
    r.add_argument("--cond", required=True, choices=inp.CONDITIONS)
    r.add_argument("--threads", type=int, default=3)
    args = ap.parse_args()
    cmd_gains(args) if args.cmd == "gains" else cmd_run(args)


if __name__ == "__main__":
    main()
