"""E71 (docs/e71_protocol.md): E52's run with background input; repeats keep R x (1 + 0.197 z), lures T x R.

    python -I scripts/e71_run.py --cond u0.07_T0.68 --r 0.8 --split evaluation --first-seed 500 --seeds 10

Writes results/e71_<split>_<cond>_R<r>.json (resumable).
"""
import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e49_support as e49  # noqa: E402
import e39_probe as p39  # noqa: E402

r47, r37 = e49.r47, e49.r37
inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
rc = inp.rc
RES = r37.RESULTS
REL = 0.197


class Background(p39.NoisyInputs):
    """E39's varied inputs with a spread of repeat keep across items, drawn from a separate generator."""

    def __init__(self, cond, split, seed, index, pairs=None):
        r = p39.R["value"]
        g = torch.Generator().manual_seed(rc.derive("e71 repeat spread", split, seed, index))
        z = torch.randn(inp.LOAD // 2, generator=g).tolist()
        self._keeps = [min(0.99, r * (1 + REL * zz)) for zz in z]
        super().__init__(cond, split, seed, index, pairs)


def install_spread():
    """Replace E39's constant repeat keep by the per-item keep, without touching its other draws."""
    src = Path(p39.__file__).read_text()
    assert "Zr[j], rep_target = near(i, r, E_rep[j])" in src
    code = compile(src.replace("Zr[j], rep_target = near(i, r, E_rep[j])",
                               "Zr[j], rep_target = near(i, getattr(self, '_keeps', [r] * half)[j], E_rep[j])"), p39.__file__, "exec")
    ns = dict(vars(p39))
    exec(code, ns)
    ns["R"] = p39.R          # the re-executed module made its own R; point it back at the one main() sets
    p39.NoisyInputs.__init__ = ns["NoisyInputs"].__init__


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cond", required=True, choices=list(r47.CONDS))
    ap.add_argument("--r", type=float, required=True)
    ap.add_argument("--split", required=True, choices=["background", "evaluation"])
    ap.add_argument("--first-seed", type=int, required=True)
    ap.add_argument("--seeds", type=int, required=True)
    ap.add_argument("--lists", type=int, default=inp.LISTS_PER_SEED)
    a = ap.parse_args()
    p39.R["value"] = a.r
    install_spread()
    inp.keep_fractions = qk.keep_recorded
    inp.ListInputs = Background
    r47.install()
    e49.install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact", "no_dg"]
    gz = json.loads(r47.gpath(a.cond.split("_")[0][1:]).read_text())
    path = RES / "e71_{}_{}_R{}.json".format(a.split, a.cond, a.r)
    rec = json.loads(path.read_text()) if path.is_file() else {"experiment": "e71", "condition": a.cond, "R": a.r, "split": a.split, "lists": []}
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
                ty = torch.tensor(out["types"])
                B = torch.tensor(out["ca3"]["intact"]["best_overlap"])
                print(a.cond, "R", a.r, a.split, seed, i, "B repeat {:.3f} lure {:.3f} foil {:.3f}".format(
                    B[ty == 0].mean().item(), B[ty == 1].mean().item(), B[ty == 2].mean().item()), "{:.0f} s".format(out["seconds"]), flush=True)


if __name__ == "__main__":
    main()
