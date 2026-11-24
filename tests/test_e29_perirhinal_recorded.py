"""E29: the perirhinal stage built from recorded counts and decrements."""

import math

import torch

from trisynapsnet.model import perirhinal_recorded as prr


def picture(n_in=400, active=40, seed=0):
    g = torch.Generator().manual_seed(seed)
    x = torch.zeros(n_in)
    x[torch.randperm(n_in, generator=g)[:active]] = torch.rand(active, generator=g) + 0.1
    return x


def stage(s=0.24, f=0.09, seed=3):
    return prr.RecordedPerirhinal(400, s, f, seed, n_cells=4000, k_in=60)


def test_amplitudes_reproduce_recorded_mean_and_rho():
    for s in (0.051, 0.24):
        b, A = prr.amplitudes(s)
        assert abs(b + s * A - 1.49) < 1e-12
        signal = s * (1 - s) * A * A
        assert abs(prr.FANO * 1.49 / signal - 4.4) < 1e-9
        assert b > 0


def test_response_share_and_decremental_share():
    m = stage()
    assert abs(m.decremental.double().mean().item() - 0.09) < 0.001
    for j in range(4):
        assert abs(m.responders(picture(seed=j)).double().mean().item() - 0.24) <= 0.002


def test_decrement_only_on_decremental_cells_and_only_for_studied():
    m = stage()
    r = m.responders(picture(seed=1))
    foil = m.mean_counts(r, prr.FOIL)
    rep = m.mean_counts(r, prr.REPEAT)
    lure = m.mean_counts(r, prr.LURE, t_lure=0.41)
    d = m.decremental
    assert torch.allclose(rep[~d], foil[~d]) and torch.allclose(lure[~d], foil[~d])
    assert torch.allclose(rep[d], 0.5 * foil[d])
    assert torch.allclose(lure[d], (1 - 0.5 * 0.41) * foil[d])


def test_window_scales_counts():
    m = stage()
    r = m.responders(picture(seed=2))
    assert torch.allclose(m.mean_counts(r, prr.FOIL, window_ms=2000.0),
                          10 * m.mean_counts(r, prr.FOIL))


def test_noise_fano_and_shared_gain():
    m = stage()
    mu = torch.full((m.n_cells,), 2.0, dtype=torch.float64)
    g = torch.Generator().manual_seed(0)
    xs = torch.stack([m.trial(mu, g, sigma_gain=0.0) for _ in range(400)])
    assert abs(xs.var(dim=0).mean().item() / 2.0 - prr.FANO) < 0.03
    g = torch.Generator().manual_seed(1)
    means = torch.tensor([m.trial(mu, g).mean().item() for _ in range(400)])
    assert abs(means.std().item() / 2.0 - prr.SIGMA_GAIN) < 0.01


def test_p3_divides_out_shared_gain():
    m = stage()
    r = m.responders(picture(seed=3))
    mu = m.mean_counts(r, prr.REPEAT)
    a = prr.readouts(mu, m.decremental)
    b = prr.readouts(1.3 * mu, m.decremental)
    assert math.isclose(a["p3"], b["p3"], rel_tol=1e-12)
    assert b["p2"] < a["p2"]


def test_readouts_rank_repeat_lure_foil():
    m = stage()
    r = m.responders(picture(seed=4))
    vals = [prr.readouts(m.mean_counts(r, st, t_lure=0.41), m.decremental)
            for st in (prr.REPEAT, prr.LURE, prr.FOIL)]
    for k in ("p1", "p2", "p3"):
        assert vals[0][k] > vals[1][k] > vals[2][k]


def test_e30_shared_noise_keeps_variance_and_gives_recorded_correlations():
    g = torch.Generator().manual_seed(7)
    n, trials = 200, 20000
    dec = torch.zeros(n, dtype=torch.bool)
    dec[:50] = True
    lam = prr.loadings(dec, 0.05, 1.42)
    mu = torch.full((n,), 1.49, dtype=torch.float64)
    X = torch.stack([prr.shared_trial(mu, torch.randn(n, generator=g, dtype=torch.float64),
                                      torch.randn(1, generator=g, dtype=torch.float64).item(), 1.0, lam)
                     for _ in range(trials)])
    assert abs(X.var(0).mean().item() / (prr.FANO * 1.49) - 1) < 0.03
    C = torch.corrcoef(X.T)
    iu = torch.triu_indices(50, 50, 1)
    r_dd = C[:50, :50][iu[0], iu[1]].mean().item()
    r_oo = C[50:, 50:][torch.triu_indices(150, 150, 1)[0], torch.triu_indices(150, 150, 1)[1]].mean().item()
    r_do = C[:50, 50:].mean().item()
    assert abs(r_oo - 0.05) < 0.01 and abs(r_dd - 1.42 ** 2 * 0.05) < 0.015 and abs(r_do - 1.42 * 0.05) < 0.01


def test_e30_zero_loading_is_e29_trial():
    m = stage()
    mu = m.mean_counts(m.responders(picture(seed=2)), prr.FOIL)
    xi = torch.randn(mu.shape[0], generator=torch.Generator().manual_seed(1), dtype=torch.float64)
    a = prr.shared_trial(mu, xi, 0.7, 1.03, torch.zeros_like(mu))
    b = 1.03 * (mu + torch.sqrt(prr.FANO * mu) * xi)
    assert torch.allclose(a, b)
