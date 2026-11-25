"""E41 model probe (not a protocol run): without the dentate gyrus, does CA3 pull lures onto
their sources' stored patterns if more of each pattern's recurrent pairs are potentiated?

E38's model, no-DG arm only, overlap 0.07, lure keep 0.68. At recall the recurrent weights are
replaced: connected pairs inside a stored pattern that are not yet potentiated are potentiated
(x1.78, the model's recurrent factor) with probability chosen so a share q of them is potentiated.
The model's own dynamics then run. Read: B (largest overlap of CA3's final state with any stored
pattern) for repeats, lures and foils, against E40's intact "old" level (0.360) and "new" level
(0.103) at this overlap.

    python -I scripts/e41_probe.py --q 0 0.8 1.0 --lists 2

Writes results/e41_probe.json.
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e37_run as r37  # noqa: E402
import e38_run as r38  # noqa: E402

inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
RES = r37.RESULTS
COND = "u0.07_T0.68"
OLD, NEW = 0.360, 0.103
BASE = torch.tensor([1.5, 2.0, 2.375, 2.875])
Q = {"q": 0.0, "log": [], "pp": 1.0}


def install():
    rec0 = pr.ci._recall

    def recall(mem, codes, condition, study, arm, W, block=128, pp_codes=None):
        if arm in Q.get("arms", ("no_dg",)) and Q["q"] > 0:
            S = (mem.stored > 0).float()
            n = W.shape[0]
            within = torch.zeros(n, n, dtype=torch.bool)
            for pt in S:
                idx = pt.nonzero().flatten()
                within[idx[:, None], idx[None, :]] = True
            within.fill_diagonal_(False)
            base = (W[..., None] - BASE).abs().min(dim=-1).values < 1e-4
            cand = within & (W > 0) & base
            pot = within & (W > 0) & ~base
            q0 = pot.sum().item() / max(1, (cand | pot).sum().item())
            add = cand & (torch.rand(n, n, generator=torch.Generator().manual_seed(1)) < max(0.0, (Q["q"] - q0) / (1 - q0)))
            W = W.clone()
            W[add] = W[add] * 1.78
            Q["log"].append({"q_before": q0, "q_after": (pot | add).sum().item() / max(1, (cand | pot).sum().item())})
        if arm != "no_dg" or Q["pp"] == 1.0:
            return rec0(mem, codes, condition, study, arm, W, block=block, pp_codes=pp_codes)
        pi0 = fd.perforant_input
        fd.perforant_input = lambda *x, **y: pi0(*x, **y) * Q["pp"]
        try:
            return rec0(mem, codes, condition, study, arm, W, block=block, pp_codes=pp_codes)
        finally:
            fd.perforant_input = pi0

    pr.ci._recall = recall


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=float, nargs="+", required=True)
    ap.add_argument("--lists", type=int, default=2)
    ap.add_argument("--pp", type=float, nargs="+", default=[1.0])
    a = ap.parse_args()
    inp.keep_fractions = qk.keep_recorded
    install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["no_dg"]
    gz = json.loads(r37.gpath("0.07").read_text())
    res = {"cond": COND, "old_level": OLD, "new_level": NEW, "rows": []}
    with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(r37.OVER)
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = gz["dg"]["gain"]
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": gz["study"]["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
        pairs = inp.mst_pairs()
        for q, ppf in [(q, f) for f in a.pp for q in a.q]:
            Q["q"], Q["log"], Q["pp"] = q, [], ppf
            ls = [pr.e34.one_list(COND, "evaluation", 300, i, cfg, g, name, pairs) for i in range(a.lists)]
            cat = lambda f: np.array(sum([list(f(x)) for x in ls], []), dtype=float)
            ty = cat(lambda x: x["types"])
            b = cat(lambda x: [0.0 if v != v else v for v in x["ca3"]["no_dg"]["best_overlap"]])
            ph = cat(lambda x: [np.nan if v != v else v for v in x["ca3"]["no_dg"]["phi_paired"]])
            row = {"q": q, "pp_factor": ppf, "potentiation_log": Q["log"][:2]}
            fc = cat(lambda x: x["ca3"]["no_dg"]["final_cells"])
            row["final_cells_median"] = [float(np.median(fc[ty == t])) for t in (0, 1, 2)]
            for t, nm in ((0, "repeat"), (1, "lure"), (2, "foil")):
                m = ty == t
                row[nm] = {"B_median": float(np.median(b[m])), "above_old": float(np.mean(b[m] > OLD)),
                           "above_new": float(np.mean(b[m] > NEW)), "own_phi": float(np.nanmean(ph[m])) if t < 2 else None}
            res["rows"].append(row)
            print("perforant x{} final cells {}; ".format(ppf, row["final_cells_median"]) + "q {} (share before {}): B median rep/lure/foil {:.2f}/{:.2f}/{:.2f}; above 'old' level {:.2f}/{:.2f}/{:.2f}; "
                  "above 'new' {:.2f}/{:.2f}/{:.2f}; own-pattern phi rep {:.2f} lure {:.2f}".format(
                      q, [round(x["q_before"], 2) for x in Q["log"][:1]], row["repeat"]["B_median"], row["lure"]["B_median"],
                      row["foil"]["B_median"], row["repeat"]["above_old"], row["lure"]["above_old"], row["foil"]["above_old"],
                      row["repeat"]["above_new"], row["lure"]["above_new"], row["foil"]["above_new"],
                      row["repeat"]["own_phi"], row["lure"]["own_phi"]), flush=True)
            (RES / "e41_probe.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
