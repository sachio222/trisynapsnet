"""E54 (docs/e54_protocol.md): a random half of the granule cells silenced at study and test.

    python -I scripts/e54_run.py --cond u0.07_T0.68 --split evaluation --first-seed 400 --seeds 1

Writes results/e54_<split>_<cond>.json (resumable).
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
LOSS = 0.5
LOG = {}


def install_loss():
    dg0 = fd.dg_responses

    def dg_responses(s, drive_study, drive_test, gains, cfg):
        n = drive_study.shape[-1]
        g = torch.Generator().manual_seed(5400 + n)
        alive = (torch.rand(n, generator=g) >= LOSS).float()
        study, test = dg0(s, drive_study * alive, drive_test * alive, gains, cfg)
        study, test = study * alive, test * alive
        LOG["alive"] = int(alive.sum().item())
        LOG["active_study"] = (study > 0).float().sum(-1).mean().item()
        LOG["active_test"] = (test > 0).float().sum(-1).mean().item()
        return study, test

    fd.dg_responses = dg_responses


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cond", required=True, choices=list(r47.CONDS))
    ap.add_argument("--split", required=True, choices=["background", "evaluation"])
    ap.add_argument("--first-seed", type=int, required=True)
    ap.add_argument("--seeds", type=int, required=True)
    ap.add_argument("--lists", type=int, default=inp.LISTS_PER_SEED)
    a = ap.parse_args()
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e49.install()
    install_loss()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    gz = json.loads(r47.gpath(a.cond.split("_")[0][1:]).read_text())
    path = RES / "e54_{}_{}.json".format(a.split, a.cond)
    rec = json.loads(path.read_text()) if path.is_file() else {"experiment": "e54", "condition": a.cond, "split": a.split, "loss": LOSS, "lists": []}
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
                LOG.clear()
                out = pr.e34.one_list(a.cond, a.split, seed, i, cfg, g, name, inp.mst_pairs())
                c = e49.CAP["intact"]
                src = torch.tensor(out["paired"])
                f = torch.full((len(src),), -1.0)
                has = src >= 0
                f[has] = (c["A"][has] * c["stored"][src[has]]).sum(1) / c["A"][has].sum(1).clamp_min(1)
                row = {"seed": seed, "list": i, "types": out["types"], "bins": out["bins"], "T": out["T"],
                       "seconds": out["seconds"], "dg": dict(LOG),
                       "intact": {"support": c["support"], "pairs": c["pairs"], "f": f.tolist(),
                                  "best_overlap": out["ca3"]["intact"]["best_overlap"]}}
                rec["lists"].append(row)
                tmp = path.with_suffix(".tmp")
                tmp.write_text(json.dumps(rec))
                tmp.replace(path)
                ty = torch.tensor(out["types"])
                x, bo = torch.tensor(c["support"]), torch.tensor(row["intact"]["best_overlap"])
                print(a.cond, a.split, seed, i, "dg", LOG, " ".join("{} sup {:.3f} f {:.2f} B {:.3f}".format(
                    nm, x[ty == t].mean().item(), f[ty == t].mean().item(), bo[ty == t].mean().item())
                    for t, nm in ((0, "repeat"), (1, "lure"), (2, "foil"))), "{:.0f} s".format(out["seconds"]), flush=True)


if __name__ == "__main__":
    main()
