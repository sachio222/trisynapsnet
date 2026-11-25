"""E34: E10's hippocampus (cand_p0.30) fed by synthetic entorhinal codes with recorded
statistics (scripts/e34_inputs.py; docs/e34_protocol.md).

The candidate runs through E10's own list runner (foundations.run_list) under its
rules and gains (scripts/e10_scored.py, arm 1), with the synthetic code as the
entorhinal input to DG, CA3 and CA1 alike. Added logs, never used to answer:
per test item, the Arc score (phi) of its DG pattern and of its final CA3 state
with its studied source's pattern and with an unrelated studied item's pattern.

    python -I scripts/e34_run.py probe --cond u0.07_T0.29
    python -I scripts/e34_run.py run --cond u0.07_T0.29 --split background --first-seed 0 --seeds 5
    python -I scripts/e34_run.py run --cond u0.07_T0.29 --split evaluation --first-seed 300 --seeds 10

Results: results/e34_<split>_<cond>.json (one entry per list, resumable).
"""

import argparse
import importlib.util
import json
import platform
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

import torch  # noqa: E402

import e34_inputs as inp  # noqa: E402


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


sc = _load("e10_scored", "e10_scored.py")
fd, ci, rc = sc.fd, sc.ci, sc.rc
from trisynapsnet.model import entorhinal as ec  # noqa: E402

RESULTS = REPO / "results"
ARM_INDEX = 1                     # cand_p0.30
ARMS = ["intact", "no_recurrent", "no_ca3", "vc_baseline", "no_dg", "ca1_partial"]
CA3_KEEP = ("paired_overlap", "best_overlap", "final_cells", "phi_paired", "phi_ref")
STATE = {"ref": None, "dg": None}


def phi_rows(A, B):
    return [ec.pair_score(A[k], B[k]) for k in range(A.shape[0])]


def install_logs():
    """Wrap describe and Study.dg_paired_overlap to add phi with source and reference."""
    describe0 = fd.describe
    dg0 = fd.Study.dg_paired_overlap

    def describe(start, final, after, dyn, mem, study, paired, arm):
        d = describe0(start, final, after, dyn, mem, study, paired, arm)
        src, ref = STATE["src"], STATE["ref"]
        F = (final > 0).float()
        S = (mem.stored > 0).float()
        d["phi_paired"] = [ec.pair_score(F[k], S[src[k]]) if src[k] >= 0 else float("nan")
                           for k in range(F.shape[0])]
        d["phi_ref"] = phi_rows(F, S[ref])
        return d

    def dg_paired_overlap(self, paired):
        D, S = (self.dg_test > 0).float(), (self.dg_study > 0).float()
        src, ref = STATE["src"], STATE["ref"]
        STATE["dg"] = {"phi_paired": [ec.pair_score(D[k], S[src[k]]) if src[k] >= 0 else float("nan")
                                      for k in range(D.shape[0])],
                       "phi_ref": phi_rows(D, S[ref]),
                       "cells": (D > 0).sum(dim=1).int().tolist()}
        return dg0(self, paired)

    fd.describe = describe
    fd.Study.dg_paired_overlap = dg_paired_overlap


def one_list(cond, split, seed, i, cfg, gains, name, pairs):
    g = inp.ListInputs(cond, split, seed, i, pairs)
    paired = g.lst["paired"]
    n = inp.LOAD
    STATE["src"] = paired.tolist()
    STATE["ref"] = torch.tensor([(p + 1) % n if p >= 0 else k % n for k, p in enumerate(paired.tolist())])
    t0 = time.time()
    res = fd.run_list(g.codes, g.lst, seed * 1000 + i, g.baseline, ARMS, cfg, gains, close=None,
                      conditions=[name])
    c = res["conditions"][name]
    X, S = g.test, g.study
    out = {"seed": seed, "list": i, "types": g.lst["types"].tolist(), "paired": paired.tolist(),
           "bins": g.bins, "T": g.Ts, "target_phi": g.target_phi, "pair": g.pair_id,
           "input_phi": [ec.pair_score(X[k], S[p]) if p >= 0 else float("nan")
                         for k, p in enumerate(paired.tolist())],
           "input_phi_ref": phi_rows(X, S[STATE["ref"]]),
           "input_unrelated": ec.score(S > 0),
           "r1": {a: fd.bh.round_list(v) for a, v in c["signal"]["r1"].items()},
           "ca3": {a: {k: c["ca3"][a][k] for k in CA3_KEEP if k in c["ca3"][a]} for a in c["ca3"]},
           "dg": STATE["dg"], "study": c.get("study"), "seconds": time.time() - t0}
    return out


def setup(threads):
    torch.set_num_threads(threads)
    ci.adapted_rule_unpatched(fd.ADAPT, fd.REARM_MS)
    install_logs()
    base = fd.load_gains(str(RESULTS / "e10_gains.json"))
    return rc.scaled_model(rc.DENOMINATOR), base


def gains_path(cond):
    return RESULTS / "e34_gains_u{}.json".format(inp.parse(cond)[0])


def cmd_gains(args):
    """Protocol stop rule S2: E10's gains reset on synthetic background lists to E10's own
    physiology targets. DG: 2% of granule cells per studied item (every list of background
    seeds 0 to 4, E10's calibrate_gain on each item's most driven cells). CA3 study and
    recall gains: mean stored pattern 68 cells, on list 0 of background seeds 0 to 3, by
    E10's candidate rule (scripts/e10_candidate.py probe). Study codes depend only on u."""
    cfg, base = setup(args.threads)
    cd = sc.cd
    t0 = time.time()
    n_dg = cfg["dg_units"]
    dg_k = fd.target_count(fd.DG_TARGET, n_dg)
    keep_n = min(n_dg, 10 * dg_k)
    tops = []
    for seed in range(5):
        for i in range(inp.LISTS_PER_SEED):
            g = inp.ListInputs(args.cond, "background", seed, i)
            dg = rc.StreamDG(g.study.shape[1], n_dg, cfg["dg_k"], cfg["dg_gamma"], cfg["dg_knockout"],
                             seed=seed * 1000 + i)
            tops.append(dg.drive(g.study).float().topk(keep_n, dim=1).values)
    tops = torch.cat(tops)
    g_dg, act_dg, ok_dg = fd.calibrate_gain(tops, dg_k, fd.DG_THETA, cap=fd.dg_cap(n_dg))
    del tops
    print("DG gain {:.4g} (E10 {:.4g}), cells {:.1f}, reached {} ({:.0f} s)".format(
        g_dg, base["dg"]["gain"], act_dg, ok_dg, time.time() - t0), flush=True)
    base2 = json.loads(json.dumps(base))
    base2["dg"]["gain"] = g_dg
    gin = cd.sw.list_inputs([(sd, inp.ListInputs(args.cond, "background", sd, 0).study)
                             for sd in range(4)], cfg)
    with cd.candidate(0.30) as s:
        gs = cd.sw.set_gain(s, cfg, gin, base2)
        ci.STATE["phase"] = "recall"
        gr = cd.sw.set_gain(dict(s, ach=None, ach_recall=False), cfg, gin, base2)
        ci.STATE["phase"] = "study"
    out = {"u": inp.parse(args.cond)[0], "dg": {"gain": g_dg, "cells": act_dg, "reached": ok_dg,
                                                "target_cells": dg_k, "e10_gain": base["dg"]["gain"]},
           "study": gs, "recall": gr, "e10": dict(zip(("study", "recall"), sc.arm_gains("cand_p0.30"))),
           "seconds": time.time() - t0}
    gains_path(args.cond).write_text(json.dumps(out, indent=1, default=str))
    print(json.dumps(out, default=str), flush=True)


def gains_for(name, base, cond):
    p = gains_path(cond)
    if not p.is_file():
        return sc.gains_for(name, base)
    r = json.loads(p.read_text())
    g = sc.gains_for(name, base)
    g["dg"]["gain"] = r["dg"]["gain"]
    for key in (name, ci.NAME, fd.gain_name(name)):
        g["ca3"][key] = {"gain": r["study"]["gain"]}
    for key in (name, ci.NAME, fd.recall_name(name)):
        g.setdefault("ca3_recall", {})[key] = {"gain": r["recall"]["gain"]}
    return g


def cmd_run(args):
    cfg, base = setup(args.threads)
    path = Path(args.out) if args.out else RESULTS / "e34_{}_{}.json".format(args.split, args.cond)
    rec = json.loads(path.read_text()) if path.is_file() else {
        "experiment": "e34", "condition": args.cond, "split": args.split, "arms": ARMS,
        "u": inp.parse(args.cond)[0], "T": inp.parse(args.cond)[1], "lists": [],
        "machine": platform.platform(), "torch": torch.__version__, "seconds": 0.0}
    done = {(x["seed"], x["list"]) for x in rec["lists"]}
    pairs = inp.mst_pairs()
    n_lists = args.lists or inp.LISTS_PER_SEED
    with sc.registered(ARM_INDEX) as (name, s):
        gains = gains_for(name, base, args.cond)
        rec["gains_file"] = gains_path(args.cond).name if gains_path(args.cond).is_file() else "e10"
        for seed in range(args.first_seed, args.first_seed + args.seeds):
            for i in range(n_lists):
                if (seed, i) in done:
                    continue
                out = one_list(args.cond, args.split, seed, i, cfg, gains, name, pairs)
                rec["lists"].append(out)
                rec["seconds"] += out["seconds"]
                rec["peak_rss_gb"] = max(rec.get("peak_rss_gb", 0.0), rc.peak_rss_gb())
                tmp = path.with_suffix(".tmp")
                tmp.write_text(json.dumps(rec))
                tmp.replace(path)
                st = out["study"] or {}
                print("{} {} seed {} list {}: {:.0f} s, DG cells {:.1f}, CA3 stored {:.1f}, "
                      "peak {:.2f} GB".format(args.cond, args.split, seed, i, out["seconds"],
                                              st.get("dg_cells_mean", float("nan")),
                                              st.get("stored_cells_mean", float("nan")),
                                              rc.peak_rss_gb()), flush=True)
    print("Wrote", path)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--cond", required=True, choices=inp.CONDITIONS)
    r.add_argument("--split", default="background", choices=["background", "evaluation", "probe"])
    r.add_argument("--first-seed", type=int, default=0)
    r.add_argument("--seeds", type=int, default=1)
    r.add_argument("--lists", type=int, default=None)
    r.add_argument("--threads", type=int, default=2)
    r.add_argument("--out", default=None)
    gp = sub.add_parser("gains")
    gp.add_argument("--cond", required=True, choices=inp.CONDITIONS)
    gp.add_argument("--threads", type=int, default=3)
    args = ap.parse_args()
    cmd_gains(args) if args.cmd == "gains" else cmd_run(args)


if __name__ == "__main__":
    main()
