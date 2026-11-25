"""E34: synthetic entorhinal ("upstream output") codes for one study list
(docs/e34_protocol.md, input construction).

Every item's code is a Gaussian latent over E10's 20,449 entorhinal units,
z_i = sqrt(c) g0 + sqrt(1 - c) e_i, with g0 shared by every item of a list (one
animal) and e_i private. The most driven share of units is active, at the vision
code's own active share, and the active units carry the vision code's active values
in latent order, so E10's DG and CA3 gains apply unchanged. c is set so that two
unrelated items overlap by u (Arc score, phi of the binary patterns). A lure of
studied item i has private part sqrt(q) e_i + sqrt(1 - q) e_new, with q set so its
binary overlap with i is phi_L = u + T (1 - u), T its keep fraction. Repeats are the
studied code itself. Foils are new items.

Each lure is assigned one of E33's 1,152 MST lure pairs at random; its bin is that
pair's MST bin and its T comes from the pair's ResNet-50 layer4 overlap (keep_fractions).

The same random numbers serve every condition, so conditions differ only in u and T.
"""

import json
import math
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.eval import recognition as rc  # noqa: E402

N_UNITS = 20449
LOAD = 128
LISTS_PER_SEED = 8
N_BASELINE = 512
U_ENDS = (0.07, 0.19)       # unrelated overlap, CA3-projecting LEC cells, Arc (E12 protocol K1)
T_ENDS = (0.29, 0.41)       # IT lure keep over repeat, binary (E25, Jannuzi and colleagues 2026)
T_CAP = 0.99
LAYER = "layer4"
FOIL_MEDIAN = 0.311         # E33 table, layer4 foil median
CONDITIONS = tuple("u{}_T{}".format(u, t) for u in U_ENDS for t in T_ENDS)
VALUES = REPO / "results" / "e34_value_quantiles.json"
E33 = REPO / "results" / "e33_mst_lure_overlap.json"


def parse(cond):
    a, b = cond.split("_")
    return float(a[1:]), float(b[1:])


def mst_pairs():
    pp = json.loads(E33.read_text())["per_pair"]
    out = []
    for p in pp:
        s = max(0.0, (p[LAYER] - FOIL_MEDIAN) / (1.0 - FOIL_MEDIAN))
        out.append({"set": p["set"], "item": p["item"], "bin": int(p["bin"]), "s": s})
    return out


def keep_fractions(pairs, T):
    """Per pair keep fraction: s scaled so that its mean over all pairs is T, capped."""
    m = sum(p["s"] for p in pairs) / len(pairs)
    return [min(T_CAP, T * p["s"] / m) for p in pairs]


# ---------------------------------------------------------------- binary overlap <-> latent correlation

_N01 = torch.distributions.Normal(torch.tensor(0.0, dtype=torch.float64),
                                  torch.tensor(1.0, dtype=torch.float64))


def _phi(rho, p, n=20001):
    t = _N01.icdf(torch.tensor(1.0 - p, dtype=torch.float64)).item()
    if rho >= 1.0:
        both = p
    else:
        x = torch.linspace(t, t + 12.0, n, dtype=torch.float64)
        pdf = torch.exp(_N01.log_prob(x))
        tail = 1.0 - torch.special.ndtr((t - rho * x) / math.sqrt(1.0 - rho * rho))
        both = torch.trapezoid(pdf * tail, x).item()
    return (both - p * p) / (p * (1.0 - p))


_TABLE = {}


def rho_for(target, p):
    """Latent correlation giving binary overlap target at active share p (bisection)."""
    key = (round(target, 6), round(p, 6))
    if key not in _TABLE:
        lo, hi = 0.0, 0.999999
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if _phi(mid, p) < target:
                lo = mid
            else:
                hi = mid
        _TABLE[key] = 0.5 * (lo + hi)
    return _TABLE[key]


# ---------------------------------------------------------------- codes

def load_values():
    v = json.loads(VALUES.read_text())
    return v["active_share"], torch.tensor(v["quantiles_201"], dtype=torch.float32)


def to_code(Z, share, quantiles):
    """Top share of each row active; active units get the vision code's value
    quantiles in latent order (highest latent, highest value)."""
    k = max(1, rc.half_up(share * Z.shape[1]))
    top = Z.topk(k, dim=1)
    pos = (torch.arange(k, 0, -1, dtype=torch.float32) - 0.5) / k     # descending ranks in (0,1)
    x = pos * (len(quantiles) - 1)
    lo = x.floor().long().clamp(0, len(quantiles) - 2)
    w = x - lo.float()
    vals = quantiles[lo] * (1 - w) + quantiles[lo + 1] * w
    out = torch.zeros_like(Z)
    out.scatter_(1, top.indices, vals.expand(Z.shape[0], k).contiguous())
    return out


class ListInputs():
    """One list's codes: study (LOAD), test (repeats, lures, foils), baseline mean."""

    def __init__(self, cond, split, seed, index, pairs=None):
        self.cond = cond
        self.u, self.T = parse(cond)
        share, quantiles = load_values()
        self.share = share
        pairs = pairs or mst_pairs()
        tp = keep_fractions(pairs, self.T)
        g = torch.Generator().manual_seed(rc.derive("e34 inputs", split, seed, index))
        half = LOAD // 2
        perm = torch.randperm(LOAD, generator=g)
        repeats, lures = sorted(perm[:half].tolist()), sorted(perm[half:].tolist())
        pick = torch.randint(0, len(pairs), (half,), generator=g).tolist()
        g0 = torch.randn(N_UNITS, generator=g)
        E = torch.randn(LOAD, N_UNITS, generator=g)
        E_lure = torch.randn(half, N_UNITS, generator=g)
        E_foil = torch.randn(half, N_UNITS, generator=g)
        E_base = torch.randn(N_BASELINE, N_UNITS, generator=g)
        c = rho_for(self.u, share)
        self.c = c
        a, b = math.sqrt(c), math.sqrt(1.0 - c)
        Zs = a * g0 + b * E
        Zl = torch.empty(half, N_UNITS)
        self.lure_T, self.lure_bin, self.lure_pair, self.lure_target = [], [], [], []
        for j, (i, pk) in enumerate(zip(lures, pick)):
            T = tp[pk]
            target = self.u + T * (1.0 - self.u)
            r = rho_for(target, share)
            q = min(1.0, max(0.0, (r - c) / (1.0 - c)))
            Zl[j] = a * g0 + b * (q * E[i] + math.sqrt(1.0 - q * q) * E_lure[j])
            self.lure_T.append(T)
            self.lure_bin.append(pairs[pk]["bin"])
            self.lure_pair.append("{}:{}".format(pairs[pk]["set"], pairs[pk]["item"]))
            self.lure_target.append(target)
        Zf = a * g0 + b * E_foil
        Zb = a * g0 + b * E_base
        self.study = to_code(Zs, share, quantiles)
        lure_codes = to_code(Zl, share, quantiles)
        foil_codes = to_code(Zf, share, quantiles)
        self.baseline = to_code(Zb, share, quantiles).mean(dim=0)
        self.test = torch.cat([self.study[repeats], lure_codes, foil_codes])
        n_test = 3 * half
        types = [0] * half + [1] * half + [2] * half
        paired = repeats + lures + [-1] * half
        self.bins = [0] * half + self.lure_bin + [0] * half
        self.Ts = [1.0] * half + self.lure_T + [float("nan")] * half
        self.target_phi = [1.0] * half + self.lure_target + [float("nan")] * half
        self.pair_id = [""] * half + self.lure_pair + [""] * half
        self.lst = {"study": torch.tensor([[i, 0] for i in range(LOAD)]),
                    "test": torch.tensor([[LOAD + k, 0] for k in range(n_test)]),
                    "types": torch.tensor(types), "paired": torch.tensor(paired)}
        self.codes = Codes(torch.cat([self.study, self.test]))


class Codes():
    """The interface foundations.run_list reads (index, dense), over one list's rows."""

    def __init__(self, M):
        self.M = M
        self.dim = M.shape[1]

    def index(self, character, drawer):
        return int(character)

    def dense(self, idx):
        return self.M[torch.as_tensor(idx, dtype=torch.long).flatten()].clone()
