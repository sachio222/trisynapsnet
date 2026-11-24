"""trisynapsnet.model.entorhinal: wiring, active-input counts, the overlap
score and a threshold stage whose active share is an output."""

import torch

from trisynapsnet.model import entorhinal as ec


def binary_codes(n=40, dim=3000, active=180, shared=120, seed=0):
    """Codes that share a common pool of units, so they overlap."""
    g = torch.Generator().manual_seed(seed)
    pool = torch.randperm(dim, generator=g)[:300]
    out = torch.zeros(n, dim)
    for i in range(n):
        a = pool[torch.randperm(300, generator=g)[:shared]]
        b = torch.randperm(dim, generator=g)[:active - shared]
        out[i, a] = 1.0
        out[i, b] = 1.0
    return out


def test_wiring_is_seeded_without_repeats():
    a = ec.wire(500, 3000, 50, seed=3)
    b = ec.wire(500, 3000, 50, seed=3)
    c = ec.wire(500, 3000, 50, seed=4)
    assert a.shape == (500, 50)
    assert torch.equal(a, b) and not torch.equal(a, c)
    assert all(len(set(r.tolist())) == 50 for r in a[:20])
    assert int(a.min()) >= 0 and int(a.max()) < 3000


def test_counts_match_dense_sum():
    X = binary_codes(5)
    idx = ec.wire(200, X.shape[1], 60, seed=1)
    n = ec.active_counts(idx, X > 0)
    dense = torch.zeros(200, X.shape[1])
    dense.scatter_(1, idx, 1.0)
    assert torch.equal(n, ((X > 0).float() @ dense.T))


def test_score_is_phi_zero_for_independent_one_for_identical():
    g = torch.Generator().manual_seed(0)
    A = torch.rand(60, 4000, generator=g) < 0.05
    assert abs(ec.score(A)) < 0.01
    B = A[:1].repeat(30, 1)
    assert abs(ec.score(B) - 1.0) < 1e-9
    a, b = A[0], A[1]
    assert abs(ec.pair_score(a, a) - 1.0) < 1e-9
    assert abs(ec.pair_score(a, b)) < 0.05


def test_sparser_threshold_lowers_overlap():
    X = binary_codes()
    idx = ec.wire(3000, X.shape[1], 200, seed=2)
    n = ec.active_counts(idx, X > 0)
    s_in = ec.score(X > 0)
    s_dense = ec.score(ec.top_share(n, 0.2))
    s_sparse = ec.score(ec.top_share(n, 0.01))
    assert s_in > 0.2
    assert s_sparse < s_dense


def test_top_share_per_row_and_global():
    n = torch.arange(20.0).repeat(3, 1)
    A = ec.top_share(n, 0.25)
    assert torch.equal(A.sum(dim=1), torch.tensor([5, 5, 5]))
    G = ec.global_share(n * torch.tensor([[1.0], [0.5], [0.0]]), 0.25)
    assert G.sum().item() == 15 and G[0].sum() > G[2].sum()


def test_stage_holds_each_event_at_its_share_and_is_seeded():
    X = binary_codes()
    st = ec.Stage(X.shape[1], 2000, 100, share=0.05, seed=9)
    Y = st(X)
    assert Y.shape == (X.shape[0], 2000) and Y.dtype == torch.float32
    assert torch.equal(Y.sum(dim=1), torch.full((X.shape[0],), 100.0))
    assert set(Y.unique().tolist()) <= {0.0, 1.0}
    assert torch.equal(Y, ec.Stage(X.shape[1], 2000, 100, share=0.05, seed=9)(X))
    assert not torch.equal(Y, ec.Stage(X.shape[1], 2000, 100, share=0.05, seed=10)(X))
    # a negative code value is not an active input
    assert torch.equal(st(X), st(torch.where(X > 0, X, -X - 1)))


def test_chain_feeds_each_stage_from_the_one_before():
    X = binary_codes()
    a = ec.Stage(X.shape[1], 1500, 80, share=0.05, seed=1)
    b = ec.Stage(1500, 1200, 60, share=0.03, seed=2)
    ch = ec.Chain([a, b])
    out = ch(X)
    assert torch.equal(out[0], a(X)) and torch.equal(out[1], b(a(X)))
