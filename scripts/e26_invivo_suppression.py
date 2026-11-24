"""E26 steps 1, 3 and 4: single-exposure repetition suppression, single-trial noise and
single-trial population separation in recorded IT, from Jannuzi and colleagues 2026
(J Neurosci, doi 10.1523/JNEUROSCI.0833-25.2025; data doi 10.6084/m9.figshare.30813176,
CC BY 4.0). See docs/e26_protocol.md. Arithmetic only.

usage: python -I scripts/e26_invivo_suppression.py <folder with procData_*_IT_Final.mat> <out.json>
The data are read where they were downloaded and are never committed.
"""
import json
import os
import sys
from statistics import NormalDist

import numpy as np
import scipy.io as sio

SEED = 26
WINDOWS = {"300_500ms": (300, 500), "200_500ms": (200, 500), "150_500ms": (150, 500)}
MAIN = "300_500ms"
N_BOOT = 2000
ND = NormalDist()


def load(path):
    return sio.loadmat(path, struct_as_record=False)["procData"][0, 0]


def count(ST, window):
    a, b = window[0] * 1000.0, window[1] * 1000.0  # spike times are in microseconds
    out = np.empty(ST.shape, float)
    for i in range(ST.shape[0]):
        for j in range(ST.shape[1]):
            x = np.asarray(ST[i, j], float).ravel()
            out[i, j] = np.count_nonzero((x >= a) & (x <= b))
    return out


def sessions(p):
    n = p.numUnitPerSess.ravel().astype(int)
    return np.repeat(np.arange(len(n)), n)


def q(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    if x.size == 0:
        return None
    return {"n": int(x.size), "mean": float(x.mean()), "median": float(np.median(x)),
            "q05": float(np.quantile(x, 0.05)), "q25": float(np.quantile(x, 0.25)),
            "q75": float(np.quantile(x, 0.75)), "q95": float(np.quantile(x, 0.95)),
            "share_below_0": float(np.mean(x < 0))}


def boot_pooled(N, R, rng):
    tN, tR = N.sum(0), R.sum(0)
    n = N.shape[1]
    idx = rng.integers(0, n, (N_BOOT, n))
    b = 1 - tR[idx].sum(1) / tN[idx].sum(1)
    return [float(np.quantile(b, 0.025)), float(np.quantile(b, 0.975))]


def z_sep(sN, sX):
    """Novel minus other, in novel sd (positive = other below novel = suppressed)."""
    return float((sN.mean() - sX.mean()) / sN.std(ddof=1))


def eq_weight(N, X, ses, norm=False):
    if norm:
        sd = N.std(1, ddof=1, keepdims=True)
        sd[sd == 0] = np.inf
        N, X = N / sd, X / sd
    within = []
    for s in np.unique(ses):
        m = ses == s
        within.append(z_sep(N[m].sum(0), X[m].sum(0)))
    return {"within_session_mean": float(np.mean(within)), "within_session_sd": float(np.std(within, ddof=1)),
            "within_session_values": within, "pooled": z_sep(N.sum(0), X.sum(0))}


def subset_curve(N, X, rng, sizes=(25, 50, 100, 200, 400, 800), reps=200):
    out = {}
    for k in sizes:
        if k > N.shape[0]:
            continue
        v = []
        for _ in range(reps):
            u = rng.choice(N.shape[0], k, replace=False)
            v.append(z_sep(N[u].sum(0), X[u].sum(0)))
        out[str(k)] = float(np.mean(v))
    out[str(N.shape[0])] = z_sep(N.sum(0), X.sum(0))
    return out


def lda_cv(N, X, rng, folds=10, shrink=0.5):
    """Fitted: Fisher discriminant with shrinkage covariance, cross-validated over images.
    Images are split into folds; each image's novel and repeat (or lure) trials go to the
    same fold. Returns held-out separation in novel sd of the held-out projections."""
    n = N.shape[1]
    perm = rng.permutation(n)
    pN, pX = np.empty(n), np.empty(n)
    for f in range(folds):
        te = perm[f::folds]
        tr = np.setdiff1d(perm, te)
        A, B = N[:, tr].T, X[:, tr].T
        mu = A.mean(0) - B.mean(0)
        C = np.cov(np.vstack([A - A.mean(0), B - B.mean(0)]).T)
        C = (1 - shrink) * C + shrink * np.diag(np.diag(C)) + 1e-6 * np.eye(C.shape[0])
        w = np.linalg.solve(C, mu)
        pN[te], pX[te] = N[:, te].T @ w, X[:, te].T @ w
    return z_sep(pN, pX)


def noise(N, R):
    vN, vR = N.var(1, ddof=1), R.var(1, ddof=1)
    c = np.array([np.cov(N[i], R[i])[0, 1] for i in range(N.shape[0])])
    nv = (vN + vR) / 2 - c
    m = (N.mean(1) + R.mean(1)) / 2
    with np.errstate(invalid="ignore", divide="ignore"):
        fano_noise = nv / m
        rho = np.where(c > 0, nv / c, np.nan)
        cv = np.sqrt(vN) / N.mean(1)
        fano_total = vN / N.mean(1)
    return {"noise_fano": q(fano_noise[m > 0]), "rho_noise_over_signal": q(rho),
            "share_units_signal_cov_le_0": float(np.mean(c <= 0)),
            "cv_novel": q(cv[N.mean(1) > 0]), "fano_novel_across_images": q(fano_total[N.mean(1) > 0]),
            "pooled_rho_sum_noise_over_sum_signal": float(nv.sum() / c.sum()),
            "rho_values": [float(x) for x in rho if np.isfinite(x)]}


def fam_block(p, window, rng):
    N, R = count(p.novelST, window), count(p.familiarST, window)
    ses = sessions(p)
    mN = N.mean(1)
    with np.errstate(invalid="ignore", divide="ignore"):
        d_unit = 1 - R.mean(1) / mN
        dprime = (mN - R.mean(1)) / ((N.std(1, ddof=1) + R.std(1, ddof=1)) / 2)
    resp = mN >= 0.5
    nb = p.nback.ravel().astype(int)
    lag = {}
    for v in (np.unique(nb) if nb.size == N.shape[1] else []):  # pooled file: lag reported per monkey
        m = nb == v
        lag[str(v)] = {"images": int(m.sum()), "d_pooled": float(1 - R[:, m].sum() / N[:, m].sum()),
                       "ci95": boot_pooled(N[:, m], R[:, m], rng)}
    nz = noise(N, R)
    rho_vals = nz.pop("rho_values")
    out = {"units": int(N.shape[0]), "images": int(N.shape[1]), "sessions": int(len(np.unique(ses))),
           "mean_novel_count": float(N.mean()), "mean_repeat_count": float(R.mean()),
           "d_pooled": float(1 - R.sum() / N.sum()), "d_pooled_ci95": boot_pooled(N, R, rng),
           "d_unit_mean_novel_ge_0.5": q(d_unit[resp]), "d_unit_all_nonzero": q(d_unit[mN > 0]),
           "units_mean_novel_ge_0.5": int(resp.sum()),
           "unit_dprime": q(dprime[np.isfinite(dprime)]),
           "lag": lag, "noise": nz,
           "eq_weight_raw": eq_weight(N, R, ses), "eq_weight_unit_sd_normalised": eq_weight(N, R, ses, norm=True),
           "eq_weight_subset_curve_pooled": subset_curve(N, R, rng)}
    return out, rho_vals, (N, R, ses)


def lure_block(p, window, rng):
    N, L = count(p.novelST, window), count(p.lureST, window)
    ses = sessions(p)
    n = N.shape[1]
    k = n // 3
    thirds = {"all_pairs": np.arange(n), "most_similar_third": np.arange(k), "middle_third": np.arange(k, n - k),
              "least_similar_third": np.arange(n - k, n)}
    out = {"units": int(N.shape[0]), "pairs": int(n)}
    for name, c in thirds.items():
        out[name] = {"lure_suppression_pooled": float(1 - L[:, c].sum() / N[:, c].sum()),
                     "lure_suppression_ci95": boot_pooled(N[:, c], L[:, c], rng),
                     "eq_weight_raw": {kk: vv for kk, vv in eq_weight(N[:, c], L[:, c], ses).items()
                                       if kk != "within_session_values"},
                     "eq_weight_unit_sd_normalised": {kk: vv for kk, vv in
                                                      eq_weight(N[:, c], L[:, c], ses, norm=True).items()
                                                      if kk != "within_session_values"}}
    out["all_pairs"]["eq_weight_subset_curve_pooled"] = subset_curve(N, L, rng)
    return out, (N, L, ses)


def zrate(r, n):
    r = min(max(r, 0.5 / n), 1 - 0.5 / n)  # keep finite when a rate is 0 or 1
    return ND.inv_cdf(r)


def behaviour_fam(p):
    nov_corr, fam_corr = p.novelBeh.astype(float), p.familiarBeh.astype(float)
    n = nov_corr.size
    hit, fa = fam_corr.mean(), 1 - nov_corr.mean()
    per_sess = [{"hit": float(fam_corr[s].mean()), "fa_novel": float(1 - nov_corr[s].mean())}
                for s in range(nov_corr.shape[0])]
    return {"trials": int(n), "hit_repeat": float(hit), "fa_novel": float(fa),
            "z_repeat_over_novel": zrate(hit, n) - zrate(fa, n), "per_session": per_sess,
            "note": "monkey behaviour; correct = reported repeat on repeats, reported novel on novel images"}


def behaviour_lure(p):
    nov_corr, lure_corr = p.novelBeh.astype(float), p.lureBeh.astype(float)
    n = nov_corr.shape[1]
    k = n // 3
    out = {}
    for name, c in (("all_pairs", np.arange(n)), ("most_similar_third", np.arange(k)),
                    ("middle_third", np.arange(k, n - k)), ("least_similar_third", np.arange(n - k, n))):
        fa_l = 1 - lure_corr[:, c].mean()
        fa_n = 1 - nov_corr[:, c].mean()
        m = lure_corr[:, c].size
        out[name] = {"fa_lure": float(fa_l), "fa_novel_source": float(fa_n),
                     "z_lure_over_novel": zrate(fa_l, m) - zrate(fa_n, m), "trials": int(m)}
    out["note"] = "monkey behaviour; lures were rewarded as novel, so 1 - lureBeh is the rate of reporting a lure as repeated"
    return out


def main():
    folder, out_path = sys.argv[1], sys.argv[2]
    rng = np.random.default_rng(SEED)
    out = {"source": "Jannuzi and colleagues 2026, figshare 10.6084/m9.figshare.30813176, CC BY 4.0",
           "fam": {}, "lure": {}, "behaviour": {}, "rho_main_window": {}}
    for monkey in ("FR", "VE", "FV"):
        pf = load(os.path.join(folder, "procData_Fam_{}_IT_Final.mat".format(monkey)))
        pl = load(os.path.join(folder, "procData_Lure_{}_IT_Final.mat".format(monkey)))
        out["fam"][monkey], out["lure"][monkey] = {}, {}
        for wname, w in WINDOWS.items():
            res, rho_vals, (N, R, ses) = fam_block(pf, w, rng)
            lres, (Nl, Ll, sesl) = lure_block(pl, w, rng)
            if wname == MAIN:
                res["lda_cv_fitted"] = lda_cv(N, R, rng)
                lres["all_pairs"]["lda_cv_fitted"] = lda_cv(Nl, Ll, rng)
                out["rho_main_window"][monkey] = rho_vals
            out["fam"][monkey][wname] = res
            out["lure"][monkey][wname] = lres
            print(monkey, wname, "d_pooled", round(res["d_pooled"], 4), res["d_pooled_ci95"],
                  "unit d median", round(res["d_unit_mean_novel_ge_0.5"]["median"], 3),
                  "rho median", round(res["noise"]["rho_noise_over_signal"]["median"], 2),
                  "z eq within/pooled", round(res["eq_weight_raw"]["within_session_mean"], 3),
                  round(res["eq_weight_raw"]["pooled"], 3),
                  "lure z pooled", round(lres["all_pairs"]["eq_weight_raw"]["pooled"], 3), flush=True)
        out["behaviour"][monkey] = {"fam": behaviour_fam(pf), "lure": behaviour_lure(pl)}
        json.dump(out, open(out_path, "w"), indent=1)
    json.dump(out, open(out_path, "w"), indent=1)


if __name__ == "__main__":
    main()
