"""E37 (docs/e37_protocol.md): E34's lists with lures at the recorded spread, dentate drive
at recall x0.2 and potentiation of entorhinal-to-CA3 synapses after a plateau x3.

    python -I scripts/e37_run.py gains --u 0.07
    python -I scripts/e37_run.py run --cond u0.07_T0.41 --split evaluation --first-seed 300 --seeds 10

Gains: results/e37_gains_u<u>.json. Lists: results/e37_<split>_<cond>.json (resumable).
"""

import argparse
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
import e35_probe as pr  # noqa: E402
import e36_quick as qk  # noqa: E402

fd, ci, rc, sc = pr.fd, pr.ci, pr.rc, pr.sc
RESULTS = REPO / "results"
M_RECALL, L_PP, L_REC = 0.2, 3.0, 1.78
V = {"mossy_recall": M_RECALL}
OVER = {"pp_ltp": L_PP, "rec_ltp": L_REC}
ARMS = ["intact", "no_recurrent", "no_ca3", "no_dg", "ca1_partial"]


def gpath(u):
    return RESULTS / "e37_gains_u{}.json".format(u)


def cmd_gains(a):
    cfg, base = pr.e34.setup(a.threads)
    cd = sc.cd
    t0 = time.time()
    e34g = json.loads((RESULTS / "e34_gains_u{}.json".format(a.u)).read_text())
    base2 = json.loads(json.dumps(base))
    base2["dg"]["gain"] = e34g["dg"]["gain"]
    cond0 = "u{}_T0.29".format(a.u)
    gin = cd.sw.list_inputs([(sd, inp.ListInputs(cond0, "background", sd, 0).study) for sd in range(4)], cfg)
    with pr.patched(V), cd.candidate(0.30) as s:
        s.update(OVER)
        gs = cd.sw.set_gain(s, cfg, gin, base2)
        ci.STATE["phase"] = "recall"
        sr = dict(s, ach=None, ach_recall=False)
        sr.update(mossy=s["mossy"] * M_RECALL, ffi=None if s["ffi"] is None else s["ffi"] * M_RECALL)
        gr = cd.sw.set_gain(sr, cfg, gin, base2)
        ci.STATE["phase"] = "study"
    out = {"u": a.u, "m_recall": M_RECALL, "pp_ltp": L_PP, "rec_ltp": L_REC, "dg": e34g["dg"],
           "study": gs, "recall": gr, "seconds": time.time() - t0}
    gpath(a.u).write_text(json.dumps(out, indent=1, default=str))
    print(json.dumps(out, default=str), flush=True)


def cmd_run(a):
    inp.keep_fractions = qk.keep_recorded
    cfg, base = pr.e34.setup(a.threads)
    pr.install_read_check()
    pr.e34.ARMS[:] = ARMS
    u = inp.parse(a.cond)[0]
    r = json.loads(gpath(u).read_text())
    path = RESULTS / "e37_{}_{}.json".format(a.split, a.cond)
    rec = json.loads(path.read_text()) if path.is_file() else {
        "experiment": "e37", "condition": a.cond, "split": a.split, "arms": ARMS, "m_recall": M_RECALL,
        "pp_ltp": L_PP, "rec_ltp": L_REC, "rel_sd": qk.REL_SD, "lists": [],
        "machine": platform.platform(), "torch": torch.__version__, "seconds": 0.0}
    done = {(x["seed"], x["list"]) for x in rec["lists"]}
    pairs = inp.mst_pairs()
    with pr.patched(V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(OVER)
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = r["dg"]["gain"]
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": r["study"]["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": r["recall"]["gain"]}
        for seed in range(a.first_seed, a.first_seed + a.seeds):
            for i in range(inp.LISTS_PER_SEED):
                if (seed, i) in done:
                    continue
                out = pr.e34.one_list(a.cond, a.split, seed, i, cfg, g, name, pairs)
                rec["lists"].append(out)
                rec["seconds"] += out["seconds"]
                tmp = path.with_suffix(".tmp")
                tmp.write_text(json.dumps(rec))
                tmp.replace(path)
                print(a.cond, a.split, seed, i, "{:.0f} s".format(out["seconds"]), flush=True)
    print("Wrote", path)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("gains")
    g.add_argument("--u", required=True, choices=["0.07", "0.19"])
    g.add_argument("--threads", type=int, default=3)
    r = sub.add_parser("run")
    r.add_argument("--cond", required=True, choices=inp.CONDITIONS)
    r.add_argument("--split", required=True, choices=["background", "evaluation"])
    r.add_argument("--first-seed", type=int, required=True)
    r.add_argument("--seeds", type=int, required=True)
    r.add_argument("--threads", type=int, default=3)
    a = ap.parse_args()
    cmd_gains(a) if a.cmd == "gains" else cmd_run(a)


if __name__ == "__main__":
    main()
