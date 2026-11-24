"""E27: IT repetition suppression and single-trial equal-weight separation as a function of
counting window, from Jannuzi and colleagues 2026 (J Neurosci, doi 10.1523/JNEUROSCI.0833-25.2025;
data doi 10.6084/m9.figshare.30813176, CC BY 4.0). See docs/e27_protocol.md. Arithmetic only.

usage: python -I scripts/e27_response_window.py <folder with procData_*_IT_Final.mat> <out.json>
The data are read where they were downloaded and are never committed.

Counting follows the paper's count_spikes.m: spikes with window_start <= t <= window_end,
spike times in microseconds, window ends in ms.
"""
import json
import os
import sys

import numpy as np
import scipy.io as sio

SEED = 27
N_BOOT = 1000
STEP = 50                      # ms; all window edges are multiples of 50 ms
EDGES = np.arange(0, 1601, STEP)
COVER = 0.95


def load(path):
    return sio.loadmat(path, struct_as_record=False)["procData"][0, 0]


def edge_counts(ST):
    """le[i,j,k] = #spikes <= EDGES[k]; lt[i,j,k] = #spikes < EDGES[k] (times in us)."""
    e = EDGES * 1000.0
    le = np.empty(ST.shape + (len(e),), np.int32)
    lt = np.empty_like(le)
    last = np.full(ST.shape, -np.inf)
    for i in range(ST.shape[0]):
        for j in range(ST.shape[1]):
            x = np.sort(np.asarray(ST[i, j], float).ravel())
            le[i, j] = np.searchsorted(x, e, "right")
            lt[i, j] = np.searchsorted(x, e, "left")
            if x.size:
                last[i, j] = x[-1] / 1000.0
    return le, lt, last


def win(le, lt, a, b):
    ka, kb = a // STEP, b // STEP
    return (le[:, :, kb] - lt[:, :, ka]).astype(float)


def sessions(p):
    n = p.numUnitPerSess.ravel().astype(int)
    return np.repeat(np.arange(len(n)), n)


def reach(last, ses):
    """Per session x image: last spike time (ms) over the session's units."""
    out = []
    for s in np.unique(ses):
        out.append(last[ses == s].max(0))
    return np.concatenate(out)


def z_sep(sN, sX):
    sd = sN.std(ddof=1)
    return float((sN.mean() - sX.mean()) / sd) if sd > 0 else float("nan")


def measures(N, X, ses, rng, boot=True, rho=True):
    tN, tX = N.sum(0), X.sum(0)
    out = {"mean_novel": float(N.mean()), "d": float(1 - X.sum() / N.sum()) if N.sum() > 0 else float("nan"),
           "z_pooled": z_sep(tN, tX)}
    within = [z_sep(N[ses == s].sum(0), X[ses == s].sum(0)) for s in np.unique(ses)]
    out["z_within_mean"] = float(np.nanmean(within))
    if boot:
        n = N.shape[1]
        idx = rng.integers(0, n, (N_BOOT, n))
        nb, xb = N.sum(0)[idx], X.sum(0)[idx]
        dB = 1 - xb.sum(1) / nb.sum(1)
        zB = (nb.mean(1) - xb.mean(1)) / nb.std(1, ddof=1)
        out["d_ci95"] = [float(np.quantile(dB, 0.025)), float(np.quantile(dB, 0.975))]
        out["z_pooled_ci95"] = [float(np.quantile(zB, 0.025)), float(np.quantile(zB, 0.975))]
    if rho:
        vN, vX = N.var(1, ddof=1), X.var(1, ddof=1)
        c = ((N - N.mean(1, keepdims=True)) * (X - X.mean(1, keepdims=True))).sum(1) / (N.shape[1] - 1)
        nv = (vN + vX) / 2 - c
        with np.errstate(invalid="ignore", divide="ignore"):
            r = np.where(c > 0, nv / c, np.nan)
        out["rho_median"] = float(np.nanmedian(r))
        out["rho_sum"] = float(nv.sum() / c.sum()) if c.sum() > 0 else float("nan")
    return out


def windows(tmax):
    cum0 = [(0, T) for T in range(100, tmax + 1, 100)]
    cum100 = [(100, T) for T in range(200, tmax + 1, 100)]
    sl100 = [(a, a + 100) for a in range(0, tmax - 100 + 1, 50)]
    sl200 = [(a, a + 200) for a in range(0, tmax - 200 + 1, 50)]
    return {"cumulative_from_0": cum0, "cumulative_from_100": cum100, "sliding_100": sl100,
            "sliding_200": sl200, "e26": [(300, 500)]}


def run_pair(N_le, N_lt, X_le, X_lt, ses, tmax, rng, thirds=None):
    out = {}
    for fam, ws in windows(tmax).items():
        rows = []
        for a, b in ws:
            N, X = win(N_le, N_lt, a, b), win(X_le, X_lt, a, b)
            r = {"a": a, "b": b, **measures(N, X, ses, rng)}
            if thirds is not None:
                k = thirds
                r["most_similar_third"] = measures(N[:, :k], X[:, :k], ses, rng, boot=False, rho=False)
            rows.append(r)
        out[fam] = rows
    return out


def main():
    folder, out_path = sys.argv[1], sys.argv[2]
    rng = np.random.default_rng(SEED)
    out = {"source": "Jannuzi and colleagues 2026, figshare 10.6084/m9.figshare.30813176, CC BY 4.0",
           "edges_ms_step": STEP, "coverage_rule": COVER, "fam": {}, "lure": {}}
    for monkey in ("FR", "VE", "FV"):
        for kind, other in (("Fam", "familiarST"), ("Lure", "lureST")):
            p = load(os.path.join(folder, "procData_{}_{}_IT_Final.mat".format(kind, monkey)))
            ses = sessions(p)
            nle, nlt, nlast = edge_counts(p.novelST)
            xle, xlt, xlast = edge_counts(getattr(p, other))
            rN, rX = reach(nlast, ses), reach(xlast, ses)
            cov = {}
            for T in range(100, 1601, 100):
                cov[str(T)] = {"novel": float(np.mean(rN >= T)), "other": float(np.mean(rX >= T))}
            tmax = max([T for T in range(100, 1601, 100)
                        if cov[str(T)]["novel"] >= COVER and cov[str(T)]["other"] >= COVER])
            rt_field = "familiarRT" if kind == "Fam" else "lureRT"
            rts = np.concatenate([np.asarray(p.novelRT, float).ravel(), np.asarray(getattr(p, rt_field), float).ravel()])
            info = {"units": int(nle.shape[0]), "images": int(nle.shape[1]), "sessions": int(len(np.unique(ses))),
                    "tmax_ms": tmax, "coverage": cov,
                    "reach_ms_quantiles": {q: float(np.quantile(np.concatenate([rN, rX]), q)) for q in (0.01, 0.05, 0.5, 0.95)},
                    "rt_quantiles_files_clock": {q: float(np.nanquantile(rts, q)) for q in (0.05, 0.25, 0.5, 0.75, 0.95)}}
            thirds = nle.shape[1] // 3 if kind == "Lure" else None
            res = run_pair(nle, nlt, xle, xlt, ses, tmax, rng, thirds)
            res["info"] = info
            (out["fam"] if kind == "Fam" else out["lure"])[monkey] = res
            e = res["e26"][0]
            print(monkey, kind, "tmax", tmax, "300-500 d", round(e["d"], 4), "z pooled", round(e["z_pooled"], 3),
                  "within", round(e["z_within_mean"], 3), flush=True)
            json.dump(out, open(out_path, "w"), indent=1)


if __name__ == "__main__":
    main()
