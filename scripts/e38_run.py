"""E38 (docs/e38_protocol.md): E37's model and lists with mean lure keep at the graded
recorded ends (0.59, 0.68). Gains are E37's; background lists are E37's.

    python -I scripts/e38_run.py --cond u0.07_T0.59 --first-seed 300 --seeds 1

Lists: results/e38_evaluation_<cond>.json (resumable).
"""

import argparse
import json
import platform
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e37_run as r37  # noqa: E402

inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
RESULTS = r37.RESULTS
CONDS = ("u0.07_T0.59", "u0.07_T0.68", "u0.19_T0.59", "u0.19_T0.68")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cond", required=True, choices=CONDS)
    ap.add_argument("--first-seed", type=int, required=True)
    ap.add_argument("--seeds", type=int, required=True)
    ap.add_argument("--threads", type=int, default=3)
    a = ap.parse_args()
    inp.keep_fractions = qk.keep_recorded
    cfg, base = pr.e34.setup(a.threads)
    pr.install_read_check()
    pr.e34.ARMS[:] = r37.ARMS
    u = a.cond.split("_")[0][1:]
    r = json.loads(r37.gpath(u).read_text())
    path = RESULTS / "e38_evaluation_{}.json".format(a.cond)
    rec = json.loads(path.read_text()) if path.is_file() else {
        "experiment": "e38", "condition": a.cond, "split": "evaluation", "arms": r37.ARMS,
        "m_recall": r37.M_RECALL, "pp_ltp": r37.L_PP, "rec_ltp": r37.L_REC, "rel_sd": qk.REL_SD, "lists": [],
        "machine": platform.platform(), "torch": torch.__version__, "seconds": 0.0}
    done = {(x["seed"], x["list"]) for x in rec["lists"]}
    pairs = inp.mst_pairs()
    with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(r37.OVER)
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
                out = pr.e34.one_list(a.cond, "evaluation", seed, i, cfg, g, name, pairs)
                rec["lists"].append(out)
                rec["seconds"] += out["seconds"]
                tmp = path.with_suffix(".tmp")
                tmp.write_text(json.dumps(rec))
                tmp.replace(path)
                print(a.cond, seed, i, "{:.0f} s".format(out["seconds"]), flush=True)
    print("Wrote", path)


if __name__ == "__main__":
    main()
