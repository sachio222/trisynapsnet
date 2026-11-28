"""E79 (docs/e79_protocol.md): can CA3's recurrent synapses hold a stored pattern at human count?

CA3 alone, thorny cells only, the model's wiring rule, 128 random stored
patterns at 2% of cells, potentiation by the model's rule (plateau cells all
pattern inputs, others a share f).

    python -I scripts/e79_binding_scale.py --predict
    python -I scripts/e79_binding_scale.py [N ...]
"""
import json
import math
import sys
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from trisynapsnet.eval import foundations as fd  # noqa: E402

PATTERNS, SHARE, ROUNDS, LTP = 128, 0.02, 8, 1.78
NS, PS, FS = (3400, 10000, 21500), (0.09, 0.30, 0.70), (0.0785, 0.164)
OUT = REPO / "results" / "e79_binding_scale.json"


def Q(x):
    return 0.5 * math.erfc(x / math.sqrt(2))


def gauss_keep(N, k, dp, dn, P):
    lo, hi = -10.0, 30.0
    for _ in range(100):
        t = 0.5 * (lo + hi)
        cnt = (N - k) * Q(t) + k * (P * Q(t - dp) + (1 - P) * Q(t - dn))
        lo, hi = (t, hi) if cnt > k else (lo, t)
    return P * Q(t - dp) + (1 - P) * Q(t - dn)


def predict(N, P, f):
    s, k = math.sqrt(N / 3400), round(SHARE * N)
    dn, dp = 5.8 * f * s, 5.8 * s
    return {"dn": round(dn, 2), "dp": round(dp, 1), "full": round(gauss_keep(N, k, dp, dn, P), 3),
            "half": round(gauss_keep(N, k, dp / math.sqrt(2), dn / math.sqrt(2), P), 3)}


def top(x, k):
    a = torch.zeros_like(x)
    a.scatter_(1, x.topk(k, dim=1).indices, 1.0)
    return a


def run(N, seed=79):
    k = round(SHARE * N)
    C = fd.recurrent_wiring(N, None, None, seed)          # one cell type: p 0.5
    _, w = fd.sparse_pairs(torch.tensor(1.0))              # weight e + 1 = 2
    g = torch.Generator().manual_seed(seed)
    pats = torch.stack([torch.randperm(N, generator=g)[:k] for _ in range(PATTERNS)])
    rows = []
    for P in PS:
        for f in FS:
            gp = torch.Generator().manual_seed(seed * 100 + int(P * 100) + int(f * 1e4))
            pot = torch.zeros(N, N, dtype=torch.bool)
            plate = torch.zeros(PATTERNS, k, dtype=torch.bool)
            for m in range(PATTERNS):
                a = pats[m]
                pl = torch.rand(k, generator=gp) < P
                plate[m] = pl
                hit = pl[None, :] | (torch.rand(k, k, generator=gp) < f)
                sub = C[a[:, None], a[None, :]] & hit
                pot[a[:, None], a[None, :]] |= sub
            W = C.float() * float(w)
            W.add_(pot.float() * C.float(), alpha=float(w) * (LTP - 1.0))
            del pot
            A = torch.zeros(PATTERNS, N)
            A.scatter_(1, pats, 1.0)
            R = A @ W
            inside = A.bool()
            oth = R[~inside]
            mu, sd = oth.mean().item(), oth.std().item()
            Rin = torch.gather(R, 1, pats)
            dn = ((Rin[~plate].mean().item() - mu) / sd)
            dp = ((Rin[plate].mean().item() - mu) / sd) if plate.any() else float("nan")
            half = torch.zeros(PATTERNS, N)
            hidx = torch.stack([pats[m][torch.randperm(k, generator=gp)[:k // 2]] for m in range(PATTERNS)])
            half.scatter_(1, hidx, 1.0)

            def keep(a):
                return ((a * A).sum(1) / k).mean().item()

            res = {}
            for name, a0 in (("full", A), ("half", half)):
                a = top(a0 @ W, k)
                res[name + "_first"] = round(keep(a), 3)
                for _ in range(ROUNDS - 1):
                    a = top(a @ W, k)
                res[name + "_held"] = round(keep(a), 3)
            row = {"N": N, "k": k, "P": P, "f": f, "dn": round(dn, 2), "dp": round(dp, 2), "sd_others": round(sd, 2),
                   **res, "predicted": predict(N, P, f)}
            rows.append(row)
            print(json.dumps(row), flush=True)
            del W, R
    return rows


def main():
    if "--predict" in sys.argv:
        for N in NS:
            for P in PS:
                for f in FS:
                    print(N, P, f, predict(N, P, f))
        return
    ns = [int(x) for x in sys.argv[1:]] or list(NS)
    res = json.loads(OUT.read_text()) if OUT.is_file() else {"rows": []}
    for N in ns:
        res["rows"] = [r for r in res["rows"] if r["N"] != N] + run(N)
        OUT.write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
