"""E22 part 2: lure and repeat separation from foils for E19's module fed
from the TE stand-in, at the derived per-viewing depression (docs/e22_protocol.md).

Under E19's rule every familiarity cell's rate is above zero for any drive,
so every familiarity cell is depressed at every viewing, and after the study
list each plastic synapse from input unit j has weight (1 - d)^(n_j), with
n_j the number of studied pictures in which j is active. The probe sets those
weights directly and reads every test picture's rates, so no study loop runs.
`check` runs the study loop once and compares.

    codes   TE stand-in codes for evaluation seed 300, list 0 (E21's vision
            code, all filters, interest filter, top share a); saved under
            results/logs/e22_codes_a{a}.pt (gitignored)
    probe   z_R, z_L, T_L, foil kept for P1 to P3 at the derived ends and on a
            d grid, first-order terms, and the d with z_R = z_R* (needed, not run);
            writes results/e22_probe.json
    check   the study loop at one setting against the closed form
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
import torch.nn.functional as F  # noqa: E402

from trisynapsnet.eval import familiarity as fm  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402
from trisynapsnet.model import entorhinal as ec  # noqa: E402
from trisynapsnet.model import perirhinal as pr  # noqa: E402

RESULTS = REPO / "results"
LOGS = RESULTS / "logs"
DENSITIES = (0.067, 0.24)
DVS = (6.4, 10.4)
SPLIT, SEED, LIST = "evaluation", 300, 0
ND = NormalDist()
Z_R = ND.inv_cdf(0.80) - ND.inv_cdf(0.28)
Z_L = ND.inv_cdf(0.54) - ND.inv_cdf(0.28)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def code_path(a):
    return LOGS / "e22_codes_a{}.pt".format(a)


# ---------------------------------------------------------------- codes

def dense_encoder(split):
    class Dense(rc.Encoder):
        @torch.no_grad()
        def encode(self, images, batch=16):
            vc = self.vc
            outs = []
            for s in range(0, len(images), batch):
                z = vc.feature_map(images[s:s + batch], k=vc.encoder.out_channels)
                outs.append(F.max_pool2d(z, vc.pool, vc.pool).flatten(1))
            return torch.cat(outs)
    return Dense(split)


def te_codes(split, seed, i, codes, enc, densities=DENSITIES):
    """Study and test codes (types, paired, level as E18) at each density."""
    from trisynapsnet.eval import ca3space
    lst, _, _ = fm.build(split, seed, i, codes)
    mags = [x["magnitude"] for x in json.loads((RESULTS / "e8b_lure_levels.json").read_text())["levels"]]
    s_idx = [codes.index(c, d) for c, d in lst["study"].tolist()]
    t_idx = [codes.index(c, d) for c, d in lst["test"].tolist()]
    S = enc.encode(enc.images(s_idx))
    T = enc.encode(enc.images(t_idx))
    L, level, paired = rc.closer_lures(enc, codes, lst, mags, ca3space.generator(
        "e8b distort", split, fm.LOAD, fm.PER_CHAR, seed, i))
    types = torch.cat([lst["types"], torch.full((len(level),), 3, dtype=lst["types"].dtype)])
    pair = torch.cat([lst["paired"], paired])
    lev = torch.cat([torch.zeros(len(lst["types"]), dtype=torch.long), level])
    out = {}
    for a in densities:
        out[a] = {"study": ec.top_share(S, a).float(), "test": ec.top_share(torch.cat([T, L]), a).float(),
                  "types": types, "paired": pair, "level": lev}
    return out


def cmd_codes(args):
    torch.set_num_threads(args.threads)
    from trisynapsnet.eval import behaviour as bh
    codes = bh.Codes(bh.encode_split(SPLIT))
    res = te_codes(SPLIT, SEED, LIST, codes, dense_encoder(SPLIT))
    for a, v in res.items():
        torch.save(v, code_path(a))
        print("a", a, "study", tuple(v["study"].shape), "test", tuple(v["test"].shape), flush=True)


# ---------------------------------------------------------------- module state

def module(n_in, list_seed, dv):
    E19 = _load("e19_run", "e19_run.py")
    s = fm.SETTINGS["s20"]
    return E19.GaussRectLTD(n_in, pr.cell_count(n_in, s["ratio"]), s["share"], pr.half_up(s["k_share"] * n_in),
                            seed=rc.derive("e11 perirhinal", list_seed), response_share=s["response_share"], dv=dv)


class Fast():
    """The module's rates for many pictures at once, with plastic weights
    (1 - d)^(n_j)."""

    def __init__(self, m):
        self.m = m
        n_cells, k = m.idx.shape
        rows = torch.arange(n_cells).repeat_interleave(k)
        C = torch.sparse_coo_tensor(torch.stack([rows, m.idx.flatten()]), torch.ones(n_cells * k),
                                    (n_cells, m.n_in)).coalesce()
        self.C = C.to_sparse_csr()
        self.Cp = C.index_select(0, m.plastic.nonzero().flatten()).coalesce().to_sparse_csr()
        self._cache = None
        # rate table r(mu), E19's grid
        E19 = _load("e19_run", "e19_run.py")
        self.mu = torch.linspace(-5.0, 45.0, 50001, dtype=torch.float64)
        v = self.mu[:, None] + E19.SIGMA * E19._Z[None, :]
        self.table = ((v - E19.D_MV).clamp_min(0) ** E19.N_EXP * E19._PHI[None, :]).sum(1)
        self.dv = m.dv

    def rates(self, X, w_in=None):
        """X (pictures, n_in) binary; w_in (n_in,) plastic input weights or None."""
        m = self.m
        if self._cache is None or self._cache[0] is not X:
            naive = (self.C @ X.T)                    # (cells, pictures)
            self._cache = (X, naive, naive.mean(0))
        _, naive, e0 = self._cache
        if w_in is None:
            e = naive
        else:
            e = naive.clone()
            e[m.plastic] = self.Cp @ (X * w_in[None, :]).T
        mu = (self.dv * e / e0[None, :]).double()
        pos = ((mu - self.mu[0]) / (self.mu[1] - self.mu[0])).clamp(0, len(self.mu) - 2)
        i0 = pos.floor().long()
        f = pos - i0
        return ((1 - f) * self.table[i0] + f * self.table[i0 + 1]).float()

    @staticmethod
    def readouts(r, plastic):
        fam = r[plastic].mean(0)
        other = r[~plastic].mean(0)
        return {"p1": -r.mean(0), "p2": -fam, "p3": 1.0 - fam / other}, fam


def separation(sig, types, level):
    foil = sig[types == 2]
    mu, sd = foil.mean().item(), foil.std().item()
    z = lambda sel: (sig[sel].mean().item() - mu) / sd if sel.any() else float("nan")  # noqa: E731
    out = {"z_repeat": z(types == 0), "z_lure_list": z(types == 1), "foil_sd": sd}
    for lv in range(1, 6):
        out["z_C{}".format(lv)] = z((types == 3) & (level == lv))
    out["z_C_all"] = z(types == 3)
    out["T_C1"] = out["z_C1"] / out["z_repeat"] if out["z_repeat"] else float("nan")
    out["T_C_all"] = out["z_C_all"] / out["z_repeat"] if out["z_repeat"] else float("nan")
    # p(old) at a criterion passing 0.28 of these foils (patients' foil rate)
    thr = torch.quantile(foil, 1 - 0.28).item()
    p = lambda sel: (sig[sel] > thr).double().mean().item()  # noqa: E731
    out["p_old_028"] = {"repeat": p(types == 0), "foil": p(types == 2), "C1": p((types == 3) & (level == 1)),
                        "C_all": p(types == 3), "lure_list": p(types == 1)}
    out["excess_028_C_all"] = out["p_old_028"]["C_all"] - out["p_old_028"]["foil"]
    return out


def first_order(study, test, types, paired, level):
    """Shared shares a_sh(p, x) = |p & x| / |x| and the foils' summed shared share."""
    inter = test @ study.T                            # (tests, studies)
    ash = inter / test.sum(1, keepdim=True)
    foils = (types == 2)
    a_u = ash[foils].mean().item()
    summed = ash[foils].sum(1)
    out = {"a_sh_unrelated_mean": a_u, "a_sh_unrelated_sd_pairs": ash[foils].std().item(),
           "summed_a_sh_foils_mean": summed.mean().item(), "summed_a_sh_foils_sd": summed.std().item(),
           "cap_z_R_first_order": (1 - a_u) / summed.std().item()}
    for lv in range(1, 6):
        sel = ((types == 3) & (level == lv)).nonzero().flatten()
        a_l = torch.stack([ash[j, paired[j]] for j in sel]).mean().item()
        out["a_sh_C{}".format(lv)] = a_l
        out["T_first_order_C{}".format(lv)] = (a_l - a_u) / (1 - a_u)
    return out


def evaluate(fast, X, types, level, nj, d):
    w = (1 - d) ** nj
    r = fast.rates(X, w)
    sig, fam = Fast.readouts(r, fast.m.plastic)
    if getattr(fast, "fam0", None) is None:
        fast.fam0 = Fast.readouts(fast.rates(X, None), fast.m.plastic)[1]
    kept = (fam / fast.fam0)
    out = {k: separation(v, types, level) for k, v in sig.items()}
    out["kept_fam"] = {"foil": kept[types == 2].mean().item(), "repeat": kept[types == 0].mean().item(),
                       "C1": kept[(types == 3) & (level == 1)].mean().item()}
    return out


def cmd_probe(args):
    torch.set_num_threads(args.threads)
    pv = json.loads((RESULTS / "e22_per_viewing.json").read_text())
    ends = pv["range_geometric_ends"]
    grid = sorted(set([ends[0], ends[1], 0.014, 0.13, 0.21] + [10 ** (-3 + 0.25 * k) for k in range(12)]))
    res = {"ends": ends, "z_R_need": Z_R, "z_L_need": Z_L, "T_need": Z_L / Z_R, "list": [SPLIT, SEED, LIST],
           "codes": "E21 vision code, all filters, interest filter, top share a", "by": {}}
    for a in DENSITIES:
        c = torch.load(code_path(a))
        S, X, types, level, paired = c["study"], c["test"], c["types"], c["level"], c["paired"]
        nj = S.sum(0)
        fo = first_order(S, X, types, paired, level)
        for dv in DVS:
            m = module(S.shape[1], SEED * 1000 + LIST, dv)
            fast = Fast(m)
            r0 = fast.rates(X, None)
            sig0, fam0 = Fast.readouts(r0, m.plastic)
            init_cv = {k: (v[types == 2].std() / v[types == 2].abs().mean()).item() for k, v in sig0.items()}
            rows = {}
            for d in grid:
                rows["{:.6g}".format(d)] = evaluate(fast, X, types, level, nj, d)
                e = rows["{:.6g}".format(d)]["p2"]
                print("a {} dv {} d {:.5f} P2 z_R {:.3f} z_C1 {:.3f} z_Call {:.3f} T_C1 {:.3f} exc028 {:.3f}".format(
                    a, dv, d, e["z_repeat"], e["z_C1"], e["z_C_all"], e["T_C1"], e["excess_028_C_all"]), flush=True)
            # d with z_R = Z_R on P2 (needed, not run), by bisection on log d
            def zr(d):
                return evaluate(fast, X, types, level, nj, d)["p2"]["z_repeat"]
            need = None
            lo, hi = 1e-4, 0.6
            if (zr(lo) - Z_R) * (zr(hi) - Z_R) < 0:
                for _ in range(16):
                    mid = math.sqrt(lo * hi)
                    if zr(mid) < Z_R:
                        lo = mid
                    else:
                        hi = mid
                need = math.sqrt(lo * hi)
            res["by"]["a{}_dv{}".format(a, dv)] = {"first_order": fo, "initial_foil_cv": init_cv,
                                                    "d_for_z_R_need_P2": need,
                                                    "at_need": evaluate(fast, X, types, level, nj, need) if need else None,
                                                    "grid": rows,
                                                    "low_end": rows["{:.6g}".format(ends[0])],
                                                    "high_end": rows["{:.6g}".format(ends[1])]}
            print("a", a, "dv", dv, "need d", need, "first order", json.dumps(fo), flush=True)
            del m, fast
        (RESULTS / "e22_probe.json").write_text(json.dumps(res, indent=1))


def cmd_check(args):
    """Study loop at a = 0.067, dv 6.4, d = 0.13 against the closed form."""
    torch.set_num_threads(args.threads)
    c = torch.load(code_path(0.067))
    S = c["study"]
    m = module(S.shape[1], SEED * 1000 + LIST, 6.4)
    for x in S:
        m.view(x, args.d)
    w_loop = m.w[m.plastic]
    nj = S.sum(0)
    w_closed = ((1 - args.d) ** nj)[m.idx[m.plastic]]
    diff = (w_loop - w_closed).abs().max().item()
    out = {"d": args.d, "max_abs_weight_difference": diff, "plastic_synapses": int(w_loop.numel())}
    print(json.dumps(out))
    (RESULTS / "e22_check.json").write_text(json.dumps(out, indent=1))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="command", required=True)
    for name, f in (("codes", cmd_codes), ("probe", cmd_probe), ("check", cmd_check)):
        q = sub.add_parser(name)
        q.add_argument("--threads", type=int, default=3)
        q.add_argument("--d", type=float, default=0.13)
        q.set_defaults(func=f)
    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    main()
