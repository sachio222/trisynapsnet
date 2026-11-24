"""E11b: a per-picture response share sets the perirhinal threshold."""

import torch

from trisynapsnet.model import perirhinal as pr


def picture(n_in=400, active=60, seed=0):
    g = torch.Generator().manual_seed(seed)
    x = torch.zeros(n_in)
    x[torch.randperm(n_in, generator=g)[:active]] = torch.rand(active, generator=g) + 0.1
    return x


def module(share_resp, seed=2):
    return pr.Perirhinal(400, 1000, 0.25, 60, seed=seed, response_share=share_resp)


def test_share_of_cells_responding_with_initial_weights():
    for s in (0.02, 0.1, 0.4):
        m = module(s)
        for j in range(5):
            r = m.respond(picture(seed=j))
            assert abs((r > 0).float().mean().item() - s) <= 0.002


def test_threshold_is_fixed_by_initial_weights():
    m = module(0.1)
    x = picture(seed=1)
    t0 = m.threshold(x)
    for j in range(5):
        m.view(picture(seed=10 + j), eta=1.0)
    m.view(x, eta=1.0)
    assert m.threshold(x) == t0
    assert (m.respond(x) > 0).float().mean().item() <= 0.1 + 1e-9


def test_default_rule_unchanged():
    m = pr.Perirhinal(400, 1000, 0.25, 60, seed=2)
    x = picture(seed=3)
    assert abs(m.threshold(x) - 60 / 400 * x.clamp_min(0).sum().item()) < 1e-6


def test_sparser_response_means_more_specific_depression():
    """After a list, an unstudied picture keeps more of its response when
    fewer cells respond to each picture."""
    loss = {}
    for s in (0.02, 0.4):
        m = module(s, seed=5)
        for j in range(40):
            m.view(picture(seed=100 + j), eta=3.0)
        new = [picture(seed=900 + j) for j in range(10)]
        a = sum(m.respond(x)[m.plastic].sum().item() for x in new)
        n = sum(m.respond(x, naive=True)[m.plastic].sum().item() for x in new)
        loss[s] = 1 - a / n
    assert loss[0.02] < loss[0.4]


def test_cross_adaptation_bounds():
    m = module(0.2, seed=7)
    a = picture(seed=1)
    w0 = m.w.clone()
    assert abs(pr.cross_adaptation(m, a, a, eta=2.0, rd_max=1.0)["ratio"] - 1.0) < 1e-9
    # a picture with no active input in common cannot depress A's synapses
    b = torch.zeros(400)
    b[a.clamp_min(0) == 0] = 0.5
    r = pr.cross_adaptation(m, a, b, eta=2.0, rd_max=1.0)
    assert r["cross_loss_all_cells"] == 0.0
    assert torch.equal(m.w, w0)            # the module is left as it was
