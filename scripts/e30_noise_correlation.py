"""E30 step 1: noise correlations among simultaneously recorded IT units, from Jannuzi and
colleagues 2026 (J Neurosci, doi 10.1523/JNEUROSCI.0833-25.2025; data doi
10.6084/m9.figshare.30813176, CC BY 4.0). See docs/e30_protocol.md. Arithmetic only.

Each image was seen once as novel and once as an exact repeat (Fam files), or once as novel
and once as a similar lure (Lure files). Units within a session were recorded together on the
same trials. Per unit, the trial difference D = novel count - repeat count, centred over
images, removes the image signal; for two units a and b, corr(D_a, D_b) over images is their
noise correlation on single trials (stationary noise, independent across the two trials).
A pre-stimulus window gives a second estimate with no image signal at all.

usage: python -I scripts/e30_noise_correlation.py <folder with procData_*_IT_Final.mat> <out.json>
The data are read where they were downloaded and are never committed.
"""
import json
import os
import sys

import numpy as np
import scipy.io as sio

SEED = 30
MAIN = "300_500ms"
WINDOWS = {"300_500ms": (300, 500), "400_500ms": (400, 500), "100_500ms": (100, 500),
           "0_500ms": (0, 500), "prestim_-300_0ms": (-300, 0)}
MIN_MEAN = 0.5      # responsive units, as E26: mean count >= 0.5 spikes in the window
N_SHUFFLE = 20


def load(path):
    return sio.loadmat(path, struct_as_record=False)["procData"][0, 0]


def count(ST, window):
    a, b = window[0] * 1000.0, window[1] * 1000.0  # microseconds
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
    se = float(x.std(ddof=1) / np.sqrt(x.size)) if x.size > 1 else None
    return {"n": int(x.size), "mean": float(x.mean()), "se": se, "median": float(np.median(x)),
            "q25": float(np.quantile(x, 0.25)), "q75": float(np.quantile(x, 0.75)),
            "q05": float(np.quantile(x, 0.05)), "q95": float(np.quantile(x, 0.95))}


def corr_pairs(X):
    """Pearson correlations over columns for every unit pair (upper triangle)."""
    Z = X - X.mean(1, keepdims=True)
    sd = Z.std(1, ddof=1)
    Z = Z / sd[:, None]
    C = Z @ Z.T / (X.shape[1] - 1)
    iu = np.triu_indices(X.shape[0], 1)
    return C[iu], iu


def factor_analysis(X, n_iter=500):
    """One-factor model on z-scored rows (units x observations), EM.
    Returns loadings (units,) and uniquenesses."""
    Z = X - X.mean(1, keepdims=True)
    Z = Z / Z.std(1, ddof=1, keepdims=True)
    S = Z @ Z.T / (Z.shape[1] - 1)
    w, v = np.linalg.eigh(S)
    lam = v[:, -1] * np.sqrt(max(w[-1] - 1, 1e-3))
    psi = np.clip(1 - lam ** 2, 0.05, None)
    for _ in range(n_iter):
        Pinv = 1 / psi
        # E step for a single factor
        beta = lam * Pinv / (1 + np.sum(lam ** 2 * Pinv))     # (units,)
        Ezz = 1 - beta @ lam + beta @ S @ beta                 # scalar E[z^2]
        lam_new = S @ beta / Ezz
        psi = np.clip(np.diag(S) - lam_new * (S @ beta), 1e-3, None)
        lam = lam_new
    if lam.sum() < 0:
        lam = -lam
    return lam, psi


def pc1_share(X):
    Z = X - X.mean(1, keepdims=True)
    Z = Z / Z.std(1, ddof=1, keepdims=True)
    w = np.linalg.eigvalsh(np.cov(Z))
    return float(w[-1] / w.sum())


def sparseness(m):
    """Rolls-Tovee sparseness of mean responses over images (1 = responds equally to all)."""
    m = np.clip(m, 0, None)
    return float(m.mean() ** 2 / np.mean(m ** 2)) if np.mean(m ** 2) > 0 else np.nan


def binned(x, r, k=4):
    ok = np.isfinite(x) & np.isfinite(r)
    x, r = x[ok], r[ok]
    edges = np.quantile(x, np.linspace(0, 1, k + 1))
    out = []
    for i in range(k):
        m = (x >= edges[i]) & (x <= edges[i + 1]) if i == k - 1 else (x >= edges[i]) & (x < edges[i + 1])
        out.append({"bin": i, "x_range": [float(edges[i]), float(edges[i + 1])],
                    "mean_r": float(r[m].mean()), "se": float(r[m].std(ddof=1) / np.sqrt(m.sum())),
                    "n": int(m.sum())})
    return {"bins": out, "spearman_like_slope": float(np.corrcoef(np.argsort(np.argsort(x)), r)[0, 1])}


def analyse(p, rng, kind):
    second = p.familiarST if kind == "fam" else p.lureST
    ses = sessions(p)
    out = {}
    # unit suppression from the main window, used to group pairs in every window
    Nm, Xm = count(p.novelST, WINDOWS[MAIN]), count(second, WINDOWS[MAIN])
    with np.errstate(invalid="ignore", divide="ignore"):
        d_main = 1 - Xm.mean(1) / Nm.mean(1)
    for wname, win in WINDOWS.items():
        N, X = count(p.novelST, win), count(second, win)
        mean = (N.mean(1) + X.mean(1)) / 2
        keep = mean >= (MIN_MEAN * (win[1] - win[0]) / 200.0)
        if wname.startswith("prestim"):
            keep = mean >= 0.5
        r_all, r_shuf, var_ratio, per_session = [], [], [], []
        extra = {"sig_corr": [], "geo_rate": [], "sparse": [], "supp_both_hi": [], "supp_mixed": [],
                 "supp_both_lo": [], "supp_prod": []}
        fa_share, fa_pair, pc1 = [], [], []
        for s in np.unique(ses):
            m = (ses == s) & keep
            if m.sum() < 3:
                continue
            Ns, Xs = N[m], X[m]
            if wname.startswith("prestim"):
                D = np.concatenate([Ns, Xs], 1)      # baseline: no image signal, use both trials
            else:
                D = Ns - Xs
            ok = D.std(1, ddof=1) > 0
            Ns, Xs, D = Ns[ok], Xs[ok], D[ok]
            d_s = d_main[m][ok]
            if D.shape[0] < 3:
                continue
            r, iu = corr_pairs(D)
            r_all.append(r)
            # shuffle control: images permuted independently per unit
            sh = []
            for _ in range(N_SHUFFLE):
                Dp = np.array([row[rng.permutation(D.shape[1])] for row in D])
                sh.append(corr_pairs(Dp)[0].mean())
            r_shuf.append(np.mean(sh))
            Dz = (D - D.mean(1, keepdims=True)) / D.std(1, ddof=1, keepdims=True)
            var_ratio.append(float(Dz.sum(0).var(ddof=1) / D.shape[0]))   # 1 + (n-1) r_bar
            lam, psi = factor_analysis(D)
            fa_share.append(lam ** 2 / (lam ** 2 + psi))
            ia, ib = iu
            fa_pair.append(float(np.mean((lam[ia] * lam[ib]) / np.sqrt((lam[ia] ** 2 + psi[ia]) * (lam[ib] ** 2 + psi[ib])))))
            pc1.append(pc1_share(D))
            per_session.append({"session": int(s), "units": int(D.shape[0]), "pairs": int(r.size),
                                "mean_r": float(r.mean()), "shuffle_mean_r": float(np.mean(sh)),
                                "var_ratio": var_ratio[-1], "fa_shared_share_mean": float(fa_share[-1].mean()),
                                "pc1_share": pc1[-1]})
            if not wname.startswith("prestim"):
                sig = np.array([np.cov(Ns[i], Xs[i])[0, 1] for i in range(len(Ns))])
                cab = np.array([(np.cov(Ns[a], Xs[b])[0, 1] + np.cov(Xs[a], Ns[b])[0, 1]) / 2
                                for a, b in zip(ia, ib)])
                with np.errstate(invalid="ignore"):
                    sc = np.where((sig[ia] > 0) & (sig[ib] > 0), cab / np.sqrt(sig[ia] * sig[ib]), np.nan)
                extra["sig_corr"].append(np.stack([sc, r]))
                mu = (Ns.mean(1) + Xs.mean(1)) / 2
                extra["geo_rate"].append(np.stack([np.sqrt(mu[ia] * mu[ib]), r]))
                sp = np.array([sparseness((Ns[i] + Xs[i]) / 2) for i in range(len(Ns))])
                extra["sparse"].append(np.stack([(sp[ia] + sp[ib]) / 2, r]))
            if kind == "fam":
                d = d_s
                rk = (np.argsort(np.argsort(d)) + 0.5) / len(d)      # rank of d within the session
                extra["supp_prod"].append(np.stack([d[ia] * d[ib], r, d[ia], d[ib], rk[ia], rk[ib],
                                                    np.full(r.size, s)]))
        r_all = np.concatenate(r_all)
        res = {"pairs": q(r_all), "shuffle_mean_r": float(np.mean(r_shuf)),
               "var_ratio_mean": float(np.mean(var_ratio)),
               "fa_shared_share_per_unit": q(np.concatenate(fa_share)),
               "fa_implied_mean_pair_r": float(np.mean(fa_pair)),
               "pc1_share_mean": float(np.mean(pc1)), "per_session": per_session,
               "units_kept": int(keep.sum())}
        if extra["sig_corr"]:
            for name in ("sig_corr", "geo_rate", "sparse"):
                a = np.concatenate(extra[name], 1)
                res["by_" + name] = binned(a[0], a[1])
        if extra["supp_prod"]:
            a = np.concatenate(extra["supp_prod"], 1)
            da, db, r = a[2], a[3], a[1]
            med = np.nanmedian(np.concatenate([da, db]))
            hi = (da > med) & (db > med)
            lo = (da <= med) & (db <= med)
            mix = ~hi & ~lo
            top = np.nanquantile(np.concatenate([da, db]), 0.75)
            t10 = np.nanquantile(np.concatenate([da, db]), 0.90)
            both_top = (da > top) & (db > top)
            one_top = ((da > top) ^ (db > top))
            res["by_suppression"] = {
                "median_unit_d": float(med), "both_above_median": q(r[hi]), "one_above": q(r[mix]),
                "both_below": q(r[lo]), "top_quartile_d": float(top), "both_top_quartile": q(r[both_top]),
                "one_top_quartile": q(r[one_top]), "neither_top_quartile": q(r[~both_top & ~one_top]),
                "top_decile_d": float(t10), "both_top_decile": q(r[(da > t10) & (db > t10)]),
                "one_top_decile": q(r[(da > t10) ^ (db > t10)]),
                "neither_top_decile": q(r[(da <= t10) & (db <= t10)])}
            ra, rb, sid = a[4], a[5], a[6]
            res["by_suppression_within_session"] = {
                "both_top_quartile": q(r[(ra > 0.75) & (rb > 0.75)]),
                "one_top_quartile": q(r[(ra > 0.75) ^ (rb > 0.75)]),
                "neither_top_quartile": q(r[(ra <= 0.75) & (rb <= 0.75)]),
                "both_top_decile": q(r[(ra > 0.9) & (rb > 0.9)]),
                "one_top_decile": q(r[(ra > 0.9) ^ (rb > 0.9)]),
                "neither_top_decile": q(r[(ra <= 0.9) & (rb <= 0.9)])}
            sess_d = {int(k): float(np.nanmedian(np.concatenate([da[sid == k], db[sid == k]]))) for k in np.unique(sid)}
            sess_r = {int(k): float(r[sid == k].mean()) for k in np.unique(sid)}
            ks = sorted(sess_d)
            res["session_median_d_vs_mean_r"] = {"median_d": [sess_d[k] for k in ks], "mean_r": [sess_r[k] for k in ks],
                                                 "corr": float(np.corrcoef([sess_d[k] for k in ks], [sess_r[k] for k in ks])[0, 1])}
        out[wname] = res
    return out


def main(folder, out_path):
    rng = np.random.default_rng(SEED)
    out = {"source": "Jannuzi et al. 2026, procData_{Fam,Lure}_{FR,VE}_IT_Final.mat",
           "method": "noise = novel - repeat (or lure) count per image, centred; Pearson r over images "
                     "for simultaneously recorded unit pairs; prestim window uses both trials' counts",
           "min_mean_count_per_200ms": MIN_MEAN, "monkeys": {}}
    for mk, tag in (("monkey1", "FR"), ("monkey2", "VE")):
        out["monkeys"][mk] = {}
        for kind, fname in (("fam", "procData_Fam_{}_IT_Final.mat"), ("lure", "procData_Lure_{}_IT_Final.mat")):
            p = load(os.path.join(folder, fname.format(tag)))
            out["monkeys"][mk][kind] = analyse(p, rng, kind)
            r = out["monkeys"][mk][kind][MAIN]
            print(mk, kind, "mean r {:.4f} (se {:.4f}) median {:.4f} pairs {} shuffle {:.4f} var ratio {:.2f} "
                  "FA share {:.3f} FA pair r {:.4f}".format(
                      r["pairs"]["mean"], r["pairs"]["se"], r["pairs"]["median"], r["pairs"]["n"],
                      r["shuffle_mean_r"], r["var_ratio_mean"], r["fa_shared_share_per_unit"]["mean"],
                      r["fa_implied_mean_pair_r"]), flush=True)
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
