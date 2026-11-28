"""E81 (docs/e81_protocol.md): recorded one-viewing strengthening in the model's recall dynamics, n 68 and 430.

One list per overlap level is run with E77's silent start and E78's hook, which
keeps every recall-window dynamics call. The kept calls are rerun with the
recurrent weights rebuilt per arm, at 3,400 cells and at a 21,500-cell copy
(each new cell copies one model cell's inputs and properties; wiring drawn anew
by the model's rule). The recall gain is bisected per arm so 2% of cells join.

    python -I scripts/e81_dynamics.py            # full
    python -I scripts/e81_dynamics.py quick      # sanity only: captured weights at 3,400, u0.07
"""
import copy
import json
import math
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e72_binding as b72  # noqa: E402
import e78_gain as e78  # noqa: E402

torch, fd, pr, sc, ci, inp, qk, r47, r37 = e78.torch, e78.fd, e78.pr, e78.sc, e78.ci, e78.inp, e78.qk, e78.r47, e78.r37
CAP, KEEP, DYN = e78.CAP, e78.KEEP, e78.DYN
SIZES = (3400, 21500)
TS = (0.23, 0.29, 0.74)
OUT = r37.RESULTS / "e81_dynamics.json"
E78 = {"u0.07_T0.68": 0.463, "u0.19_T0.68": 0.422}


def cols(x, idx, n0):
    if torch.is_tensor(x) and x.dim() >= 1 and x.shape[-1] == n0:
        return x[..., idx].clone()
    return x


def scaled_calls(idx, n0, W, factor):
    rec = fd.DenseRecurrent((W * factor).contiguous())
    calls = []
    for ext, _, fire, n, kw in KEEP:
        cells = copy.copy(fire.cells)
        for k, v in list(vars(cells).items()):
            setattr(cells, k, cols(v, idx, n0))
        f2 = fd.Fire(gain=fire.gain, cells=cells, k=fire.k)
        calls.append((cols(ext, idx, n0), rec, f2, n, {k: cols(v, idx, n0) for k, v in kw.items()}))
    return calls


def window(calls, m):
    joined = []
    for ext, rec, fire, n, kw in calls:
        g0 = fire.gain
        fire.gain = g0 * m
        try:
            res = DYN(fd.State(torch.zeros_like(ext)), ext, rec, fire, n, **kw)
        finally:
            fire.gain = g0
        joined.append(res[3].float())
    return torch.cat(joined)


def fit(calls, target):
    """Bisect the gain multiplier so the mean number of joined cells is the target."""
    trace = []
    j0 = window(calls, 0.0).sum(1).mean().item()
    trace.append((0.0, round(j0, 1)))
    if j0 <= target:
        return 0.0, trace
    lo, hi = 0.0, 1.0
    while window(calls, hi).sum(1).mean().item() > target:
        lo, hi = hi, hi * 2
    mid = hi
    for _ in range(16):
        mid = 0.5 * (lo + hi)
        n = window(calls, mid).sum(1).mean().item()
        trace.append((round(mid, 4), round(n, 1)))
        if abs(n - target) <= max(1.0, 0.015 * target):
            break
        lo, hi = (lo, mid) if n < target else (mid, hi)
    return mid, trace


def separation(W, stored, thorny):
    X = stored @ W
    ds = []
    for j in range(stored.shape[0]):
        m = stored[j] > 0
        inm, out = m & thorny, (~m) & thorny
        ds.append(((X[j, inm].mean() - X[j, out].mean()) / X[j, out].std()).item())
    return sum(ds) / len(ds)


def weights(arm, S, stored, gen, ltp):
    W0 = (S * fd.REC_BASE).fill_diagonal_(0.0)
    if arm == "none":
        return torch.zeros_like(S)
    if arm == "control":
        P = b72.rebuild(stored, (S > 0).float(), 0.30, 0.0785, gen)
        return (W0 + (P * S) * ((ltp - 1.0) * fd.REC_BASE)).fill_diagonal_(0.0)
    T = float(arm)
    co = ((stored.T @ stored) > 0).float()
    return (W0 + (co * S) * (T * fd.REC_BASE)).fill_diagonal_(0.0)


def main():
    quick = "quick" in sys.argv[1:]
    conds = ["u0.07_T0.68"] if quick else ["u0.07_T0.68", "u0.19_T0.68"]
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e78.install()
    cfg, base = pr.e34.setup(3)
    torch.set_num_threads(8)
    pr.e34.ARMS[:] = ["intact"]
    res = json.loads(OUT.read_text()) if OUT.is_file() and not quick else {}
    for cond in conds:
        CAP.clear()
        KEEP.clear()
        e78.CALLS["start"] = 0
        gz = json.loads(r47.gpath(cond.split("_")[0][1:]).read_text())
        with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
            s.update(r47.OVER)
            rates, ltp = s["rates"], s["rec_ltp"]
            g = sc.gains_for(name, base)
            g["dg"]["gain"] = gz["dg"]["gain"]
            for key in (name, ci.NAME, fd.gain_name(name)):
                g["ca3"][key] = {"gain": gz["study"]["gain"]}
            for key in (name, ci.NAME, fd.recall_name(name)):
                g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
            out = pr.e34.one_list(cond, "background", 0, 0, cfg, g, name, inp.mst_pairs())
        assert e78.CALLS["start"] > 0 and KEEP, "silent start or capture missing"
        mem = CAP["mem"]
        S0, Wcap = mem.S.float(), CAP["W"].float()
        stored0 = (mem.stored > 0).float()
        thorny0 = CAP["study"].thorny.bool().reshape(-1)
        n0 = S0.shape[0]
        Wrec = KEEP[0][1].W.float()
        nz = Wcap > 0
        factor = (Wrec[nz] / Wcap[nz]).mean().item()
        spread = (Wrec[nz] / Wcap[nz]).std().item()
        print(cond, "rec type", type(KEEP[0][1]).__name__, "dynamics weight / recall weight %.4f (sd %.2g)" % (factor, spread), flush=True)
        ty, src = torch.tensor(out["types"]), torch.tensor(out["paired"])
        rep, foil = (ty == 0) & (src >= 0), ty == 2
        row = res.setdefault(cond, {})
        sizes = (3400,) if quick else SIZES
        for N in sizes:
            gen = torch.Generator().manual_seed(81)
            if N == n0:
                idx = torch.arange(n0)
                S, thorny = S0, thorny0
            else:
                reps = N // n0
                idx = torch.cat([torch.randperm(n0, generator=gen) for _ in range(reps)] +
                                [torch.randperm(n0, generator=gen)[:N - reps * n0]])
                thorny = thorny0[idx]
                S = fd.recurrent_scale(N, thorny if getattr(CAP["study"], "has_types", True) else None, rates, 81).float()
            stored = stored0[:, idx]
            target = stored.sum(1).mean().item()
            arms = ["captured"] if quick else (["captured"] if N == n0 else []) + ["none", "control"] + [str(t) for t in TS]
            for arm in arms:
                t0 = time.time()
                W = Wcap if arm == "captured" else weights(arm, S, stored, gen, ltp)
                d = None if arm == "none" else round(separation(W, stored, thorny), 2)
                calls = scaled_calls(idx, n0, W, factor)
                m, trace = fit(calls, target)
                J = window(calls, m)
                nj = J.sum(1)
                exact = ((J[rep] * stored[src[rep]]).sum(1) / stored[src[rep]].sum(1)).mean().item()
                share = ((J[rep] * stored[src[rep]]).sum(1) / nj[rep].clamp_min(1)).mean().item()
                foil_best = ((J[foil] @ stored.T) / stored.sum(1)[None, :]).max(1).values.mean().item()
                eq = None if arm in ("none", "control", "captured") else round(7.44 * float(arm) * math.sqrt(N / 3400), 2)
                r = {"N": N, "arm": arm, "d_measured": d, "d_equation": eq, "m": round(m, 4), "bisection": trace,
                     "target": round(target, 1), "joined_all": round(nj.mean().item(), 1), "joined_repeats": round(nj[rep].mean().item(), 1),
                     "exact_copy_overlap": round(exact, 3), "stored_share_of_joined": round(share, 3), "foil_best_overlap": round(foil_best, 3),
                     "seconds": round(time.time() - t0, 1)}
                row["{}_{}".format(N, arm)] = r
                print(cond, json.dumps({k: v for k, v in r.items() if k != "bisection"}), flush=True)
                if arm == "captured":
                    print(cond, "sanity: E78 %.3f, here %.3f" % (E78[cond], exact), flush=True)
                if not quick:
                    OUT.write_text(json.dumps(res, indent=1))
                del W, calls
    if quick:
        print("quick done", flush=True)


if __name__ == "__main__":
    main()
