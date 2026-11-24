"""E19's Gaussian-rectification module agrees with the arithmetic's quadrature."""

import importlib.util
import sys
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_rate_and_drop_match_arithmetic():
    run = _load("e19_run", "e19_run.py")
    gr = _load("e19_gauss_rect", "e19_gauss_rect.py")
    n_in, cells, k = 2000, 400, 200
    m = run.GaussRectLTD(n_in, cells, 1.0, k, seed=3, dv=6.4)
    x = torch.ones(n_in)  # every input active: every cell has the mean drive
    r = m.respond(x)
    want = gr.rate(6.4, run.D_MV, run.SIGMA, run.N_EXP)
    assert abs(r.mean().item() - want) / want < 1e-3
    for d in (0.13, 0.21):
        w0 = m.w.clone()
        m.view(x, d)
        got = 1 - m.respond(x).mean().item() / r.mean().item()
        m.w.copy_(w0)
        assert abs(got - gr.drop(6.4, d, run.D_MV, run.SIGMA, run.N_EXP)) < 1e-3


def test_naive_ignores_depression():
    run = _load("e19_run", "e19_run.py")
    m = run.GaussRectLTD(500, 100, 1.0, 50, seed=1, dv=10.4)
    x = (torch.arange(500) % 3 == 0).float()
    a = m.respond(x, naive=True)
    m.view(x, 0.21)
    assert torch.allclose(m.respond(x, naive=True), a)
    assert (m.respond(x) < a).all()
