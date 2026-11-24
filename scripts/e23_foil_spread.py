"""E23: the spread across foils of shared depression, as a function of input
share a, inputs per cell K, familiarity cells N, list length L and readout
(docs/e23_protocol.md). Arithmetic on E22's cached TE stand-in codes; no
module run, no study loop.

    python scripts/e23_foil_spread.py [--codes-dir DIR]

DIR holds e22_codes_a0.067.pt and e22_codes_a0.24.pt (built by
`python scripts/e22_probe.py codes`; default results/logs). Writes
results/e23_foil_spread.json.
"""

import argparse
import importlib.util
import json
import math
import sys
from pathlib import Path
from statistics import NormalDist

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

RESULTS = REPO / "results"
DENSITIES = (0.067, 0.24)
ND = NormalDist()
Z_R = ND.inv_cdf(0.80) - ND.inv_cdf(0.28)
SEED, LIST = 300, 0
KIRWAN_LIST = 30          # study block, Kirwan and colleagues 2012, Methods 2.3
D_GRID = (0.0011, 0.01, 0.05, 0.13, 0.21, 0.385, 0.56)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def weighted_S(S, X, v):
    """Summed shared share seen through input weights v: for each test picture
    x, sum_j v_j x_j n_j / sum_j v_j x_j, n_j = studied pictures with j active."""
    nj = S.sum(0).double()
    Xd = X.double()
    vd = v.double()
    return (Xd * vd) @ nj / (Xd @ vd)


def first_order_z(sv, types):
    """Repeats over foils in foil sd; repeats lose more, so z = (S_r - S_f)/sd_f."""
    f = sv[types == 2]
    return ((sv[types == 0].mean() - f.mean()) / f.std()).item(), f.std().item()


def exact_z(S, X, types, v, d, repeats=None):
    """Drive-level, all orders in d: plastic drive F(x) = sum_j v_j x_j (1-d)^n_j
    / sum_j v_j x_j; repeats are lower; z = (F_f - F_r) / sd_f. Repeats are the
    test repeats, or, when `repeats` is given, those codes (the studied pictures
    of a sub-list)."""
    nj = S.sum(0).double()
    Xd, vd = X.double(), v.double()
    w = (1 - d) ** nj
    F = (Xd * vd) @ w / (Xd @ vd)
    f = F[types == 2]
    if repeats is None:
        r = F[types == 0]
    else:
        R = repeats.double()
        r = (R * vd) @ w / (R @ vd)
    return ((f.mean() - r.mean()) / f.std()).item()


def identity(S, X, types):
    """Var_x[S] = L sigma^2 + L(L-1) cbar on the list's foils."""
    foils = X[types == 2]
    ash = (foils @ S.T) / foils.sum(1, keepdim=True)          # (foils, L)
    L = ash.shape[1]
    C = torch.cov(ash.T.double())                               # (L, L), over foils
    var_sum = C.sum().item()
    sigma2 = torch.diagonal(C).mean().item()
    cbar = (C.sum() - torch.diagonal(C).sum()).item() / (L * (L - 1))
    a_u = ash.mean().item()
    sd_direct = ash.sum(1).std().item()
    return {"L": L, "a_sh_unrelated_mean": a_u, "sigma2_pairs": sigma2, "cbar_pairs": cbar,
            "var_independent_term": L * sigma2, "var_covariance_term": L * (L - 1) * cbar,
            "covariance_share_of_variance": L * (L - 1) * cbar / var_sum,
            "sd_from_identity": math.sqrt(var_sum), "sd_direct": sd_direct,
            "independent_only_sd": math.sqrt(L * sigma2),
            "z_R_first_order_cap": (1 - a_u) / sd_direct,
            "sd_need": (1 - a_u) / Z_R}


def list_length(S, X, types, ident):
    """Spread on the first L studied pictures, beside the formula with sigma^2
    and cbar held, and the L at which the formula meets the need."""
    rows = {}
    for L in (1, 2, 4, 8, 10, 16, KIRWAN_LIST, 32, 64, 128):
        sub = S[:L]
        foils = X[types == 2]
        ash = (foils @ sub.T) / foils.sum(1, keepdim=True)
        a_u = ash.mean().item()
        sd = ash.sum(1).std().item()
        formula = math.sqrt(L * ident["sigma2_pairs"] + L * (L - 1) * ident["cbar_pairs"])
        rows[L] = {"sd_direct": sd, "sd_formula": formula, "a_sh_u": a_u,
                   "z_R_first_order": (1 - a_u) / sd if sd > 0 else float("inf")}
    # need: L s2 + L(L-1) c <= need^2
    s2, c, need = ident["sigma2_pairs"], ident["cbar_pairs"], ident["sd_need"]
    b = s2 - c
    L_need = (-b + math.sqrt(b * b + 4 * c * need * need)) / (2 * c)
    return rows, L_need


def module_weights(n_in):
    """Familiarity-cell synapse count per input unit in E19's module (E22's
    construction), and the module's sizes."""
    E22 = _load("e22_probe", "e22_probe.py")
    m = E22.module(n_in, SEED * 1000 + LIST, 6.4)
    idx = m.idx[m.plastic]
    v = torch.bincount(idx.flatten(), minlength=n_in)
    return m, idx, v


def dprime_weights(m, idx, S, X, types):
    """Meyer and Rust 2018 FLD form: each familiarity cell weighted by its own
    d' for novel against familiar presentations of the same pictures (the
    list's repeats), on plastic drive, first order in d. Fitted on the
    repeats it is then tested on (in-sample)."""
    nj = S.sum(0).double()
    Xd = X.double()
    n_cells = idx.shape[0]
    # per cell: initial drive V0_c(x) = sum_{j in S_c} x_j ; loss L_c(x) = sum_{j in S_c} x_j n_j
    rows = torch.arange(n_cells).repeat_interleave(idx.shape[1])
    C = torch.sparse_coo_tensor(torch.stack([rows, idx.flatten()]), torch.ones(rows.numel(), dtype=torch.float64),
                                (n_cells, X.shape[1])).coalesce()
    V0 = torch.sparse.mm(C, Xd.T)                     # (cells, pictures)
    Lc = torch.sparse.mm(C, (Xd * nj).T)
    rep = types == 0
    signal = Lc[:, rep].mean(1)                       # mean drop at repeat, units of d
    noise = V0.std(1)                                 # sd of the novel response over pictures
    w = signal / noise
    u = torch.sparse.mm(C.transpose(0, 1).coalesce(), w[:, None]).squeeze(1)   # input weights
    return w, u, C


def poisson_v(n_in, lam, gen):
    return torch.poisson(torch.full((n_in,), float(lam), dtype=torch.float64), generator=gen)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--codes-dir", default=str(RESULTS / "logs"))
    args = p.parse_args(argv)
    torch.set_num_threads(3)
    e22 = json.loads((RESULTS / "e22_probe.json").read_text())
    out = {"z_R_need": Z_R, "list": ["evaluation", SEED, LIST], "by": {}}
    gen = torch.Generator().manual_seed(2023)
    for a in DENSITIES:
        c = torch.load(Path(args.codes_dir) / "e22_codes_a{}.pt".format(a))
        S, X, types = c["study"], c["test"], c["types"]
        n_in = S.shape[1]
        ident = identity(S, X, types)
        fo22 = e22["by"]["a{}_dv6.4".format(a)]["first_order"]
        ident["e22_sd"] = fo22["summed_a_sh_foils_sd"]
        ident["e22_cap"] = fo22["cap_z_R_first_order"]
        nj = S.sum(0).double()
        ident["n_j"] = {"mean": nj.mean().item(), "sd": nj.std().item(), "max": nj.max().item(),
                        "binomial_sd": math.sqrt(len(S) * a * (1 - a)),
                        "units_never_active": int((nj == 0).sum())}
        rows, L_need = list_length(S, X, types, ident)
        dgrid = [10 ** (-3 + 0.05 * k) for k in range(56)]
        ones_ = torch.ones(n_in)
        for L in (8, 10, 16, KIRWAN_LIST, 128):
            rows[L]["z_R_best_over_d_all_orders"] = max(exact_z(S[:L], X, types, ones_, d, repeats=S[:L])
                                                        for d in dgrid)
            rows[L]["z_R_at_d_ends_all_orders"] = [exact_z(S[:L], X, types, ones_, d, repeats=S[:L])
                                                   for d in (0.0011, 0.385)]

        # longest list at which some d in the derived range 0.0011 to 0.385 reaches z_R*, all orders
        drange = [math.exp(math.log(0.0011) + (math.log(0.385) - math.log(0.0011)) * t / 40) for t in range(41)]
        scan = {}
        for L in range(6, 41):
            scan[L] = max(exact_z(S[:L], X, types, ones_, d, repeats=S[:L]) for d in drange)
        meet = [L for L, z in scan.items() if z >= Z_R]
        rows_scan = {"best_z_in_derived_d_range": scan, "longest_L_meeting_need": max(meet) if meet else None}
        # equal weights, module weights, Poisson weights at other N K
        ones = torch.ones(n_in)
        z_eq, sd_eq = first_order_z(weighted_S(S, X, ones), types)
        m, idx, v = module_weights(n_in)
        z_mod, sd_mod = first_order_z(weighted_S(S, X, v), types)
        n_fam, K = idx.shape
        lam_model = n_fam * K / n_in
        nk = {}
        for scale in (1e-4, 1e-3, 1e-2, 0.1, 1.0, 10.0, 100.0):
            lam = lam_model * scale
            vv = poisson_v(n_in, lam, gen)
            sv = weighted_S(S, X, vv)
            ok = torch.isfinite(sv)
            sv = sv[ok]
            z, sd = first_order_z(sv, types[ok])
            nk["{:g}".format(scale)] = {"synapses_per_input": lam, "NK": n_fam * K * scale, "sd": sd, "z_R": z}
        # exact drive-level z at all orders in d, beside E22's P2 z_R (dv 6.4)
        grid22 = e22["by"]["a{}_dv6.4".format(a)]["grid"]
        exact = {}
        for d in D_GRID:
            key = min(grid22, key=lambda k: abs(math.log(float(k)) - math.log(d)))
            exact["{:g}".format(d)] = {"equal_weights": exact_z(S, X, types, ones, d),
                                       "module_weights": exact_z(S, X, types, v, d),
                                       "e22_P2_z_R_nearest_d": [float(key), grid22[key]["p2"]["z_repeat"]]}
        best_exact = max(exact_z(S, X, types, v, d) for d in [10 ** (-3 + 0.05 * k) for k in range(56)])
        # Meyer and Rust d'-weighted readout over familiarity cells
        w, u, _ = dprime_weights(m, idx, S, X, types)
        z_fld, sd_fld = first_order_z(weighted_S(S, X, u), types)
        z_fld_exact = max(exact_z(S, X, types, u, d) for d in [10 ** (-3 + 0.05 * k) for k in range(56)])
        out["by"]["a{}".format(a)] = {
            "identity": ident, "list_length": rows, "list_length_scan": rows_scan, "L_meeting_need_formula": L_need,
            "readout": {"equal_weights_first_order": {"z_R": z_eq, "sd": sd_eq},
                        "module_sum_first_order": {"z_R": z_mod, "sd": sd_mod},
                        "dprime_weighted_cells_first_order": {"z_R": z_fld, "sd": sd_fld,
                                                              "weight_cv": (w.std() / w.mean()).item(),
                                                              "input_weight_cv": (u.std() / u.mean()).item()},
                        "module_sum_best_over_d_all_orders": best_exact,
                        "dprime_weighted_best_over_d_all_orders": z_fld_exact},
            "module": {"familiarity_cells_N": n_fam, "inputs_per_cell_K": K, "input_units_M": n_in,
                       "cells_total": int(m.idx.shape[0]), "synapses_per_input_mean": v.double().mean().item(),
                       "synapses_per_input_cv": (v.double().std() / v.double().mean()).item()},
            "N_K_scan_poisson": nk, "exact_by_d": exact}
        print(json.dumps({"a": a, "sd": ident["sd_direct"], "sd_identity": ident["sd_from_identity"],
                          "cov_share": ident["covariance_share_of_variance"], "cap": ident["z_R_first_order_cap"],
                          "L_need": L_need, "z_mod": z_mod, "z_fld": z_fld, "best_exact": best_exact,
                          "z_fld_exact": z_fld_exact}), flush=True)
        del m
    # input share: power law through the two recorded densities, extrapolated (needed, not run)
    c1 = out["by"]["a0.067"]["identity"]["z_R_first_order_cap"]
    c2 = out["by"]["a0.24"]["identity"]["z_R_first_order_cap"]
    k = math.log(c1 / c2) / math.log(0.24 / 0.067)
    out["input_share_extrapolation"] = {"exponent": k, "a_needed_first_order": 0.067 * (c1 / Z_R) ** (1 / k),
                                        "basis": "z_cap proportional to a^-k through the two cached densities"}
    print(json.dumps(out["input_share_extrapolation"]))
    (RESULTS / "e23_foil_spread.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
