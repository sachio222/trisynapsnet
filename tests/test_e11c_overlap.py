"""scripts/e11c_overlap_solve.py: the permutation control and the overlap score."""

import importlib.util
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e11c", REPO / "scripts" / "e11c_overlap_solve.py")
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)


def codes(n=40, dim=2000, active=120, seed=0):
    g = torch.Generator().manual_seed(seed)
    base = torch.zeros(dim)
    base[:300] = 1.0                       # a shared pool makes codes overlap
    out = []
    for _ in range(n):
        x = torch.zeros(dim)
        idx = torch.randperm(300, generator=g)[:active]
        x[idx] = torch.rand(active, generator=g) + 0.1
        out.append(x)
    return torch.stack(out)


def test_permute_keeps_values_and_is_keyed():
    x = codes()[0]
    assert torch.equal(C.permute(x, 5, 1.0), x)
    y = C.permute(x, 5, 0.5)
    assert torch.equal(torch.sort(y).values, torch.sort(x).values)
    assert torch.equal(y, C.permute(x, 5, 0.5))
    assert not torch.equal(y, C.permute(x, 6, 0.5))


def test_overlap_score_falls_with_share_kept():
    X = codes()
    s1 = C.score(X)[0]
    s0 = C.score(torch.stack([C.permute(x, c, 0.0) for c, x in enumerate(X)]))[0]
    sh = C.score(torch.stack([C.permute(x, c, 0.5) for c, x in enumerate(X)]))[0]
    assert s1 > sh > s0 and abs(s0) < 0.05
