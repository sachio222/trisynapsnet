"""E78 (docs/e78_protocol.md): recall from silence with the inhibition gain fitted on recall to 68 joined cells.

Runs one list per level with E77's silent start, keeps each recall-window
dynamics call, then reruns only that window for each gain multiplier m.

    python -I scripts/e78_gain.py [u0.07_T0.68 [u0.19_T0.68]]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e66_completion as e66  # noqa: E402

torch, fd, pr, sc, ci, inp, qk, r47, r37 = e66.torch, e66.fd, e66.pr, e66.sc, e66.ci, e66.inp, e66.qk, e66.r47, e66.r37
CAP = e66.CAP
DYN = ci._step   # the model's dynamics, before any hook
CALLS = {"start": 0}
KEEP = []
TARGET = 68   # fd.target_count of the study target, the stored pattern size (E77: 67.9, 67.7)


def silent_start(self, E, iters=60):
    CALLS["start"] += 1
    return fd.State(torch.zeros_like(E))


def install():
    e66.install()
    hooked = ci._step

    def step_dynamics(state, ext, rec, fire, n_steps, **kw):
        if CAP.get("live") and kw.get("step0", 0) == 0 and n_steps == fd.steps_of(fd.RECALL_WINDOW_MS):
            KEEP.append((ext, rec, fire, n_steps, dict(kw)))
        return hooked(state, ext, rec, fire, n_steps, **kw)

    ci._step = step_dynamics
    ci._start = silent_start


def window(m):
    joined = []
    for ext, rec, fire, n, kw in KEEP:
        g0 = fire.gain
        fire.gain = g0 * m
        try:
            res = DYN(fd.State(torch.zeros_like(ext)), ext, rec, fire, n, **kw)
        finally:
            fire.gain = g0
        joined.append(res[3].float())
    return torch.cat(joined)


def main():
    conds = sys.argv[1:] or ["u0.07_T0.68", "u0.19_T0.68"]
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    path = r37.RESULTS / "e78_gain.json"
    res = json.loads(path.read_text()) if path.is_file() else {}
    for cond in conds:
        CAP.clear()
        KEEP.clear()
        CALLS["start"] = 0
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
            assert CALLS["start"] > 0 and KEEP, "silent start or capture missing"
            stored = (CAP["mem"].stored > 0).float()
            ty, src = torch.tensor(out["types"]), torch.tensor(out["paired"])
            rep = (ty == 0) & (src >= 0)
            j1 = window(1.0)
            # sanity: m 1 must reproduce E77 (repeats joined 41.9 and 44.5)
            print(cond, "m 1 repeats joined %.1f" % j1.sum(1)[rep].mean().item(), flush=True)
            lo, hi, trace, mid = 0.0, 1.0, [], 1.0
            assert j1.sum(1).mean().item() < TARGET, "already above target at m 1"
            for _ in range(20):
                mid = 0.5 * (lo + hi)
                n = window(mid).sum(1).mean().item()
                trace.append((round(mid, 4), round(n, 1)))
                if abs(n - TARGET) <= 1.0:
                    break
                lo, hi = (lo, mid) if n < TARGET else (mid, hi)
            m = mid
            J = window(m)
        n_j = J.sum(1)
        exact = ((J[rep] * stored[src[rep]]).sum(1) / stored[src[rep]].sum(1)).mean().item()
        share = ((J[rep] * stored[src[rep]]).sum(1) / n_j[rep].clamp_min(1)).mean().item()
        row = {"m": round(m, 4), "gain_in_force_at_m1": float(KEEP[0][2].gain), "bisection": trace,
               "joined_all_items_m1": round(j1.sum(1).mean().item(), 1),
               "joined_all_items": round(n_j.mean().item(), 1), "joined_repeats": round(n_j[rep].mean().item(), 1),
               "exact_copy_overlap": round(exact, 3), "stored_share_of_joined": round(share, 3)}
        res[cond] = row
        print(cond, json.dumps(row), flush=True)
        path.write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
