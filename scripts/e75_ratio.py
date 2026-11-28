"""E75 (docs/e75_protocol.md): do the recall dynamics choose cells by input relative to each cell's rheobase?

Reuses E74's hook; saves the captured tensors to the path in argv[1] (local,
not committed) so later links need only arithmetic.

    python -I scripts/e75_ratio.py <capture folder>
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e74_output as e74  # noqa: E402

e66 = e74.e66
torch, fd, pr, sc, ci, inp, qk, r47, r37 = e66.torch, e66.fd, e66.pr, e66.sc, e66.ci, e66.inp, e66.qk, e66.r47, e66.r37
CAP, OUT, top, FAC = e66.CAP, e74.OUT, e66.top, e66.FAC
QS = [-50.0, -10.0, -5.0, -2.0, -1.0, -0.5, 0.0, 0.25, 0.5, 0.75, 0.9]


def topk_rows(score, ks):
    a = torch.zeros_like(score)
    for i, k in enumerate(ks):
        if k > 0:
            a[i, score[i].topk(k).indices] = 1.0
    return a


def main():
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=True)
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e74.install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    res = {}
    for cond in ("u0.07_T0.68", "u0.19_T0.68"):
        CAP.clear()
        OUT.clear()
        gz = json.loads(r47.gpath(cond.split("_")[0][1:]).read_text())
        with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
            s.update(r47.OVER)
            g = sc.gains_for(name, base)
            g["dg"]["gain"] = gz["dg"]["gain"]
            for key in (name, ci.NAME, fd.gain_name(name)):
                g["ca3"][key] = {"gain": gz["study"]["gain"]}
            for key in (name, ci.NAME, fd.recall_name(name)):
                g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
            out = pr.e34.one_list(cond, "background", 0, 0, cfg, g, name, inp.mst_pairs())
        blocks = [b[2:] for b in CAP["blocks"] if b[0] == 0 and b[1] == fd.steps_of(fd.RECALL_WINDOW_MS)]
        cap = {
            "ext": torch.cat([b[0] for b in blocks]), "mossy": torch.cat([b[1] for b in blocks]),
            "single": torch.cat([b[2] for b in blocks]), "ffi": torch.cat([b[3] for b in blocks]),
            "theta": CAP["study"].theta.float(), "thorny": CAP["study"].thorny.bool(),
            "joined": torch.cat(OUT["joined"]), "spikes": torch.cat(OUT["spikes"]),
            "stored": (CAP["mem"].stored > 0).float(), "S": CAP["mem"].S, "W": CAP["W"].float(),
            "types": torch.tensor(out["types"]), "paired": torch.tensor(out["paired"]), "T": torch.tensor(out["T"]),
        }
        torch.save(cap, folder / "e75_capture_{}.pt".format(cond))
        I = cap["ext"] + cap["mossy"] * FAC + cap["single"] - cap["ffi"]
        th, thorny, joined, stored = cap["theta"], cap["thorny"], cap["joined"], cap["stored"]
        ty, src = cap["types"], cap["paired"]
        rep = (ty == 0) & (src >= 0)
        jt = joined * thorny.float()[None, :]
        ks = jt.sum(1).long().tolist()
        It = I[:, thorny]
        c = (It.std(1) / It.mean(1).clamp_min(1e-9))
        med = It.median(1).values

        def agree(a):
            return ((a * jt).sum(1) / jt.sum(1).clamp_min(1))[rep].mean().item()

        def own(a):
            return ((a[rep] * stored[src[rep]]).sum(1) / stored[src[rep]].sum(1)).mean().item()

        row = {"cv_input_thorny": round(c[rep].mean().item(), 3), "median_input_over_median_rheobase": round((med / th[thorny].median()).mean().item(), 2),
               "dynamics_exact": round(own(joined), 3)}
        neg = torch.full_like(I, -1e9)
        diff = torch.where(thorny[None, :], I - th[None, :], neg)
        a = topk_rows(diff, ks)
        row["input_minus_rheobase"] = {"agree": round(agree(a), 3), "exact": round(own(a), 3)}
        grid = {}
        for q in QS:
            score = torch.where(thorny[None, :], (I - q * med[:, None]) / th[None, :], neg)
            a = topk_rows(score, ks)
            grid[str(q)] = {"agree": round(agree(a), 3), "exact": round(own(a), 3)}
        row["ratio_grid"] = grid
        best = max(grid, key=lambda q: grid[q]["agree"])
        row["best_q"] = float(best)
        row["best"] = grid[best]
        res[cond] = row
        print(cond, json.dumps(row), flush=True)
    (r37.RESULTS / "e75_ratio.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
