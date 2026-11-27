"""E49 (docs/e49_protocol.md): recurrent support among the CA3 cells a test item's mossy input selects.

    python -I scripts/e49_support.py --cond u0.07_T0.68 --lists 1

Writes results/e49_support_<cond>.json (resumable).
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e47_run as r47  # noqa: E402

r37 = r47.r37
inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
from trisynapsnet import modules  # noqa: E402

RES = r37.RESULTS
CAP = {}


def support(P, S, A):
    n = P.shape[0]
    C = torch.ones(n, n) if S is None else (S > 0).float()
    C = C.clone().fill_diagonal_(0.0)
    Pb = (P > 0).float() * C
    num = ((A @ Pb) * A).sum(1)
    den = ((A @ C) * A).sum(1)
    return (num / den.clamp_min(1)).tolist(), den.tolist()


def install():
    rec0 = pr.ci._recall

    def recall(mem, codes, condition, study, a_, W, block=128, pp_codes=None):
        if a_ in ("intact", "no_dg"):
            s = fd.SETTINGS[condition]
            if a_ == "intact":
                A = (study.dg_pattern > 0).float()
            else:
                pp = fd.perforant_input(mem.pp, codes if pp_codes is None else pp_codes, s["naive"], s["pp_ltp"])
                A = (modules.kwta(pp.float(), study.k) > 0).float()
            sup, den = support(mem.ca3.W, mem.S, A)
            CAP[a_] = {"support": sup, "pairs": den, "A": A, "stored": (mem.stored > 0).float()}
        return rec0(mem, codes, condition, study, a_, W, block=block, pp_codes=pp_codes)

    pr.ci._recall = recall


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cond", required=True, choices=r47.CONDS)
    ap.add_argument("--lists", type=int, default=4)
    a = ap.parse_args()
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact", "no_dg"]
    u = a.cond.split("_")[0][1:]
    gz = json.loads(r47.gpath(u).read_text())
    path = RES / "e49_support_{}.json".format(a.cond)
    rec = json.loads(path.read_text()) if path.is_file() else {"experiment": "e49", "condition": a.cond, "lists": []}
    done = {x["list"] for x in rec["lists"]}
    with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(r47.OVER)
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = gz["dg"]["gain"]
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": gz["study"]["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
        for i in range(a.lists):
            if i in done:
                continue
            CAP.clear()
            out = pr.e34.one_list(a.cond, "evaluation", 300, i, cfg, g, name, inp.mst_pairs())
            src = torch.tensor(out["paired"])
            row = {"list": i, "types": out["types"], "bins": out["bins"], "seconds": out["seconds"]}
            for arm, c in CAP.items():
                f = torch.full((len(src),), -1.0)
                has = src >= 0
                f[has] = (c["A"][has] * c["stored"][src[has]]).sum(1) / c["A"][has].sum(1).clamp_min(1)
                row[arm] = {"support": c["support"], "pairs": c["pairs"], "f": f.tolist(),
                            "best_overlap": out["ca3"][arm]["best_overlap"]}
            rec["lists"].append(row)
            path.write_text(json.dumps(rec))
            ty = torch.tensor(out["types"])
            for arm in CAP:
                x, ff = torch.tensor(row[arm]["support"]), torch.tensor(row[arm]["f"])
                print(a.cond, "list", i, arm, " ".join("{} support {:.3f} sd {:.3f} f {:.2f}".format(
                    nm, x[ty == t].mean().item(), x[ty == t].std().item(), ff[ty == t].mean().item())
                    for t, nm in ((0, "repeat"), (1, "lure"), (2, "foil"))),
                    "pairs {:.0f}".format(torch.tensor(row[arm]["pairs"]).mean().item()), "{:.0f} s".format(out["seconds"]), flush=True)


if __name__ == "__main__":
    main()
