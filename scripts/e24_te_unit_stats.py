"""E24: the TE stand-in's per-unit response shares, sparseness and unit
correlations against recorded IT, and the foil spread and separations for
synthetic codes whose units follow the recorded distribution
(docs/e24_protocol.md). Arithmetic only; no module run, no study loop.

    python scripts/e24_te_unit_stats.py graded      # rebuild E22's graded vision code (results/logs, gitignored)
    python scripts/e24_te_unit_stats.py standin     # Omniglot stand-in stats and shuffle control
    python scripts/e24_te_unit_stats.py photos MANIFEST LURE_DIR FOIL_DIR
    python scripts/e24_te_unit_stats.py synth       # recorded-matched synthetic codes
    python scripts/e24_te_unit_stats.py merge       # results/e24_te_unit_stats.json

Parts go to results/e24_parts/*.json.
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

import numpy as np  # noqa: E402
import torch  # noqa: E402

RESULTS = REPO / "results"
LOGS = RESULTS / "logs"
PARTS = RESULTS / "e24_parts"
E22_LOGS = REPO.parent / "trisynapsnet-e22" / "results" / "logs"
DENSITIES = (0.067, 0.24)
ND = NormalDist()
Z_R = ND.inv_cdf(0.80) - ND.inv_cdf(0.28)
Z_L = ND.inv_cdf(0.54) - ND.inv_cdf(0.28)
D_ENDS = (0.0011, 0.385)
D_RANGE = [math.exp(math.log(0.0011) + (math.log(0.385) - math.log(0.0011)) * t / 40) for t in range(41)]
LISTS = (30, 128)
M_UNITS = 20449

# recorded values (results/source_data/e24_sources.json)
RD_MEAN, RD_MEDIAN, RD_N = 0.094, 0.067, 142            # Rust and DiCarlo 2012, over half of peak
RD_SD = {"low": 0.005 * math.sqrt(RD_N), "central": 0.01 * math.sqrt(RD_N), "high": 0.015 * math.sqrt(RD_N)}
MS_MEDIAN = 0.24                                          # Mruczek and Sheinberg 2012, over 25% of max
SIGNAL_R = {"median": 0.07, "adjacent": 0.24}             # Tamura, Mori and Kaneko 2014
NOISE_R = {"median": 0.02, "adjacent": 0.09}
LURE_Q = (0.58, 0.61)                                     # stand-in closest-lure transfer, E22


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def q(x, ps=(0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95, 0.99)):
    x = np.asarray(x, dtype=float)
    return {"mean": float(x.mean()), "sd": float(x.std(ddof=1)), "median": float(np.median(x)),
            "min": float(x.min()), "max": float(x.max()),
            "quantiles": {str(p): float(np.quantile(x, p)) for p in ps}}


def lifetime_sparseness(R):
    """Rolls-Tovee a per unit over pictures (rows), rescaled S = (1 - a)/(1 - 1/n);
    units with no response are left out."""
    R = R.double()
    n = R.shape[0]
    m1 = R.mean(0)
    m2 = (R ** 2).mean(0)
    ok = m2 > 0
    a = m1[ok] ** 2 / m2[ok]
    return ((1 - a) / (1 - 1 / n)).numpy(), int((~ok).sum())


def half_peak_share(R):
    R = R.double()
    pk = R.max(0).values
    ok = pk > 0
    return (R[:, ok] > 0.5 * pk[ok]).double().mean(0).numpy()


def pair_corr(R, n_pairs=200000, seed=0, units=None, return_idx=False):
    """Pearson r over pictures for random unit pairs with nonzero variance
    (drawn from `units` if given)."""
    R = R.double()
    sd = R.std(0)
    ok = sd > 0
    if units is not None:
        ok = ok & units
    idx = ok.nonzero().flatten()
    g = torch.Generator().manual_seed(seed)
    i = idx[torch.randint(len(idx), (n_pairs,), generator=g)]
    j = idx[torch.randint(len(idx), (n_pairs,), generator=g)]
    keep = i != j
    i, j = i[keep], j[keep]
    Z = (R - R.mean(0)) / torch.where(sd > 0, sd, torch.ones_like(sd))
    r = (Z[:, i] * Z[:, j]).sum(0) / (R.shape[0] - 1)
    if return_idx:
        return r.numpy(), i.numpy(), j.numpy()
    return r.numpy()


def unit_stats(B, G=None):
    """Per-unit stats over pictures (rows) of binary code B, and graded G if given."""
    p = B.double().mean(0).numpy()
    S_bin, silent = lifetime_sparseness(B)
    out = {"pictures": int(B.shape[0]), "units": int(B.shape[1]),
           "share_per_unit": q(p), "silent_units_share": float((p == 0).mean()),
           "share_over_half_units": float((p > 0.5).mean()),
           "S_binary": q(S_bin), "phi_pairs": q(pair_corr(B))}
    pt = torch.tensor(p)
    broad = (pt >= torch.quantile(pt, 0.9)) & (pt < 1)
    out["units_always_active_share"] = float((p == 1).mean())
    if int(broad.sum()) > 1:
        out["phi_pairs_top_decile_share_units"] = q(pair_corr(B, units=broad))
    Bd = B.double()
    pic = (Bd @ pt) / Bd.sum(1)
    out["picture_mean_unit_share"] = q(pic.numpy())
    if G is not None:
        Gp = G.clamp(min=0)
        S_g, sil_g = lifetime_sparseness(Gp)
        r, i, j = pair_corr(G, return_idx=True)
        m1 = Gp.double().mean(0)
        m2 = (Gp.double() ** 2).mean(0)
        Su = torch.where(m2 > 0, (1 - m1 ** 2 / m2.clamp(min=1e-30)) / (1 - 1 / G.shape[0]), torch.full_like(m1, float("nan"))).numpy()
        pair_S = 0.5 * (Su[i] + Su[j])
        okp = np.isfinite(pair_S)
        out["graded"] = {"S": q(S_g), "units_never_positive": sil_g,
                         "half_peak_share": q(half_peak_share(Gp)),
                         "signal_r_pairs": q(r),
                         "r_between_pair_mean_S_and_signal_r": float(np.corrcoef(pair_S[okp], r[okp])[0, 1])}
    return out


# ---------------------------------------------------------------- separations

def separations(study, foils, lures, repeats=None):
    """First order and all orders in d. study (L, M), foils (F, M), lures (Q, M),
    repeats the test codes of the studied pictures (defaults to study)."""
    study, foils, lures = study.double(), foils.double(), lures.double()
    repeats = study if repeats is None else repeats.double()
    # a picture with no active unit has no drive to read; such pictures are dropped
    empty = {"foils": int((foils.sum(1) == 0).sum()), "lures": int((lures.sum(1) == 0).sum()),
             "repeats": int((repeats.sum(1) == 0).sum())}
    foils, lures, repeats = (X[X.sum(1) > 0] for X in (foils, lures, repeats))
    nj = study.sum(0)

    def ssum(X):
        k = X.sum(1)
        return (X @ nj) / k

    sf, sr, sl = ssum(foils), ssum(repeats), ssum(lures)
    ash_f = (foils @ study.T) / foils.sum(1, keepdim=True)
    out = {"a_sh_u": ash_f.mean().item(), "sd_S_foils": sf.std().item(),
           "z_R_first": ((sr.mean() - sf.mean()) / sf.std()).item(),
           "z_L_first": ((sl.mean() - sf.mean()) / sf.std()).item(), "empty_pictures_dropped": empty}

    def allord(d):
        w = (1 - d) ** nj
        F = lambda X: (X @ w) / X.sum(1)  # noqa: E731
        f, r, lu = F(foils), F(repeats), F(lures)
        return ((f.mean() - r.mean()) / f.std()).item(), ((f.mean() - lu.mean()) / f.std()).item()

    out["at_d_ends"] = {str(d): dict(zip(("z_R", "z_L"), allord(d))) for d in D_ENDS}
    grid = [allord(d) for d in D_RANGE]
    out["best_in_range"] = {"z_R": max(g[0] for g in grid), "z_L": max(g[1] for g in grid)}
    k = max(range(len(grid)), key=lambda t: grid[t][0])
    out["at_best_z_R"] = {"d": D_RANGE[k], "z_R": grid[k][0], "z_L": grid[k][1]}
    return out


# ---------------------------------------------------------------- graded stand-in

def cmd_graded(args):
    torch.set_num_threads(args.threads)
    e22 = _load("e22_probe", "e22_probe.py")
    from trisynapsnet.eval import behaviour as bh

    class Raw:
        @staticmethod
        def top_share(X, a):
            return X
    e22.ec = Raw
    codes = bh.Codes(bh.encode_split(e22.SPLIT))
    res = e22.te_codes(e22.SPLIT, e22.SEED, e22.LIST, codes, e22.dense_encoder(e22.SPLIT), densities=(None,))
    v = res[None]
    LOGS.mkdir(parents=True, exist_ok=True)
    torch.save({"study": v["study"], "test": v["test"], "types": v["types"]}, LOGS / "e24_graded.pt")
    print("graded", tuple(v["study"].shape), tuple(v["test"].shape), flush=True)


# ---------------------------------------------------------------- Omniglot stand-in

def shuffle_units(X, gen):
    """Permute each unit's column across pictures independently."""
    n, m = X.shape
    idx = torch.argsort(torch.rand(n, m, generator=gen), dim=0)
    return torch.gather(X, 0, idx)


def cmd_standin(args):
    torch.set_num_threads(args.threads)
    graded = None
    gp = LOGS / "e24_graded.pt"
    if gp.exists():
        graded = torch.load(gp)
    out = {"by": {}}
    gen = torch.Generator().manual_seed(2024)
    for a in DENSITIES:
        c = torch.load(E22_LOGS / "e22_codes_a{}.pt".format(a))
        S, X, types, level = c["study"], c["test"], c["types"], c["level"]
        foils = X[types == 2]
        unrel = torch.cat([S, foils])
        G = None
        if graded is not None:
            G = torch.cat([graded["study"], graded["test"][graded["types"] == 2]]).float()
        row = {"units_over_unrelated": unit_stats(unrel, G)}
        row["counts_over_128_studied"] = q(S.sum(0).numpy())
        # separations on the stand-in itself and on its shuffle (foils, repeats, closest lures C1)
        paired = c["paired"]
        sep = {}
        for L in LISTS:
            sel = (types == 3) & (level == 1) & (paired < L)
            sep[str(L)] = {"standin": separations(S[:L], foils, X[sel]), "C1_lures_used": int(sel.sum())}
            sh = []
            for rep in range(5):
                allp = shuffle_units(torch.cat([S, foils]), gen)
                Ssh, Fsh = allp[:len(S)], allp[len(S):]
                # lures on shuffled codes: bit copy from source with prob 0.6, else from a shuffled unrelated foil
                src = Ssh[torch.arange(len(Fsh)) % L]
                mask = torch.rand(Fsh.shape, generator=gen) < 0.6
                other = Fsh[torch.randperm(len(Fsh), generator=gen)]
                lur = torch.where(mask, src, other)
                sh.append(separations(Ssh[:L], Fsh, lur))
            sep[str(L)]["shuffled"] = {"z_R_first": [s["z_R_first"] for s in sh], "sd_S_foils": [s["sd_S_foils"] for s in sh],
                                       "z_L_first": [s["z_L_first"] for s in sh],
                                       "best_in_range_z_R": [s["best_in_range"]["z_R"] for s in sh]}
        row["separations"] = sep
        out["by"]["a{}".format(a)] = row
        print(a, json.dumps({k: v for k, v in row["units_over_unrelated"].items() if k in ("share_per_unit", "silent_units_share")}),
              json.dumps({L: (v["standin"]["z_R_first"], np.mean(v["shuffled"]["z_R_first"])) for L, v in sep.items()}), flush=True)
    if graded is not None:
        G = torch.cat([graded["study"], graded["test"][graded["types"] == 2]]).float()
        out["graded_only"] = unit_stats((G > 0).float(), G)
    PARTS.mkdir(parents=True, exist_ok=True)
    (PARTS / "standin.json").write_text(json.dumps(out, indent=1))


# ---------------------------------------------------------------- photographs

def cmd_photos(args):
    torch.set_num_threads(args.threads)
    import torchvision
    from PIL import Image
    from trisynapsnet.model import entorhinal as ec
    manifest = json.loads(Path(args.manifest).read_text())
    dirs = {"lure": Path(args.lure_dir), "foil": Path(args.foil_dir)}
    weights = torchvision.models.ResNet50_Weights.IMAGENET1K_V2
    net = torchvision.models.resnet50(weights=weights).eval()
    prep = weights.transforms()
    layers = ("layer3", "layer4", "avgpool")
    feats = {}
    for name in layers:
        getattr(net, name).register_forward_hook(lambda _m, _i, o, n=name: feats.__setitem__(n, o.detach().flatten(1)))

    def raw(im):
        with torch.no_grad():
            net(prep(im).unsqueeze(0))
        return {k: feats[k][0].clone() for k in layers}

    foils, first, second = [], [], []
    for m in manifest:
        ims = [Image.open(dirs[m["role"]] / x["file"]).convert("RGB") for x in m["images"]]
        if not ims:
            continue
        if m["role"] == "foil":
            foils.append(raw(ims[0]))
        elif len(ims) == 2:
            first.append(raw(ims[0]))
            second.append(raw(ims[1]))
    out = {"network": "torchvision resnet50 IMAGENET1K_V2", "foils": len(foils), "pairs": len(first), "layers": {}}
    for k in layers:
        Gf = torch.stack([f[k] for f in foils])
        G1 = torch.stack([f[k] for f in first])
        G2 = torch.stack([f[k] for f in second])
        G = torch.cat([G1, Gf])
        row = {"units": int(G.shape[1])}
        for a in DENSITIES:
            B1, Bf, B2 = (ec.top_share(x, a).float() for x in (G1, Gf, G2))
            st = unit_stats(torch.cat([B1, Bf]), G if a == DENSITIES[0] else None)
            st["separation_L30"] = separations(B1, Bf, B2)
            row["a{}".format(a)] = st
            print(k, a, st["share_per_unit"]["sd"], st["silent_units_share"], st["separation_L30"]["z_R_first"], flush=True)
        out["layers"][k] = row
    PARTS.mkdir(parents=True, exist_ok=True)
    (PARTS / "photos.json").write_text(json.dumps(out, indent=1))


# ---------------------------------------------------------------- synthetic codes

def brentq(f, lo, hi, xtol=1e-6, it=200):
    """Bisection root of f on [lo, hi] (sign change required)."""
    flo = f(lo)
    for _ in range(it):
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
        if hi - lo < xtol:
            break
    return 0.5 * (lo + hi)




def beta_median(a, b, n=400000):
    """Median of Beta(a, b) by a fixed large sample (common random numbers)."""
    rng = np.random.default_rng(777)
    return float(np.median(rng.beta(a, b, n)))


def beta_from_mean_sd(m, s):
    nu = m * (1 - m) / s ** 2 - 1
    return m * nu, (1 - m) * nu


def beta_from_mean_median(m, med):
    nu = math.exp(brentq(lambda ln: beta_median(m * math.exp(ln), (1 - m) * math.exp(ln)) - med,
                         math.log(0.05), math.log(1e4), xtol=1e-4))
    return m * nu, (1 - m) * nu


def beta_from_median_nu(med, nu):
    a = brentq(lambda x: beta_median(x, nu - x) - med, 1e-3, nu - 1e-3, xtol=1e-5)
    return a, nu - a


def distributions():
    d = {}
    for end in ("low", "high"):
        a, b = beta_from_mean_sd(RD_MEAN, RD_SD[end])
        d["beta_mean_sd_{}".format(end)] = ("beta", a, b)
    a, b = beta_from_mean_median(RD_MEAN, RD_MEDIAN)
    d["beta_mean_median"] = ("beta", a, b)
    sig = math.sqrt(2 * math.log(RD_MEAN / RD_MEDIAN))
    d["lognormal_mean_median"] = ("lognormal", math.log(RD_MEDIAN), sig)
    a2, b2 = beta_from_median_nu(MS_MEDIAN, a + b)
    d["beta_median_0.24"] = ("beta", a2, b2)
    return d


def draw_p(spec, m, gen_np):
    if spec[0] == "beta":
        p = gen_np.beta(spec[1], spec[2], m)
    else:
        p = np.exp(gen_np.normal(spec[1], spec[2], m))
    return np.clip(p, 1e-6, 1 - 1e-6)


def dist_summary(spec):
    rng = np.random.default_rng(99)
    if spec[0] == "beta":
        x = rng.beta(spec[1], spec[2], 1000000)
    else:
        x = np.exp(rng.normal(spec[1], spec[2], 1000000))
    return {"family": spec[0], "params": list(spec[1:]), "mean": float(x.mean()), "median": float(np.median(x)),
            "sd": float(x.std()), "q90": float(np.quantile(x, 0.9)), "q99": float(np.quantile(x, 0.99)),
            "share_over_0.5": float((x > 0.5).mean()), "share_over_1": float((x > 1).mean())}


class Code:
    """Binary units: active when sqrt(rs) g_pic + sqrt(rn) h_view + sqrt(1-rs-rn) e > thr_j."""

    def __init__(self, p, rs, rn, gen):
        self.thr = torch.tensor([ND.inv_cdf(1 - x) for x in p], dtype=torch.float32)
        self.rs, self.rn, self.gen = rs, rn, gen

    def pictures(self, n):
        m = len(self.thr)
        return {"g": torch.randn(n, 1, generator=self.gen), "e": torch.randn(n, m, generator=self.gen)}

    def view(self, pic, rows=None):
        g, e = pic["g"], pic["e"]
        if rows is not None:
            g, e = g[rows], e[rows]
        h = torch.randn(g.shape[0], 1, generator=self.gen)
        z = math.sqrt(self.rs) * g + math.sqrt(self.rn) * h + math.sqrt(1 - self.rs - self.rn) * e
        return (z > self.thr).float()


def mean_phi(B):
    """Mean Pearson r over pairs of units with nonzero variance."""
    B = B.double()
    sd = B.std(0)
    B = B[:, sd > 0]
    Z = (B - B.mean(0)) / B.std(0)
    C = Z.T @ Z / (B.shape[0] - 1)
    n = C.shape[0]
    return float((C.sum() - C.diagonal().sum()) / (n * (n - 1)))


def latent_for_phi(p, target, seed=5):
    """Latent rs such that the mean binary phi over unit pairs equals target."""
    def f(rs):
        gen = torch.Generator().manual_seed(seed)
        c = Code(p[:1500], rs, 0.0, gen)
        return mean_phi(c.view(c.pictures(3000))) - target
    return brentq(f, 1e-4, 0.95, xtol=1e-3)


def synth_condition(p, rs, rn, q_lure, L, n_lists, gen, n_foils=1000, n_lures=1000):
    rows = []
    for _ in range(n_lists):
        c = Code(p, rs, rn, gen)
        st = c.pictures(L)
        fo = c.pictures(n_foils)
        study = c.view(st)
        repeats = c.view(st) if rn > 0 else study
        foils = c.view(fo)
        src = torch.arange(n_lures) % L
        other = c.view(c.pictures(n_lures))
        lsrc = c.view(st, src) if rn > 0 else study[src]
        mask = torch.rand(other.shape, generator=gen) < q_lure
        lures = torch.where(mask, lsrc, other)
        s = separations(study, foils, lures, repeats)
        s["k_mean"] = foils.sum(1).mean().item()
        s["empty_foils"] = int((foils.sum(1) == 0).sum())
        rows.append(s)

    def agg(key, sub=None):
        v = [r[key] if sub is None else r[key][sub] for r in rows]
        return {"mean": float(np.mean(v)), "sd": float(np.std(v, ddof=1))}
    out = {k: agg(k) for k in ("a_sh_u", "sd_S_foils", "z_R_first", "z_L_first", "k_mean", "empty_foils")}
    for d in D_ENDS:
        out["d{}".format(d)] = {z: float(np.mean([r["at_d_ends"][str(d)][z] for r in rows])) for z in ("z_R", "z_L")}
    out["best_in_range"] = {"z_R": float(np.mean([r["best_in_range"]["z_R"] for r in rows])),
                            "z_L": float(np.mean([r["best_in_range"]["z_L"] for r in rows]))}
    out["at_best_z_R"] = {z: float(np.mean([r["at_best_z_R"][z] for r in rows])) for z in ("d", "z_R", "z_L")}
    return out


def cmd_synth(args):
    torch.set_num_threads(args.threads)
    gen = torch.Generator().manual_seed(24)
    gnp = np.random.default_rng(24)
    out = {"M": args.units, "z_R_need": Z_R, "z_L_need": Z_L, "distributions": {}, "conditions": {}}
    dists = distributions()
    for name, spec in dists.items():
        if args.dist and name != args.dist:
            continue
        gen = torch.Generator().manual_seed(24 + sum(map(ord, name)))
        gnp = np.random.default_rng(24 + sum(map(ord, name)))
        p = draw_p(spec, args.units, gnp)
        summ = dist_summary(spec)
        summ["drawn"] = {"mean": float(p.mean()), "sd": float(p.std()), "median": float(np.median(p))}
        corr = {"independent": (0.0, 0.0)}
        for lab, r in SIGNAL_R.items():
            corr["signal_{}_latent".format(lab)] = (r, 0.0)
            corr["signal_{}_phi".format(lab)] = (latent_for_phi(p, r), 0.0)
        for lab in SIGNAL_R:
            corr["signal_noise_{}_latent".format(lab)] = (SIGNAL_R[lab], NOISE_R[lab])
        summ["latent_rs"] = {k: v[0] for k, v in corr.items()}
        out["distributions"][name] = summ
        for cname, (rs, rn) in corr.items():
            if args.corr and cname not in args.corr.split(","):
                continue
            for L in LISTS:
                for ql in LURE_Q:
                    key = "{}|{}|L{}|q{}".format(name, cname, L, ql)
                    res = synth_condition(p, rs, rn, ql, L, args.lists if L == 128 else 2 * args.lists, gen)
                    out["conditions"][key] = res
                    print(key, "zR1 {:.2f} zL1 {:.2f} best zR {:.2f} sd {:.3f}".format(
                        res["z_R_first"]["mean"], res["z_L_first"]["mean"], res["best_in_range"]["z_R"],
                        res["sd_S_foils"]["mean"]), flush=True)
    # unit count, independent units, mean-median beta
    spec = dists["beta_mean_median"]
    out["unit_count_independent"] = {}
    for m in ((2000, 5000, 20449, 80000) if args.dist in ("", "unit_count") else ()):
        p = draw_p(spec, m, gnp)
        for L in LISTS:
            res = synth_condition(p, 0.0, 0.0, 0.6, L, 3, gen)
            out["unit_count_independent"]["M{}|L{}".format(m, L)] = {"z_R_first": res["z_R_first"]["mean"],
                                                                      "sd_S_foils": res["sd_S_foils"]["mean"]}
            print("M", m, "L", L, res["z_R_first"]["mean"], flush=True)
    PARTS.mkdir(parents=True, exist_ok=True)
    tag = ("_" + args.dist if args.dist else "") + ("_fix_" + args.corr.replace(",", "+") if args.corr else "")
    (PARTS / "synth{}.json".format(tag)).write_text(json.dumps(out, indent=1))


class LoadedCode(Code):
    """Unit j active when lam_j g + sqrt(1 - lam_j^2) e_j > thr_j: correlation
    between units j and l is lam_j lam_l, so it can sit on the broad units."""

    def __init__(self, p, lam, gen):
        super().__init__(p, 0.0, 0.0, gen)
        self.lam = torch.tensor(lam, dtype=torch.float32)

    def view(self, pic, rows=None):
        g, e = pic["g"], pic["e"]
        if rows is not None:
            g, e = g[rows], e[rows]
        z = self.lam * g + torch.sqrt(1 - self.lam ** 2) * e
        return (z > self.thr).float()


def loaded_condition(p, lam, q_lure, L, n_lists, gen, n_foils=1000, n_lures=1000):
    rows = []
    for _ in range(n_lists):
        c = LoadedCode(p, lam, gen)
        st, fo = c.pictures(L), c.pictures(n_foils)
        study, foils = c.view(st), c.view(fo)
        src = torch.arange(n_lures) % L
        other = c.view(c.pictures(n_lures))
        mask = torch.rand(other.shape, generator=gen) < q_lure
        lures = torch.where(mask, study[src], other)
        s = separations(study, foils, lures)
        Bd = torch.cat([study, foils]).double()
        pt = Bd.mean(0)
        s["picture_mean_unit_share_sd"] = ((Bd @ pt) / Bd.sum(1)).std().item()
        s["mean_phi"] = mean_phi(Bd[:, :1500])
        rows.append(s)
    out = {k: float(np.mean([r[k] for r in rows])) for k in ("sd_S_foils", "z_R_first", "z_L_first",
                                                            "picture_mean_unit_share_sd", "mean_phi")}
    out["at_best_z_R"] = {z: float(np.mean([r["at_best_z_R"][z] for r in rows])) for z in ("d", "z_R", "z_L")}
    return out


def cmd_structure(args):
    """Probe, not a recorded structure: the recorded mean correlation placed on
    the broad units (lam_j proportional to p_j), beta with the recorded mean and median."""
    torch.set_num_threads(args.threads)
    gen = torch.Generator().manual_seed(25)
    gnp = np.random.default_rng(25)
    spec = distributions()["beta_mean_median"]
    p = draw_p(spec, M_UNITS, gnp)
    out = {"basis": "lam_j = c p_j / max(p), c set so mean over pairs of lam_j lam_l equals the latent value", "rows": {}}
    for lab, r in (("median", 0.07), ("adjacent", 0.24)):
        base = p / p.max()
        c = math.sqrt(r) / base.mean()
        lam = np.clip(c * base, 0, 0.99)
        for L in LISTS:
            res = loaded_condition(p, lam, 0.6, L, 5, gen)
            res["lam_max"] = float(lam.max())
            out["rows"]["{}|L{}".format(lab, L)] = res
            print(lab, L, json.dumps(res), flush=True)
    PARTS.mkdir(parents=True, exist_ok=True)
    (PARTS / "structure.json").write_text(json.dumps(out, indent=1))


def cmd_merge(args):
    res = {"z_R_need": Z_R, "z_L_need": Z_L, "recorded": {
        "rust_dicarlo_2012": {"mean": RD_MEAN, "median": RD_MEDIAN, "n": RD_N, "sd_from_sem": RD_SD},
        "mruczek_sheinberg_2012_median": MS_MEDIAN, "tamura_2014_signal_r": SIGNAL_R, "tamura_2014_noise_r": NOISE_R}}
    for part in ("standin", "photos", "structure"):
        f = PARTS / "{}.json".format(part)
        if f.exists():
            res[part] = json.loads(f.read_text())
    syn = {"distributions": {}, "conditions": {}, "unit_count_independent": {}}
    for f in sorted(PARTS.glob("synth_*.json")):
        d = json.loads(f.read_text())
        syn["M"] = d["M"]
        for k in syn:
            if k != "M":
                syn[k].update(d.get(k, {}))
    res["synth"] = syn
    (RESULTS / "e24_te_unit_stats.json").write_text(json.dumps(res, indent=1))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("graded", "standin", "synth", "structure", "merge"):
        s = sub.add_parser(name)
        s.add_argument("--threads", type=int, default=3)
        if name == "synth":
            s.add_argument("--units", type=int, default=M_UNITS)
            s.add_argument("--lists", type=int, default=5)
            s.add_argument("--dist", default="", help="one distribution name, or unit_count")
            s.add_argument("--corr", default="", help="comma-separated correlation settings to run")
    s = sub.add_parser("photos")
    s.add_argument("manifest")
    s.add_argument("lure_dir")
    s.add_argument("foil_dir")
    s.add_argument("--threads", type=int, default=3)
    args = p.parse_args(argv)
    {"graded": cmd_graded, "standin": cmd_standin, "photos": cmd_photos, "synth": cmd_synth, "structure": cmd_structure, "merge": cmd_merge}[args.cmd](args)


if __name__ == "__main__":
    main()
