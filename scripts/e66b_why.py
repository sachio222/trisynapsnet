"""E66b: why recurrent input in E66 never helps completion. Same inputs as scripts/e66_completion.py, k = 68.

Modes: as built; thorny cells only compete; each cell's expected recurrent input
from the unpotentiated wiring removed (its in-degree, at the number of cells
active); both. Also reported: share of the final active cells that are athorny.

    python -I scripts/e66b_why.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e66_completion as e66  # noqa: E402

torch, fd, pr, sc, ci, inp, qk, r47, r37 = e66.torch, e66.fd, e66.pr, e66.sc, e66.ci, e66.inp, e66.qk, e66.r47, e66.r37
CAP, top, BINS = e66.CAP, e66.top, e66.BINS
KEYS = [(m, u) for m in (1.0, 4.0) for u in (0.0, 1.0, 2.0, 4.0)]
MODES = ["as_built", "thorny_only", "in_degree_removed", "both"]


def main():
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e66.install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    res = {}
    for cond in ("u0.07_T0.68",):
        acc = {(md, key): {"lure": [], "rep": [], "exact": [], "foil": [], "athorny": []} for md in MODES for key in KEYS}
        gz = json.loads(r47.gpath(cond.split("_")[0][1:]).read_text())
        for i in range(e66.LISTS):
            CAP.clear()
            with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
                s.update(r47.OVER)
                g = sc.gains_for(name, base)
                g["dg"]["gain"] = gz["dg"]["gain"]
                for key in (name, ci.NAME, fd.gain_name(name)):
                    g["ca3"][key] = {"gain": gz["study"]["gain"]}
                for key in (name, ci.NAME, fd.recall_name(name)):
                    g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
                out = pr.e34.one_list(cond, "background", 0, i, cfg, g, name, inp.mst_pairs())
            blocks = [b[2:] for b in CAP["blocks"] if b[0] == 0 and b[1] == fd.steps_of(fd.RECALL_WINDOW_MS)]
            ext = torch.cat([b[0] for b in blocks])
            mo = torch.cat([b[1] * e66.FAC + b[2] - b[3] for b in blocks])
            thorny = CAP["study"].thorny.bool()
            ff0 = ext + mo - CAP["study"].theta.float()[None, :]
            W, W0 = CAP["W"].float(), CAP["W0"].float()
            indeg = W0.sum(0) / W0.shape[0]
            stored = (CAP["mem"].stored > 0).float()
            ty, src, T = torch.tensor(out["types"]), torch.tensor(out["paired"]), torch.tensor(out["T"])
            has = src >= 0
            for md in MODES:
                ff = ff0.clone()
                if md in ("thorny_only", "both"):
                    ff[:, ~thorny] = -1e9
                for (m, u) in KEYS:
                    Wm = W0 + m * (W - W0)
                    a = top(ff, 68)
                    for _ in range(e66.ROUNDS):
                        r = a @ Wm
                        if md in ("in_degree_removed", "both"):
                            r = r - a.sum(1, keepdim=True) * indeg[None, :]
                        a = top(ff + u * r, 68)
                    own = torch.full((len(ty),), -1.0)
                    own[has] = (a[has] * stored[src[has]]).sum(1) / stored[src[has]].sum(1)
                    d = acc[(md, (m, u))]
                    d["lure"] += own[(ty == 1) & (T >= 0.6) & (T < 0.7)].tolist()
                    d["rep"] += own[(ty == 1) & (T >= 0.76) & (T < 0.84)].tolist()
                    d["exact"] += own[ty == 0].tolist()
                    d["foil"] += ((a[ty == 2] @ stored.T) / stored.sum(1)[None, :]).max(1).values.tolist()
                    d["athorny"] += ((a * (~thorny).float()[None, :]).sum(1) / 68).tolist()
            print(cond, "list", i, flush=True)
        mean = lambda x: round(sum(x) / max(len(x), 1), 3)
        rows = []
        for md in MODES:
            for (m, u) in KEYS:
                d = {k: mean(v) for k, v in acc[(md, (m, u))].items()}
                rows.append({"mode": md, "m": m, "u": u, **d})
                print(cond, "{:18s} m {:.0f} u {:.0f} | lure {:.2f} repeat {:.2f} exact {:.2f} foil {:.2f} | athorny share {:.2f}".format(
                    md, m, u, d["lure"], d["rep"], d["exact"], d["foil"], d["athorny"]), flush=True)
        res[cond] = rows
    (r37.RESULTS / "e66b_why.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
