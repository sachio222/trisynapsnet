"""E20 step 1: the response selectivity the familiarity cells need (docs/e20_protocol.md).

No model run. Three parts.

analytic   Closed-form need. A foil responder that also responds to a studied
           picture p has the share a_sh = a + u (1 - a) of its foil-active
           synapses depressed by d at p's viewing (a the layer II share, u the
           unrelated overlap score). Margin rule (E18): one co-response
           silences the cell, so foil kept = (1 - o)^N and T_u = o. Graded
           rule (E19's Gaussian rectification, example-cell values): a
           co-response lowers the foil rate by g(d a_sh), so foil kept =
           (1 - g(d a_sh))^(o N) and T_u = o g(d a_sh) / g(d). Solved for o.
           Drives of two pictures across cells correlate by their overlap
           score, so for a threshold passing a share s of cells,
           o(s, rho) = Phi2(z_s, z_s; rho) / s. Solved for s at the needed o,
           and the lure overlap o_L(s) at C1 to C5 at that s.
grid       E18's synthetic setting (results/e18_arithmetic.json's codes:
           20,449 units at share 0.356, unrelated score 0.155, lure scores
           C1 to C5) with FixedLTD at response share s and depression d.
           Measures with initial weights (lifetime and population share,
           Rolls-Tovee sparseness, responder overlap, centred population
           correlation as in Kiani and colleagues 2007), T for C1 to C5 and
           foils, foil kept after 128 drawings, lure excess over foils at the
           foil anchor (2.6% of 512 foils) for P2 and P3.
merge      the grid files into results/e20_selectivity.json.

    python scripts/e20_selectivity.py analytic
    python scripts/e20_selectivity.py grid --s 0.20 --d 0.13
    python scripts/e20_selectivity.py merge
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

from trisynapsnet.model import perirhinal as pr  # noqa: E402

RESULTS = REPO / "results"
PARTS = RESULTS / "e20_parts"
NORM = NormalDist()
N_STUDY = 128
A = 1 - math.exp(-0.22 * 2)
DS = (0.13, 0.21)
S_GRID = (0.20, 0.10, 0.05, 0.02, 0.01, 0.005, 0.002)
CELLS = 40000            # 10,000 familiarity cells: 20 responders per picture at s = 0.002
SEED = 20000


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


E18A = _load("e18_arithmetic", "e18_arithmetic.py")


# ---------------------------------------------------------------- analytic

def phi2(z, rho, steps=4000):
    """P(X > z, Y > z) for standard bivariate normal with correlation rho."""
    if rho <= -1 + 1e-12:
        return max(0.0, 1 - 2 * NORM.cdf(z))
    if rho >= 1 - 1e-12:
        return 1 - NORM.cdf(z)
    lo, hi = z, z + 10.0
    h = (hi - lo) / steps
    s = 0.0
    k = math.sqrt(1 - rho * rho)
    for i in range(steps):
        x = lo + (i + 0.5) * h
        s += math.exp(-0.5 * x * x) / math.sqrt(2 * math.pi) * (1 - NORM.cdf((z - rho * x) / k))
    return s * h


def overlap(s, rho):
    z = NORM.inv_cdf(1 - s)
    return phi2(z, rho) / s


def s_for_overlap(o, rho):
    """Largest share s with o(s, rho) <= o (o falls as s falls), by bisection on log s."""
    lo, hi = 1e-7, 0.5
    if overlap(lo, rho) > o:
        return None
    for _ in range(60):
        mid = math.sqrt(lo * hi)
        if overlap(mid, rho) > o:
            hi = mid
        else:
            lo = mid
    return lo


def gauss_rate(dv, D=5.1, sigma=3.3, n=1.2, steps=4000):
    lo, hi = max(D, dv - 8 * sigma), max(D, dv + 8 * sigma)
    if hi <= D:
        return 0.0
    h = (hi - lo) / steps
    s = 0.0
    for i in range(steps):
        v = lo + (i + 0.5) * h
        s += (v - D) ** n * math.exp(-0.5 * ((v - dv) / sigma) ** 2)
    return s * h / (sigma * math.sqrt(2 * math.pi))


def g_drop(x, dv):
    return 1 - gauss_rate((1 - x) * dv) / gauss_rate(dv)


def cmd_analytic(args):
    u, los = E18A.overlaps()
    a_sh = A + u * (1 - A)
    out = {"layer2_share": A, "unrelated_score": u, "lure_scores": los, "a_shared_unrelated": a_sh,
           "a_shared_lure": [A + c * (1 - A) for c in los], "N": N_STUDY, "margin": {}, "graded": {}}
    kept_targets, t_targets = (0.90, 0.50), (0.05, 0.10)
    # margin rule: one co-response silences
    m = {"o_for_kept": {str(k): 1 - k ** (1 / N_STUDY) for k in kept_targets},
         "o_for_T_u": {str(t): t for t in t_targets}}
    m["o_needed"] = min(m["o_for_kept"]["0.9"], m["o_for_T_u"]["0.05"])
    m["o_needed_loose"] = min(m["o_for_kept"]["0.5"], m["o_for_T_u"]["0.1"])
    out["margin"] = m
    # graded rule: E19 example cell, both dV ends
    for dv in (6.4, 10.4):
        for d in DS:
            gu, gd = g_drop(d * a_sh, dv), g_drop(d, dv)
            key = "dv{}_d{}".format(dv, d)
            o_kept = {str(k): math.log(k) / (N_STUDY * math.log(1 - gu)) for k in kept_targets}
            o_t = {str(t): t * gd / gu for t in t_targets}
            out["graded"][key] = {"g_repeat": gd, "g_co_response": gu, "o_for_kept": o_kept, "o_for_T_u": o_t,
                                  "o_needed": min(o_kept["0.9"], o_t["0.05"]),
                                  "o_needed_loose": min(o_kept["0.5"], o_t["0.1"])}
    # overlap against share, from the input correlation
    out["overlap_by_share"] = {}
    for s in S_GRID + (0.001, 0.0005):
        out["overlap_by_share"][str(s)] = {"unrelated": overlap(s, u),
                                           "lures": [overlap(s, c) for c in los]}
    # share needed, and the lures at that share
    out["share_needed"] = {}
    needs = {"margin_strict": m["o_needed"], "margin_loose": m["o_needed_loose"]}
    for key, g in out["graded"].items():
        needs["graded_{}_strict".format(key)] = g["o_needed"]
        needs["graded_{}_loose".format(key)] = g["o_needed_loose"]
    for key, o in needs.items():
        s = s_for_overlap(o, u)
        row = {"o_needed": o, "s_needed": s}
        if s is not None:
            row["lure_overlap_at_s"] = [overlap(s, c) for c in los]
            row["unrelated_overlap_at_s"] = overlap(s, u)
            if key.startswith("margin"):
                row["T_L_at_s"] = row["lure_overlap_at_s"]
            else:
                g = out["graded"][key[len("graded_"):].rsplit("_", 1)[0]]
                dv, d = key.split("_")[1][2:], float(key.split("_")[2][1:])
                row["T_L_at_s"] = [o_l * g_drop(d * (A + c * (1 - A)), float(dv)) / g["g_repeat"]
                                   for o_l, c in zip(row["lure_overlap_at_s"], los)]
        out["share_needed"][key] = row
    # independent responder sets (no input correlation): o = s
    out["share_needed_if_independent"] = {k: v for k, v in needs.items()}
    # next factor: the shared-synapse share a_sh a graded rule would need at
    # recorded IT shares (o = s, independent sets), for foils to keep 0.90 / 0.50
    out["a_shared_needed_graded"] = {}
    for o in (0.20, 0.094, 0.067):
        for dv in (6.4, 10.4):
            for d in DS:
                row = {}
                for k in kept_targets:
                    lo, hi = 0.0, 1.0
                    for _ in range(50):
                        mid = 0.5 * (lo + hi)
                        kept = (1 - g_drop(d * mid, dv)) ** (o * N_STUDY)
                        lo, hi = (mid, hi) if kept > k else (lo, mid)
                    row[str(k)] = lo
                out["a_shared_needed_graded"]["o{}_dv{}_d{}".format(o, dv, d)] = row
    (RESULTS / "e20_analytic.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


# ---------------------------------------------------------------- grid

def rolls_tovee(r, dim):
    m = r.mean(dim)
    q = (r * r).mean(dim)
    a = torch.where(q > 0, m * m / q, torch.ones_like(m))
    return a


def measures(rates):
    """rates: (pictures, cells) with initial weights, all cells."""
    resp = rates > 0
    n_pic, n_cell = rates.shape
    life_share = resp.double().mean(0)
    pop_share = resp.double().mean(1)
    a_life = rolls_tovee(rates.double(), 0)
    a_pop = rolls_tovee(rates.double(), 1)
    responsive = life_share > 0
    # responder overlap between unrelated pictures, over pairs (i, i + 1)
    ov = []
    R = resp.double()
    for i in range(0, n_pic - 1, 2):
        both = (R[i] * R[i + 1]).sum().item()
        ov.append(both / max(R[i].sum().item(), 1))
    # centred population correlation (Kiani and colleagues 2007): each cell's
    # responses mean-centred across pictures and scaled to unit length
    X = rates.double()[:, responsive]
    X = X - X.mean(0, keepdim=True)
    X = X / X.norm(dim=0, keepdim=True).clamp_min(1e-12)
    C = torch.corrcoef(X)
    up = torch.triu(torch.ones(n_pic, n_pic, dtype=torch.bool), 1)
    cc = C[up]
    return {"lifetime_share_mean": life_share.mean().item(),
            "lifetime_share_median": life_share.median().item(),
            "lifetime_share_responsive_cells_median": life_share[responsive].median().item(),
            "cells_never_responding": (~responsive).double().mean().item(),
            "population_share_mean": pop_share.mean().item(),
            "a_lifetime_mean_responsive": a_life[responsive].mean().item(),
            "S_lifetime_mean_responsive": ((1 - a_life[responsive]) / (1 - 1 / n_pic)).mean().item(),
            "a_population_mean": a_pop.mean().item(),
            "S_population_mean": ((1 - a_pop) / (1 - 1 / n_cell)).mean().item(),
            "responder_overlap_unrelated_mean": sum(ov) / len(ov),
            "centred_population_r_mean": cc.mean().item(),
            "centred_population_r_range": [cc.min().item(), cc.max().item()],
            "n_pictures": n_pic}


def cmd_grid(args):
    torch.set_num_threads(args.threads)
    u, los = E18A.overlaps()
    g = torch.Generator().manual_seed(SEED)
    codes = E18A.Codes(u, g)
    m = pr.FixedLTD(E18A.N, CELLS, E18A.SHARE, E18A.K, seed=SEED + 1, response_share=args.s)
    d = args.d
    study = torch.stack([codes.picture() for _ in range(N_STUDY)])
    half = N_STUDY // 2
    lures = [[codes.lure(study[half + i], o, u) for o in los] for i in range(half)]
    foils = torch.stack([codes.picture() for _ in range(half)])
    crit = torch.stack([codes.picture() for _ in range(E18A.CRIT_FOILS)])
    out = {"s": args.s, "d": d, "cells": CELLS, "familiarity_cells": int(m.plastic.sum())}
    naive_crit = torch.stack([m.respond(x, naive=True) for x in crit])
    out["measures_all_cells"] = measures(naive_crit)
    out["measures_familiarity_cells"] = measures(naive_crit[:, m.plastic])
    # lure responder overlap with its source, familiarity cells
    lo_ov = [[] for _ in los]
    for i in range(half):
        rs = m.respond(study[half + i], naive=True)[m.plastic] > 0
        for j in range(5):
            rl = m.respond(lures[i][j], naive=True)[m.plastic] > 0
            lo_ov[j].append((rs & rl).sum().item() / max(rs.sum().item(), 1))
    out["lure_responder_overlap"] = [sum(v) / len(v) for v in lo_ov]
    del naive_crit
    out["delta_cell"] = pr.fixed_drop(m, list(study[:32]), d)
    pairs = [(study[half + i], lures[i] + [foils[i]]) for i in range(32)]
    same, cross = pr.fixed_transfer(m, pairs, d)
    out["T"] = {"C{}".format(j + 1): cross[j] / same for j in range(5)}
    out["T"]["foil"] = cross[5] / same
    naive = {"repeat": [m.respond(x, naive=True)[m.plastic].sum().item() for x in study[:half]],
             "C1": [m.respond(l[0], naive=True)[m.plastic].sum().item() for l in lures],
             "foil": [m.respond(x, naive=True)[m.plastic].sum().item() for x in foils]}
    for x in study:
        m.view(x, d)
    sig = {}
    for name, xs in (("repeat", list(study[:half])), ("foil", list(foils)), ("crit", list(crit))):
        sig[name] = [pr.readouts(m.respond(x), m.plastic) for x in xs]
    for j in range(5):
        sig["C{}".format(j + 1)] = [pr.readouts(m.respond(l[j]), m.plastic) for l in lures]
    after = {"repeat": [m.respond(x)[m.plastic].sum().item() for x in study[:half]],
             "C1": [m.respond(l[0])[m.plastic].sum().item() for l in lures],
             "foil": [m.respond(x)[m.plastic].sum().item() for x in foils]}
    out["kept_after_list"] = {k: sum(after[k]) / sum(naive[k]) for k in after}
    out["excess"] = {}
    for k in ("p2", "p3"):
        f = lambda name: torch.tensor([s[k] for s in sig[name]])  # noqa: E731
        th = E18A.threshold_for(f("crit"), E18A.P_FOIL)
        po = {name: (f(name) > th).double().mean().item() for name in ("repeat", "foil", "C1", "C2", "C3", "C4", "C5")}
        lure = sum(po["C{}".format(j)] for j in range(1, 6)) / 5
        out["excess"][k] = {"p_old": po, "p_old_lure": lure, "lure_minus_foil": lure - po["foil"],
                            "ties_at_theta": int((f("crit") == th).sum())}
    PARTS.mkdir(parents=True, exist_ok=True)
    (PARTS / "s{}_d{}.json".format(args.s, d)).write_text(json.dumps(out, indent=1))
    print(json.dumps(out), flush=True)


def cmd_merge(args):
    res = {"analytic": json.loads((RESULTS / "e20_analytic.json").read_text()), "grid": {}}
    for p in sorted(PARTS.glob("s*_d*.json")):
        res["grid"][p.stem] = json.loads(p.read_text())
    (RESULTS / "e20_selectivity.json").write_text(json.dumps(res, indent=1))
    for k, v in res["grid"].items():
        print(k, "o_u {:.4f}".format(v["measures_familiarity_cells"]["responder_overlap_unrelated_mean"]),
              "T", {a: round(b, 3) for a, b in v["T"].items()}, "kept", {a: round(b, 4) for a, b in v["kept_after_list"].items()},
              "excess P2 {:.3f} P3 {:.3f}".format(v["excess"]["p2"]["lure_minus_foil"], v["excess"]["p3"]["lure_minus_foil"]))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("analytic").set_defaults(func=cmd_analytic)
    q = sub.add_parser("grid")
    q.add_argument("--s", type=float, choices=S_GRID, required=True)
    q.add_argument("--d", type=float, choices=DS, required=True)
    q.add_argument("--threads", type=int, default=3)
    q.set_defaults(func=cmd_grid)
    sub.add_parser("merge").set_defaults(func=cmd_merge)
    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    main()
