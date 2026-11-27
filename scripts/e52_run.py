"""E52 (docs/e52_protocol.md): E49's support signal and CA3 overlaps on background and unseen evaluation lists.

    python -I scripts/e52_run.py --cond u0.07_T0.68 --split evaluation --first-seed 400 --seeds 10

Writes results/e52_<split>_<cond>.json (resumable).
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e49_support as e49  # noqa: E402

r47, r37 = e49.r47, e49.r37
inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
RES = r37.RESULTS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cond", required=True, choices=["u0.07_T0.68", "u0.19_T0.68"])
    ap.add_argument("--split", required=True, choices=["background", "evaluation"])
    ap.add_argument("--first-seed", type=int, required=True)
    ap.add_argument("--seeds", type=int, required=True)
    ap.add_argument("--lists", type=int, default=inp.LISTS_PER_SEED)
    a = ap.parse_args()
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e49.install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact", "no_dg"]
    gz = json.loads(r47.gpath(a.cond.split("_")[0][1:]).read_text())
    path = RES / "e52_{}_{}.json".format(a.split, a.cond)
    rec = json.loads(path.read_text()) if path.is_file() else {"experiment": "e52", "condition": a.cond, "split": a.split, "lists": []}
    done = {(x["seed"], x["list"]) for x in rec["lists"]}
    with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(r47.OVER)
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = gz["dg"]["gain"]
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": gz["study"]["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
        for seed in range(a.first_seed, a.first_seed + a.seeds):
            for i in range(a.lists):
                if (seed, i) in done:
                    continue
                e49.CAP.clear()
                out = pr.e34.one_list(a.cond, a.split, seed, i, cfg, g, name, inp.mst_pairs())
                row = {"seed": seed, "list": i, "types": out["types"], "bins": out["bins"], "T": out["T"], "seconds": out["seconds"]}
                for arm, c in e49.CAP.items():
                    row[arm] = {"support": c["support"], "pairs": c["pairs"], "best_overlap": out["ca3"][arm]["best_overlap"]}
                rec["lists"].append(row)
                tmp = path.with_suffix(".tmp")
                tmp.write_text(json.dumps(rec))
                tmp.replace(path)
                print(a.cond, a.split, seed, i, "{:.0f} s".format(out["seconds"]), flush=True)


if __name__ == "__main__":
    main()
