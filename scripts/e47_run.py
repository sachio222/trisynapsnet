"""E47 (docs/e47_protocol.md): E38's model with 3,750 perforant synapses per CA3 cell and the measured
perforant potentiation x1.567.

    python -I scripts/e47_run.py gains --u 0.07
    python -I scripts/e47_run.py run --cond u0.07_T0.59 --split evaluation --first-seed 300 --seeds 1

Gains: results/e47_gains_u<u>.json. Lists: results/e47_<split>_<cond>.json (resumable).
"""

import argparse
import json
import platform
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e37_run as r37  # noqa: E402

inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
rc = inp.rc
RESULTS = r37.RESULTS
PP_DEGREE, L_PP = 3750, 1.567
OVER = {"pp_ltp": L_PP, "rec_ltp": r37.L_REC}
CONDS = ("u0.07_T0.59", "u0.07_T0.68", "u0.19_T0.59", "u0.19_T0.68")


def install():
    wire0 = rc.wire_perforant

    def wire(n, ec_dim, seed, share=None, block=256):
        return wire0(n, ec_dim, seed, share=PP_DEGREE / ec_dim, block=block)

    rc.wire_perforant = wire


def gpath(u):
    return RESULTS / "e47_gains_u{}.json".format(u)


def cmd_gains(a):
    cfg, base = pr.e34.setup(a.threads)
    cd = sc.cd
    t0 = time.time()
    e34g = json.loads((RESULTS / "e34_gains_u{}.json".format(a.u)).read_text())
    base2 = json.loads(json.dumps(base))
    base2["dg"]["gain"] = e34g["dg"]["gain"]
    cond0 = "u{}_T0.29".format(a.u)
    gin = cd.sw.list_inputs([(sd, inp.ListInputs(cond0, "background", sd, 0).study) for sd in range(4)], cfg)
    with pr.patched(r37.V), cd.candidate(0.30) as s:
        s.update(OVER)
        gs = cd.sw.set_gain(s, cfg, gin, base2)
        ci.STATE["phase"] = "recall"
        sr = dict(s, ach=None, ach_recall=False)
        sr.update(mossy=s["mossy"] * r37.M_RECALL, ffi=None if s["ffi"] is None else s["ffi"] * r37.M_RECALL)
        gr = cd.sw.set_gain(sr, cfg, gin, base2)
        ci.STATE["phase"] = "study"
    out = {"u": a.u, "pp_degree": PP_DEGREE, "m_recall": r37.M_RECALL, "pp_ltp": L_PP, "rec_ltp": r37.L_REC,
           "dg": e34g["dg"], "study": gs, "recall": gr, "seconds": time.time() - t0}
    gpath(a.u).write_text(json.dumps(out, indent=1, default=str))
    print(json.dumps(out, default=str), flush=True)


def cmd_run(a):
    inp.keep_fractions = qk.keep_recorded
    cfg, base = pr.e34.setup(a.threads)
    pr.install_read_check()
    pr.e34.ARMS[:] = r37.ARMS
    u = a.cond.split("_")[0][1:]
    r = json.loads(gpath(u).read_text())
    path = RESULTS / "e47_{}_{}.json".format(a.split, a.cond)
    rec = json.loads(path.read_text()) if path.is_file() else {
        "experiment": "e47", "condition": a.cond, "split": a.split, "arms": r37.ARMS, "pp_degree": PP_DEGREE,
        "m_recall": r37.M_RECALL, "pp_ltp": L_PP, "rec_ltp": r37.L_REC, "rel_sd": qk.REL_SD, "lists": [],
        "machine": platform.platform(), "torch": torch.__version__, "seconds": 0.0}
    done = {(x["seed"], x["list"]) for x in rec["lists"]}
    pairs = inp.mst_pairs()
    with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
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
    r.add_argument("--cond", required=True, choices=CONDS)
    r.add_argument("--split", required=True, choices=["background", "evaluation"])
    r.add_argument("--first-seed", type=int, required=True)
    r.add_argument("--seeds", type=int, required=True)
    r.add_argument("--threads", type=int, default=3)
    a = ap.parse_args()
    install()
    cmd_gains(a) if a.cmd == "gains" else cmd_run(a)


if __name__ == "__main__":
    main()
