"""E76 (docs/e76_protocol.md): rank thorny cells by time-weighted input and compare with the joined cells.

Offline, from E75's saved captures; nothing in the model runs.

    python -I scripts/offline/e76_time.py <capture folder> <scripts folder> <results json>
"""
import json
import math
import sys

import torch

sys.path.insert(0, sys.argv[2])
import e75_ratio as e75  # noqa: E402

fd, FAC = e75.fd, e75.FAC
QS = [-50.0, -10.0, -5.0, -2.0, -1.0, -0.5, 0.0, 0.25, 0.5, 0.75, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.8, 2.0]
LAMBDAS = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.25, 1.5]


def filter_weights():
    """Mean share of each input the membrane carries over the recall window, from silence."""
    n = fd.steps_of(fd.RECALL_WINDOW_MS)
    ke, km = math.exp(-fd.DT_MS / fd.EPSC_DECAY_MS), math.exp(-fd.DT_MS / fd.TAU_MS[0])
    fac = fd.FACILITATION

    def mean(drive):
        syn = V = tot = 0.0
        for k in range(n):
            syn = ke * syn + (1 - ke) * drive(k)
            V = km * V + (1 - km) * syn
            tot += V
        return tot / n

    return {"mossy": mean(lambda k: fac[min(int((k * fd.DT_MS) // fd.GRANULE_BURST_ISI_MS), len(fac) - 1)]),
            "single": mean(lambda k: 1.0),
            "ffi": mean(lambda k: 1.0 if k >= fd.steps_of(fd.FFI_DELAY_MS) else 0.0)}


def score(I, c, rep, jt, ks):
    th, thorny, stored, src = c["theta"], c["thorny"], c["stored"], c["paired"]
    med = I[:, thorny].median(1).values
    neg = torch.full_like(I, -1e9)
    best = None
    for q in QS:
        s = torch.where(thorny[None, :], (I - q * med[:, None]) / th[None, :], neg)
        a = e75.topk_rows(s, ks)
        ag = ((a * jt).sum(1) / jt.sum(1).clamp_min(1))[rep].mean().item()
        ex = ((a[rep] * stored[src[rep]]).sum(1) / stored[src[rep]].sum(1)).mean().item()
        if best is None or ag > best["agree"]:
            best = {"q": q, "agree": round(ag, 3), "exact": round(ex, 3)}
    return best


def main():
    wts = filter_weights()
    res = {"filter_weights": {k: round(v, 3) for k, v in wts.items()}}
    for cond in ("u0.07_T0.68", "u0.19_T0.68"):
        c = torch.load(sys.argv[1] + "/e75_capture_%s.pt" % cond)
        rep = (c["types"] == 0) & (c["paired"] >= 0)
        jt = c["joined"] * c["thorny"].float()[None, :]
        ks = jt.sum(1).long().tolist()
        joined = c["joined"]
        own = ((joined[rep] * c["stored"][c["paired"][rep]]).sum(1) / c["stored"][c["paired"][rep]].sum(1)).mean().item()
        It = c["ext"] + wts["mossy"] * c["mossy"] + wts["single"] * c["single"] - wts["ffi"] * c["ffi"]
        row = {"dynamics_exact": round(own, 3),
               "static_weights": score(c["ext"] + FAC * c["mossy"] + c["single"] - c["ffi"], c, rep, jt, ks),
               "time_weighted": score(It, c, rep, jt, ks),
               "lambda_grid": {}}
        for lam in LAMBDAS:
            I = c["ext"] + lam * (FAC * c["mossy"] + c["single"]) - c["ffi"]
            row["lambda_grid"][str(lam)] = score(I, c, rep, jt, ks)
        row["best_lambda"] = float(max(row["lambda_grid"], key=lambda k: row["lambda_grid"][k]["agree"]))
        res[cond] = row
        print(cond, json.dumps(row), flush=True)
    with open(sys.argv[3], "w") as fh:
        json.dump(res, fh, indent=1)


if __name__ == "__main__":
    main()
