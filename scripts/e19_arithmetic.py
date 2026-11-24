"""E19 step 1: arithmetic for the input-to-firing rule (docs/e19_protocol.md).

No model run. Three parts.

1. Closed-form needs. For d = 0.13 and 0.21 (Massey and colleagues 2008) and
   each target delta_cell (0.44 = 0.11 / 0.25; 0.69 and 0.29 at f = 0.16 and
   0.38; 0.11 at f = 1):
   - margin over threshold: (E - theta) / E = d / delta_cell;
   - power law r = k E^p: p = ln(1 - delta_cell) / ln(1 - d);
   - divisive normalisation r = E^n / (sigma^n + P) with the pool sharing
     the depression (sigma -> 0, pool = mean over all cells, a share f
     depressed): solve n for (1 - d)^n / (1 - f (1 - (1 - d)^n)) = 1 - delta_cell.
2. The module's own drive statistics on E18's synthetic layer II codes
   (binary, share 0.356, K = 710, threshold at 20% responding): the drive's
   coefficient of variation c across cells, the responding cells' margin
   (E - theta)/E, delta_cell, and the c the module would need at a 20%
   response share for each target (Gaussian drive, pooled over responders).
3. What a power-law or pool-normalised rule does to a list on the same
   synthetic codes, on a grid of exponents (1 to 5; a grid, not run values):
   share of familiarity cells responding, delta_cell, share of response kept
   after 128 drawings, and the lure excess over foils at E18's foil anchor.

Writes results/e19_arithmetic.json.
"""

import json
import math
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

import torch  # noqa: E402

from trisynapsnet.model import perirhinal as pr  # noqa: E402
import e18_arithmetic as e18  # noqa: E402

RESULTS = REPO / "results"
DS = (0.13, 0.21)
TARGETS = {"f0.25": 0.44, "f0.16": 0.11 / 0.16, "f0.38": 0.11 / 0.38, "f1": 0.11}
GRID = (1.0, 2.0, 3.0, 4.0, 5.0)


def norm_n(d, f, delta):
    """n with (1-d)^n / (1 - f(1-(1-d)^n)) = 1 - delta, or None."""
    g = lambda n: (1 - d) ** n / (1 - f * (1 - (1 - d) ** n)) - (1 - delta)  # noqa: E731
    if f >= 1:
        return None  # every cell and the pool lose alike: the ratio stays 1
    lo, hi = 0.0, 200.0
    if g(hi) > 0:
        return None
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if g(mid) > 0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def closed_form():
    out = {}
    for d in DS:
        for name, delta in TARGETS.items():
            f = {"f0.25": 0.25, "f0.16": 0.16, "f0.38": 0.38, "f1": 1.0}[name]
            out["d{}_{}".format(d, name)] = {
                "delta_cell": delta,
                "margin_fraction_needed": d / delta,
                "threshold_over_drive_needed": 1 - d / delta,
                "power_p_needed": math.log(1 - delta) / math.log(1 - d),
                "norm_n_needed_pool_shared": norm_n(d, f, delta),
            }
    return out


def gauss_delta(c, d, z):
    """Pooled delta_cell for drive N(1, c), threshold 1 + z c, rule [E - theta]+."""
    g = torch.Generator().manual_seed(1)
    u = 1 + c * torch.randn(400000, generator=g, dtype=torch.float64)
    th = 1 + z * c
    r = (u - th).clamp_min(0)
    r2 = ((1 - d) * u - th).clamp_min(0)
    return 1 - r2.sum().item() / r.sum().item()


def need_c(d, delta, share=0.20):
    z = torch.distributions.Normal(0., 1.).icdf(torch.tensor(1 - share)).item()
    lo, hi = 1e-4, 50.0
    for _ in range(60):
        mid = math.sqrt(lo * hi)
        if gauss_delta(mid, d, z) > delta:
            lo = mid
        else:
            hi = mid
    return math.sqrt(lo * hi)


def module_stats(u_score):
    g = torch.Generator().manual_seed(19000)
    codes = e18.Codes(u_score, g)
    m = pr.FixedLTD(e18.N, e18.CELLS, e18.SHARE, e18.K, seed=19001, response_share=e18.RESP)
    xs = [codes.picture() for _ in range(32)]
    cvs, margins = [], []
    for x in xs:
        u = m.drive(x, naive=True)
        th = m.threshold(x)
        cvs.append((u.std() / u.mean()).item())
        resp = u > th
        margins.append((((u - th) / u)[resp]).mean().item())
    out = {"drive_cv": sum(cvs) / len(cvs), "responder_margin_fraction": sum(margins) / len(margins),
           "delta_cell": {str(d): pr.fixed_drop(m, xs, d) for d in DS},
           "c_needed_at_20pct_share": {}}
    for d in DS:
        for name, delta in TARGETS.items():
            out["c_needed_at_20pct_share"]["d{}_{}".format(d, name)] = need_c(d, delta)
    return out


class PowerLTD(pr.FixedLTD):
    """r = (E / E_mean)^p, E the cell's drive and E_mean the mean initial
    drive for the picture; pool=True divides by the mean of r over all cells
    (divisive normalisation with sigma -> 0). Depression as FixedLTD."""

    def __init__(self, *a, p=1.0, pool=False, **k):
        super().__init__(*a, **k)
        self.p, self.pool = p, pool

    def _rate(self, x, naive=False, syn=None):
        syn = syn if syn is not None else self._synapses(x)
        e0 = self.drive(x, naive=True, _syn=syn).mean()
        e = self.drive(x, naive, syn).clamp_min(0)
        r = (e / e0) ** self.p
        if self.pool:
            r = r / r.mean()
        return r

    def respond(self, x, naive=False):
        return self._rate(x, naive)

    def view(self, x, d):
        syn, xs, xp = self._synapses(x)
        r = self._rate(x, False, (syn, xs, xp))
        cell = syn // self.k_in
        elig = self.plastic[cell] & (r[cell] > 0)
        if elig.any():
            wf = self.w.view(-1)
            wf[syn[elig]] *= (1.0 - d)
        return r


def list_probe(u_score, los, p, pool, d, seed=18000):
    g = torch.Generator().manual_seed(seed)
    codes = e18.Codes(u_score, g)
    m = PowerLTD(e18.N, e18.CELLS, e18.SHARE, e18.K, seed=seed + 1, response_share=e18.RESP, p=p, pool=pool)
    study = torch.stack([codes.picture() for _ in range(e18.STUDY)])
    lures = [[codes.lure(study[e18.HALF + i], o, u_score) for o in los] for i in range(e18.HALF)]
    foils = torch.stack([codes.picture() for _ in range(e18.HALF)])
    crit = torch.stack([codes.picture() for _ in range(e18.CRIT_FOILS)])
    out = {"p": p, "pool": pool, "d": d}
    out["share_familiarity_responding"] = sum(
        (m.respond(x)[m.plastic] > 0).float().mean().item() for x in study[:8]) / 8
    out["delta_cell"] = pr.fixed_drop(m, list(study[:32]), d)
    naive = {"foil": sum(m.respond(x)[m.plastic].sum().item() for x in foils),
             "C1": sum(m.respond(l[0])[m.plastic].sum().item() for l in lures)}
    for x in study:
        m.view(x, d)
    after = {"foil": sum(m.respond(x)[m.plastic].sum().item() for x in foils),
             "C1": sum(m.respond(l[0])[m.plastic].sum().item() for l in lures)}
    out["kept_after_list"] = {k: after[k] / naive[k] for k in after}
    sig = {}
    for name, xs in (("repeat", list(study[:e18.HALF])), ("foil", list(foils)), ("crit", list(crit))):
        sig[name] = [pr.readouts(m.respond(x), m.plastic) for x in xs]
    for j in range(5):
        sig["C{}".format(j + 1)] = [pr.readouts(m.respond(l[j]), m.plastic) for l in lures]
    out["excess"] = {}
    for k in ("p2", "p3"):
        f = lambda name: torch.tensor([s[k] for s in sig[name]])  # noqa: E731
        th = e18.threshold_for(f("crit"), e18.P_FOIL)
        po = {name: (f(name) > th).double().mean().item() for name in sig if name != "crit"}
        lure = sum(po["C{}".format(j)] for j in range(1, 6)) / 5
        out["excess"][k] = {"p_old_repeat": po["repeat"], "p_old_foil": po["foil"],
                            "p_old_lure": lure, "lure_minus_foil": lure - po["foil"]}
    return out


def main():
    torch.set_num_threads(2)
    u_score, los = e18.overlaps()
    res = {"closed_form": closed_form()}
    print(json.dumps(res["closed_form"], indent=1), flush=True)
    res["module"] = module_stats(u_score)
    print(json.dumps(res["module"], indent=1), flush=True)
    res["list_probe"] = []
    for pool in (False, True):
        for p in GRID:
            for d in DS:
                r = list_probe(u_score, los, p, pool, d)
                res["list_probe"].append(r)
                print(json.dumps(r), flush=True)
    (RESULTS / "e19_arithmetic.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
