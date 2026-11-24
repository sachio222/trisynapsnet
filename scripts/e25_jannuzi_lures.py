"""E25 step 3: per-unit lure-versus-source similarity and binary lure transfer in
IT and hippocampus, Jannuzi and colleagues 2026 (CC BY 4.0), docs/e25_protocol.md
(addition of 2026-11-24). Arithmetic only.

usage: python -I scripts/e25_jannuzi_lures.py <folder with procData_Lure_*_Final.mat> <out.json>
The data are read where they were downloaded and are never committed.
"""
import json
import os
import sys

import numpy as np
import scipy.io as sio

SEED = 253


def load(path):
    p = sio.loadmat(path, struct_as_record=False)["procData"][0, 0]
    return p


def counts(p, window):
    if window is None:
        return p.novelSC.astype(float), p.lureSC.astype(float)
    a, b = window[0] * 1000, window[1] * 1000  # spike times are in microseconds

    def c(ST):
        return np.array([[np.sum((np.asarray(x).ravel() >= a) & (np.asarray(x).ravel() <= b)) for x in row] for row in ST], float)
    return c(p.novelST), c(p.lureST)


def unit_session(p):
    n = p.numUnitPerSess.ravel().astype(int)
    return np.repeat(np.arange(len(n)), n)


def pearson_rows(A, B):
    A = A - A.mean(1, keepdims=True)
    B = B - B.mean(1, keepdims=True)
    den = np.sqrt((A ** 2).sum(1) * (B ** 2).sum(1))
    with np.errstate(invalid="ignore", divide="ignore"):
        return (A * B).sum(1) / den


def measures(N, L, cols, rng):
    """N, L: units x pairs counts; cols: boolean mask of pairs to use."""
    N, L = N[:, cols], L[:, cols]
    n = N.shape[1]
    ok = (N.std(1) > 0) & (L.std(1) > 0)
    N, L = N[ok], L[ok]
    rL = pearson_rows(N, L)
    rU = np.nanmean([pearson_rows(N, np.roll(L, s, axis=1)) for s in range(1, n)], axis=0)
    v, m = N.var(1, ddof=1), N.mean(1)
    rR = (v - m) / v  # Poisson-noise repeat ceiling, an estimate
    norm_ratio = (np.nanmean(rL) - np.nanmean(rU)) / (np.nanmean(rR) - np.nanmean(rU))
    good = rR > 0.1
    per_unit = (rL[good] - rU[good]) / (rR[good] - rU[good])
    # binary transfer, pooled over units
    pk = N.max(1, keepdims=True)
    thr = 0.5 * pk
    Bn, Bl = N > thr, L > thr
    src = Bn.sum()
    a_L = (Bn & Bl).sum() / src
    a_u = np.mean([(Bn & np.roll(Bl, s, axis=1)).sum() / src for s in range(1, n)])
    T = (a_L - a_u) / (1 - a_u)
    # Poisson repeat: two draws at each source count
    R1, R2 = rng.poisson(N), rng.poisson(N)
    pk1 = R1.max(1, keepdims=True)
    B1, B2 = R1 > 0.5 * pk1, R2 > 0.5 * pk1
    s1 = B1.sum()
    a_R = (B1 & B2).sum() / s1
    a_Ru = np.mean([(B1 & np.roll(B2, s, axis=1)).sum() / s1 for s in range(1, n)])
    T_rep = (a_R - a_Ru) / (1 - a_Ru)
    return {"units": int(ok.sum()), "pairs": int(n),
            "r_L_mean": float(np.nanmean(rL)), "r_L_median": float(np.nanmedian(rL)),
            "r_U_mean": float(np.nanmean(rU)), "r_R_poisson_mean": float(np.nanmean(rR)),
            "N_ratio_of_means": float(norm_ratio),
            "N_per_unit_median": float(np.median(per_unit)) if per_unit.size else None,
            "units_r_R_over_0.1": int(good.sum()),
            "share_units_r_L_above_r_U": float(np.mean(rL > rU)),
            "binary_a_sh_L": float(a_L), "binary_a_u": float(a_u), "binary_T": float(T),
            "binary_T_poisson_repeat": float(T_rep), "binary_T_over_repeat": float(T / T_rep),
            "mean_count_source": float(N.mean()), "mean_count_lure": float(L.mean())}


def main():
    folder, out_path = sys.argv[1], sys.argv[2]
    rng = np.random.default_rng(SEED)
    out = {}
    for region in ("IT", "HC"):
        for monkey in ("FR", "VE", "FV"):
            f = os.path.join(folder, "procData_Lure_{}_{}_Final.mat".format(monkey, region))
            p = load(f)
            ses = unit_session(p)
            cor = p.CORnet_IT_RSI  # sessions x pairs
            res = {"units_in_file": int(p.novelSC.shape[0]), "pairs_per_session": int(p.novelSC.shape[1]),
                   "sessions": int(len(p.numUnitPerSess.ravel()))}
            for wname, window in (("150_500ms_stored", None), ("200_500ms", (200, 500))):
                N, L = counts(p, window)
                allc = np.ones(N.shape[1], bool)
                res[wname] = {"all_pairs": measures(N, L, allc, rng)}
                # most similar third by CORnet, per session; columns are ordered by similarity
                # within each session, so the first third of columns is the most similar third
                k = N.shape[1] // 3
                top = np.zeros(N.shape[1], bool)
                top[:k] = True
                bot = np.zeros(N.shape[1], bool)
                bot[-k:] = True
                res[wname]["most_similar_third"] = measures(N, L, top, rng)
                res[wname]["least_similar_third"] = measures(N, L, bot, rng)
            colmean = np.nanmean(cor, 0)
            res["cornet_r_mean_by_third"] = [float(colmean[:k].mean()), float(colmean[k:-k].mean()), float(colmean[-k:].mean())]
            res["columns_sorted_by_cornet_in_every_session"] = bool(np.all(np.diff(cor, axis=1) <= 1e-9))
            out["{}_{}".format(region, monkey)] = res
            a = res["150_500ms_stored"]
            print(region, monkey, "units", res["units_in_file"], "pairs", res["pairs_per_session"],
                  "N all/top", round(a["all_pairs"]["N_ratio_of_means"], 3), round(a["most_similar_third"]["N_ratio_of_means"], 3),
                  "T all/top", round(a["all_pairs"]["binary_T"], 3), round(a["most_similar_third"]["binary_T"], 3),
                  "T/Trep all/top", round(a["all_pairs"]["binary_T_over_repeat"], 3), round(a["most_similar_third"]["binary_T_over_repeat"], 3),
                  "rL rU rR", round(a["all_pairs"]["r_L_mean"], 3), round(a["all_pairs"]["r_U_mean"], 3), round(a["all_pairs"]["r_R_poisson_mean"], 3),
                  "sorted", res["columns_sorted_by_cornet_in_every_session"], flush=True)
    json.dump(out, open(out_path, "w"), indent=1)


if __name__ == "__main__":
    main()
