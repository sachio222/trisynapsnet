"""E25: recorded IT (Triple-N, Li and colleagues 2026, CC BY 4.0) against the TE stand-in.

Step 1: per-unit half-peak share, lifetime sparseness, signal correlation and its
dependence on pair breadth. Step 2: the recorded half-peak code as the familiarity
module's input, through E23's identity, at the E22 per-viewing depression ends.
See docs/e25_protocol.md. Arithmetic only; no module run.

usage: python -I scripts/e25_recorded_it.py <assy_Li2026_Assembly.nc> <out.json>
The data file is read from where it was downloaded and is never committed.
"""
import json
import sys

import netCDF4
import numpy as np

D_ENDS = (0.0011, 0.385)
D_RANGE = list(np.geomspace(0.0011, 0.385, 15))
SEED = 25


def q(x, ps=(0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95)):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    return {"n": int(x.size), "mean": float(x.mean()), "sd": float(x.std(ddof=1)), "median": float(np.median(x)),
            "quantiles": {str(p): float(np.quantile(x, p)) for p in ps}}


def load(path):
    d = netCDF4.Dataset(path)
    g = lambda k: np.asarray(d.variables[k][:])  # noqa: E731
    meta = {k: g(k).astype(str) for k in ("region", "unittype", "neuroid_id", "arealabel", "animal")}
    meta["rel"] = g("reliability_window").astype(float)
    R = np.asarray(d.variables["data"][:, :, 0], dtype=np.float32)  # images x units
    return R, meta


def unit_sets(meta):
    it = meta["region"] == "IT"
    rel = np.nan_to_num(meta["rel"], nan=-1) > 0.4
    su, mua, ns = (meta["unittype"] == t for t in ("SU", "MUA", "NonSom"))
    ant = np.array([a.startswith("A") for a in meta["arealabel"]])
    return {"SU_reliable": it & su & rel, "MUA_reliable": it & mua & rel, "all_reliable": it & rel,
            "SU_anterior_reliable": it & su & rel & ant, "SU_all": it & su}


def lifetime_S(R):
    n = R.shape[0]
    m1, m2 = R.mean(0), (R.astype(float) ** 2).mean(0)
    ok = m2 > 0
    S = np.full(R.shape[1], np.nan)
    S[ok] = (1 - m1[ok] ** 2 / m2[ok]) / (1 - 1 / n)
    return S


def half_peak_code(R):
    pk = R.max(0)
    return (R > 0.5 * pk[None, :]) & (pk[None, :] > 0)


def corr_matrix(X):
    X = X.astype(np.float64)
    Z = X - X.mean(0)
    sd = Z.std(0)
    sd[sd == 0] = np.nan
    Z = Z / sd
    return ((Z.T @ Z) / X.shape[0]).astype(np.float32)


STEP1_CAP = 6000  # larger sets get a random subset of units for the pair statistics


def step1(R, meta, mask, name):
    mask = mask.copy()
    n_all = int(mask.sum())
    if n_all > STEP1_CAP:
        idx = np.where(mask)[0]
        drop = np.random.default_rng(SEED + 1).choice(idx, n_all - STEP1_CAP, replace=False)
        mask[drop] = False
    X = R[:, mask].astype(np.float64)
    keep = X.std(0) > 0
    X = X[:, keep]
    rel = meta["rel"][mask][keep]
    ses = np.array([i.split(".")[0] for i in meta["neuroid_id"][mask][keep]])
    B = half_peak_code(X)
    p = B.mean(0)
    S = lifetime_S(np.clip(X, 0, None))
    out = {"units_in_set": n_all, "units": int(X.shape[1]), "units_dropped_zero_variance": int((~keep).sum()),
           "share_half_peak": q(p), "share_zero": float((p == 0).mean()),
           "lifetime_S": q(S)}
    C = corr_matrix(X)
    iu = np.triu_indices(X.shape[1], 1)
    r = C[iu].astype(float)
    same = ses[iu[0]] == ses[iu[1]]
    rc = r / np.sqrt(np.clip(rel[iu[0]], 1e-3, None) * np.clip(rel[iu[1]], 1e-3, None))
    out["signal_r_all_pairs"] = q(r)
    out["signal_r_corrected_all_pairs"] = q(rc)
    out["signal_r_within_session"] = q(r[same]) if same.any() else None
    out["signal_r_across_session"] = q(r[~same])
    pS = 0.5 * (S[iu[0]] + S[iu[1]])
    pp = 0.5 * (p[iu[0]] + p[iu[1]])
    ok = np.isfinite(pS) & np.isfinite(r)
    out["r_pair_mean_S_vs_signal_r"] = float(np.corrcoef(pS[ok], r[ok])[0, 1])
    out["r_pair_mean_share_vs_signal_r"] = float(np.corrcoef(pp[ok], r[ok])[0, 1])
    if same.sum() > 100:
        o2 = ok & same
        out["r_pair_mean_S_vs_signal_r_within_session"] = float(np.corrcoef(pS[o2], r[o2])[0, 1])
    # decile of share for each unit of a pair
    edges = np.quantile(p, np.linspace(0, 1, 11))
    dec = np.clip(np.searchsorted(edges, p, side="right") - 1, 0, 9)
    tab = np.full((10, 10), np.nan)
    for a in range(10):
        for b in range(a, 10):
            m = ((dec[iu[0]] == a) & (dec[iu[1]] == b)) | ((dec[iu[0]] == b) & (dec[iu[1]] == a))
            if m.any():
                tab[a, b] = tab[b, a] = r[m].mean()
    out["share_decile_edges"] = edges.tolist()
    out["mean_signal_r_by_share_decile"] = tab.tolist()
    # binary code correlation (phi), all and broadest tenth
    Bf = B[:, p > 0]
    pf = p[p > 0]
    P = corr_matrix(Bf.astype(np.float32))
    iu2 = np.triu_indices(Bf.shape[1], 1)
    phi = P[iu2].astype(float)
    out["phi_all_pairs"] = q(phi)
    top = pf >= np.quantile(pf, 0.9)
    Pt = P[np.ix_(top, top)]
    it2 = np.triu_indices(top.sum(), 1)
    out["phi_broadest_tenth"] = q(Pt[it2].astype(float))
    bot = pf <= np.quantile(pf, 0.5)
    Pb = P[np.ix_(bot, bot)]
    ib = np.triu_indices(bot.sum(), 1)
    out["phi_narrower_half"] = q(Pb[ib].astype(float))
    pic = (B.astype(float) @ p) / np.maximum(B.sum(1), 1)
    out["image_mean_share_of_active_units"] = q(pic[B.sum(1) > 0])
    out["images_with_no_active_unit"] = int((B.sum(1) == 0).sum())
    out["active_units_per_image"] = q(B.sum(1))
    print(name, "units", X.shape[1], "share median", round(float(np.median(p)), 4),
          "r mean", round(float(r.mean()), 4), "r(S, r)", round(out["r_pair_mean_S_vs_signal_r"], 3),
          "phi top/all", round(float(Pt[it2].mean()), 4), round(float(phi.mean()), 4),
          "pic sd", round(float(pic.std()), 4), flush=True)
    return out


def separations(study, foils, lures, repeats=None):
    study, foils, lures = (np.asarray(X, float) for X in (study, foils, lures))
    repeats = study if repeats is None else np.asarray(repeats, float)
    empty = {"foils": int((foils.sum(1) == 0).sum()), "lures": int((lures.sum(1) == 0).sum()),
             "repeats": int((repeats.sum(1) == 0).sum())}
    foils, lures, repeats = (X[X.sum(1) > 0] for X in (foils, lures, repeats))
    nj = study.sum(0)
    ssum = lambda X: (X @ nj) / X.sum(1)  # noqa: E731
    sf, sr, sl = ssum(foils), ssum(repeats), ssum(lures)
    ash = (foils @ study.T) / foils.sum(1, keepdims=True)
    ash_l = np.array([(lures[i] @ study[i]) / lures[i].sum() for i in range(min(len(lures), len(study)))])
    L = study.shape[0]
    var_p = ash.var(0, ddof=1).mean()
    Cv = np.cov(ash.T)
    cbar = (Cv.sum() - np.trace(Cv)) / (L * (L - 1))
    a_u = ash.mean()
    out = {"a_sh_u": float(a_u), "a_sh_lure": float(ash_l.mean()),
           "lure_transfer": float((ash_l.mean() - a_u) / (1 - a_u)),
           "sd_S_foils": float(sf.std(ddof=1)), "sigma2": float(var_p), "cbar": float(cbar),
           "cov_share_of_var": float(L * (L - 1) * cbar / (L * var_p + L * (L - 1) * cbar)),
           "z_R_first": float((sr.mean() - sf.mean()) / sf.std(ddof=1)),
           "z_L_first": float((sl.mean() - sf.mean()) / sf.std(ddof=1)), "empty": empty, "n_foils": int(len(foils))}

    def allord(d):
        w = (1 - d) ** nj
        F = lambda X: (X @ w) / X.sum(1)  # noqa: E731
        f, r, lu = F(foils), F(repeats), F(lures)
        return float((f.mean() - r.mean()) / f.std(ddof=1)), float((f.mean() - lu.mean()) / f.std(ddof=1))

    out["at_d_ends"] = {str(d): dict(zip(("z_R", "z_L"), allord(d))) for d in D_ENDS}
    grid = [allord(d) for d in D_RANGE]
    out["best_in_range"] = {"z_R": max(g[0] for g in grid), "z_L": max(g[1] for g in grid)}
    return out


def nn_lures(Xz, study_idx, pool_idx):
    """Nearest non-studied image by Pearson r of z-scored population vectors."""
    V = Xz - Xz.mean(1, keepdims=True)
    V /= np.linalg.norm(V, axis=1, keepdims=True)
    sims = V[study_idx] @ V[pool_idx].T
    k = sims.argmax(1)
    return pool_idx[k], sims[np.arange(len(study_idx)), k]


def summarise(rows):
    keys = ["a_sh_u", "lure_transfer", "sd_S_foils", "cov_share_of_var", "z_R_first", "z_L_first", "nn_lure_r"]
    out = {k: {"mean": float(np.mean([r[k] for r in rows])), "sd": float(np.std([r[k] for r in rows], ddof=1))}
           for k in keys if k in rows[0]}
    for d in map(str, D_ENDS):
        for z in ("z_R", "z_L"):
            v = [r["at_d_ends"][d][z] for r in rows]
            out["{}@{}".format(z, d)] = {"mean": float(np.mean(v)), "sd": float(np.std(v, ddof=1))}
    for z in ("z_R", "z_L"):
        out[z + "@best_in_range"] = float(np.mean([r["best_in_range"][z] for r in rows]))
    return out


def run_lists(X, lists, rng, code="half_peak", noise_n=None, rel=None, shuffle=False):
    n_img = X.shape[0]
    Xz = (X - X.mean(0)) / X.std(0)
    pk = X.max(0)
    B = X > 0.5 * pk
    if shuffle:
        B = np.stack([rng.permutation(B[:, j]) for j in range(B.shape[1])], 1)
    if noise_n is not None:
        V = X.var(0)
        sd_e = np.sqrt(noise_n * np.clip(1 - rel, 0, None) * V)

        def view(idx):
            Y = np.clip(X[idx] + rng.standard_normal((len(idx), X.shape[1])) * sd_e, 0, None)
            return Y > 0.5 * pk
    else:
        view = lambda idx: B[idx]  # noqa: E731
    rows = []
    for study_idx in lists:
        pool = np.setdiff1d(np.arange(n_img), study_idx)
        lure_idx, lr = nn_lures(Xz, study_idx, pool)
        foil_idx = np.setdiff1d(pool, lure_idx)
        res = separations(view(study_idx), view(foil_idx), view(lure_idx),
                          repeats=view(study_idx) if noise_n is not None else None)
        res["nn_lure_r"] = float(lr.mean())
        rows.append(res)
    return summarise(rows), rows


def main():
    path, out_path = sys.argv[1], sys.argv[2]
    R, meta = load(path)
    sets = unit_sets(meta)
    out = {"data": "Triple-N, Brain-Score Li2026 static, 70-170 ms mean rate over repeats",
           "unit_sets": {k: int(v.sum()) for k, v in sets.items()}, "step1": {}, "step2": {}}
    for name in ("SU_reliable", "SU_anterior_reliable", "SU_all", "MUA_reliable"):
        out["step1"][name] = step1(R, meta, sets[name], name)
        json.dump(out, open(out_path, "w"), indent=1)
    rng = np.random.default_rng(SEED)
    lists = {30: [rng.choice(1000, 30, replace=False) for _ in range(20)],
             128: [rng.choice(1000, 128, replace=False) for _ in range(10)]}
    for name in ("SU_reliable", "SU_anterior_reliable", "MUA_reliable", "all_reliable"):
        X = R[:, sets[name]].astype(np.float64)
        keep = X.std(0) > 0
        X, rel = X[:, keep], meta["rel"][sets[name]][keep]
        res = {}
        for L, ls in lists.items():
            res["L{}".format(L)] = {"recorded": run_lists(X, ls, rng)[0]}
            res["L{}".format(L)]["shuffled"] = run_lists(X, ls[:5], rng, shuffle=True)[0]
            if name == "SU_reliable":
                for n in (4, 8):
                    res["L{}".format(L)]["trial_noise_n{}".format(n)] = run_lists(X, ls[:5], rng, noise_n=n, rel=rel)[0]
                for m in (1000, 2000):
                    sub = rng.choice(X.shape[1], m, replace=False)
                    res["L{}".format(L)]["subset_{}".format(m)] = run_lists(X[:, sub], ls[:10], rng)[0]
            s = res["L{}".format(L)]["recorded"]
            print(name, L, "z_R first", round(s["z_R_first"]["mean"], 3),
                  "z_R d ends", round(s["z_R@0.0011"]["mean"], 3), round(s["z_R@0.385"]["mean"], 3),
                  "z_L d ends", round(s["z_L@0.0011"]["mean"], 3), round(s["z_L@0.385"]["mean"], 3),
                  "T", round(s["lure_transfer"]["mean"], 3),
                  "shuffled z_R@0.385", round(res["L{}".format(L)]["shuffled"]["z_R@0.385"]["mean"], 3), flush=True)
        out["step2"][name] = res
        json.dump(out, open(out_path, "w"), indent=1)


if __name__ == "__main__":
    main()
