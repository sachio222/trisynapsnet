"""E26 step 2: the recorded single-exposure suppression d_vivo (Jannuzi and colleagues 2026)
as the per-viewing depression d in E25's all-order separation, on the Triple-N reliable IT
single-unit half-peak code (Li and colleagues 2026, CC BY 4.0), with and without recorded
single-trial noise. See docs/e26_protocol.md. Arithmetic only; no module run.

usage: python -I scripts/e26_model_separation.py <assy_Li2026_Assembly.nc> <e26_invivo_suppression.json> <out.json>
The data file is read where it was downloaded and is never committed.
"""
import json
import sys

import h5py
import numpy as np

SEED_LISTS = 25  # E25's lists
SEED = 2601
T_RANGE = (0.29, 0.41)  # E25: recorded IT lure transfer over a Poisson repeat
E25_ENDS = (0.0011, 0.385)


def load(path):
    f = h5py.File(path, "r")
    s = lambda k: f[k][:].astype(str)  # noqa: E731
    it = s("region") == "IT"
    su = s("unittype") == "SU"
    rel = np.nan_to_num(f["reliability_window"][:].astype(float), nan=-1) > 0.4
    m = it & su & rel
    R = np.asarray(f["data"][:, :, 0], dtype=np.float64)[:, m]
    return R[:, R.std(0) > 0]


def nn_lures(Xz, study_idx, pool_idx):
    V = Xz - Xz.mean(1, keepdims=True)
    V /= np.linalg.norm(V, axis=1, keepdims=True)
    sims = V[study_idx] @ V[pool_idx].T
    return pool_idx[sims.argmax(1)]


def z_R_at(study, foils, repeats, d):
    nj = study.sum(0)
    w = (1 - d) ** nj
    keep = lambda X: X[X.sum(1) > 0]  # noqa: E731
    foils, repeats = keep(foils), keep(repeats)
    F = lambda X: (X @ w) / X.sum(1)  # noqa: E731
    f, r = F(foils), F(repeats)
    return float((f.mean() - r.mean()) / f.std(ddof=1))


def run(X, lists, rng, ds, rho=None):
    """rho: None (noiseless), a scalar, or a per-unit array of noise-to-signal variance ratios."""
    pk = X.max(0)
    B = X > 0.5 * pk
    Xz = (X - X.mean(0)) / X.std(0)
    if rho is not None:
        sd_e = np.sqrt(np.asarray(rho, float) * X.var(0))

        def view(idx):
            Y = np.clip(X[idx] + rng.standard_normal((len(idx), X.shape[1])) * sd_e, 0, None)
            return Y > 0.5 * pk
    else:
        view = lambda idx: B[idx]  # noqa: E731
    rows = {str(d): [] for d in ds}
    for study_idx in lists:
        pool = np.setdiff1d(np.arange(X.shape[0]), study_idx)
        lure_idx = nn_lures(Xz, study_idx, pool)
        foil_idx = np.setdiff1d(pool, lure_idx)
        st, fo = view(study_idx), view(foil_idx)
        rp = view(study_idx) if rho is not None else st
        for d in ds:
            rows[str(d)].append(z_R_at(st, fo, rp, d))
    return {k: {"z_R_mean": float(np.mean(v)), "z_R_sd_over_lists": float(np.std(v, ddof=1)),
                "z_L_from_T": [float(T_RANGE[0] * np.mean(v)), float(T_RANGE[1] * np.mean(v))]}
            for k, v in rows.items()}


def main():
    path, sup_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    sup = json.load(open(sup_path))
    X = load(path)
    lr = np.random.default_rng(SEED_LISTS)
    lists = {30: [lr.choice(1000, 30, replace=False) for _ in range(20)],
             128: [lr.choice(1000, 128, replace=False) for _ in range(10)]}
    dv = {}
    for m in ("FR", "VE", "FV"):
        f = sup["fam"][m]["300_500ms"]
        dv[m] = {"d": f["d_pooled"], "ci95": f["d_pooled_ci95"], "rho_q": f["noise"]["rho_noise_over_signal"]}
    ds = sorted({round(v, 6) for m in dv for v in [dv[m]["d"], *dv[m]["ci95"]]} | set(E25_ENDS))
    rho_all = np.array(sup["rho_main_window"]["FV"])
    rng = np.random.default_rng(SEED)
    out = {"units": int(X.shape[1]), "d_values": ds, "d_vivo": dv, "T_range": T_RANGE, "conditions": {}}
    conds = [("noiseless", None),
             ("noise_rho_median", dv["FV"]["rho_q"]["median"]),
             ("noise_rho_q25", dv["FV"]["rho_q"]["q25"]),
             ("noise_rho_q75", dv["FV"]["rho_q"]["q75"]),
             ("noise_rho_per_unit_draw", rng.choice(rho_all, X.shape[1], replace=True)),
             ("noise_rho_pooled_sum_ratio", sup["fam"]["FV"]["300_500ms"]["noise"]["pooled_rho_sum_noise_over_sum_signal"])]
    for name, rho in conds:
        out["conditions"][name] = {}
        for L, ls in lists.items():
            use = ls if rho is None else ls[:10] if L == 30 else ls[:5]
            out["conditions"][name]["L{}".format(L)] = run(X, use, rng, ds, rho)
            r = out["conditions"][name]["L{}".format(L)]
            print(name, L, {k: round(v["z_R_mean"], 3) for k, v in r.items()}, flush=True)
        json.dump(out, open(out_path, "w"), indent=1)


if __name__ == "__main__":
    main()
