"""E11: the perirhinal familiarity module, its readouts and its combination
with the hippocampal answer (docs/e11_protocol.md)."""

import math

import pytest
import torch

from trisynapsnet.model import perirhinal as pr
from trisynapsnet.eval import familiarity as fm


def toy(n_in=200, n_cells=300, share=0.25, k_in=40, seed=3):
    return pr.Perirhinal(n_in, n_cells, share, k_in, seed=seed)


def picture(n_in=200, active=30, seed=0):
    g = torch.Generator().manual_seed(seed)
    x = torch.zeros(n_in)
    idx = torch.randperm(n_in, generator=g)[:active]
    x[idx] = torch.rand(active, generator=g) + 0.1
    # negative entries are not rates and must be ignored
    x[torch.randperm(n_in, generator=g)[:10]] -= 0.05
    return x


# ---------------------------------------------------------------- wiring

def test_wiring_counts_and_seed():
    m = toy()
    assert m.idx.shape == (300, 40)
    assert int(m.plastic.sum()) == round(0.25 * 300)
    assert torch.all(m.w == 1.0)
    m2 = toy()
    assert torch.equal(m.idx, m2.idx) and torch.equal(m.plastic, m2.plastic)
    m3 = toy(seed=4)
    assert not torch.equal(m.idx, m3.idx)


def test_cell_count_from_ratio():
    assert pr.cell_count(20449, 1.66) == 33945
    assert pr.cell_count(20449, 0.47) == 9611


# ---------------------------------------------------------------- response

def dense_drive(m, x):
    xp = x.clamp_min(0)
    return (m.w * xp[m.idx]).sum(dim=1)


def test_drive_matches_dense_and_threshold():
    m = toy()
    x = picture()
    u = m.drive(x)
    assert torch.allclose(u, dense_drive(m, x), atol=1e-5)
    theta = m.threshold(x)
    assert math.isclose(theta, 40 / 200 * x.clamp_min(0).sum().item(), rel_tol=1e-6)
    r = m.respond(x)
    assert torch.allclose(r, (dense_drive(m, x) - theta).clamp_min(0), atol=1e-5)


def test_negative_inputs_ignored():
    m = toy()
    x = picture()
    assert torch.allclose(m.respond(x), m.respond(x.clamp_min(0)))


# ---------------------------------------------------------------- learning

def test_view_depresses_only_active_inputs_onto_active_plastic_cells():
    m = toy()
    x = picture()
    r = m.respond(x)
    w0 = m.w.clone()
    m.view(x, eta=0.5)
    changed = m.w != w0
    xp = x.clamp_min(0)
    active_in = xp[m.idx] > 0
    eligible = active_in & (m.plastic & (r > 0))[:, None]
    assert torch.all(~changed | eligible)              # nothing else changes
    assert torch.all(m.w <= w0)                         # weights only fall
    assert torch.all(m.w[~m.plastic] == 1.0)            # fixed cells keep weights
    expect = w0 * (1 - 0.5 * r[:, None] * xp[m.idx]).clamp_min(pr.LTD_FLOOR)
    assert torch.allclose(m.w[eligible], expect[eligible], atol=1e-6)


def test_floor_limits_one_viewing():
    m = toy()
    x = picture()
    m.view(x, eta=1e6)
    assert m.w.min().item() >= pr.LTD_FLOOR - 1e-7
    assert pr.LTD_FLOOR == 0.46


def test_no_response_rises_after_learning():
    m = toy()
    xs = [picture(seed=s) for s in range(6)]
    before = [m.respond(x) for x in xs]
    for x in xs:
        m.view(x, eta=0.3)
    after = [m.respond(x) for x in xs]
    for b, a in zip(before, after):
        assert torch.all(a <= b + 1e-6)
        assert torch.all(a[~m.plastic] == b[~m.plastic])


def test_view_returns_first_viewing_response():
    m = toy()
    x = picture()
    r0 = m.respond(x)
    r = m.view(x, eta=0.3)
    assert torch.allclose(r, r0)


def test_eta_calibration_reaches_delta():
    ms = [toy(seed=s) for s in range(3)]
    xs = [[picture(seed=10 * s + j) for j in range(5)] for s in range(3)]
    eta = pr.calibrate_eta(ms, xs, delta=0.11)
    drop = pr.immediate_drop(ms, xs, eta)
    assert abs(drop - 0.11) < 1e-4
    # calibration leaves every module untouched
    assert all(torch.all(m.w == 1.0) for m in ms)


# ---------------------------------------------------------------- readouts

def test_readouts():
    m = toy()
    r = torch.zeros(300)
    r[m.plastic] = 1.0
    r[~m.plastic] = 2.0
    f = pr.readouts(r, m.plastic)
    n_p = int(m.plastic.sum())
    assert math.isclose(f["p1"], -(n_p * 1.0 + (300 - n_p) * 2.0) / 300, rel_tol=1e-6)
    assert math.isclose(f["p2"], -1.0, rel_tol=1e-6)
    assert math.isclose(f["p3"], 1 - 1.0 / 2.0, rel_tol=1e-6)
    assert pr.readouts(torch.zeros(300), m.plastic)["p3"] == 0.0


# ---------------------------------------------------------------- combination

def hippo(old, sim, new):
    return torch.tensor([[old, sim, new]], dtype=torch.float64)


@pytest.mark.parametrize("rule", ["A", "B"])
def test_combination_sums_to_one_and_reduces(rule):
    R = torch.tensor([[0.2, 0.5, 0.3], [0.0, 0.0, 1.0], [1.0, 0.0, 0.0]], dtype=torch.float64)
    pF = torch.tensor([0.4, 0.7, 0.1], dtype=torch.float64)
    out = fm.combine(R, pF, rule)
    assert torch.allclose(out.sum(dim=1), torch.ones(3, dtype=torch.float64))
    assert torch.allclose(fm.combine(R, torch.zeros(3, dtype=torch.float64), rule), R)
    # hippocampus removed: every answer new, so familiarity alone says old
    none = torch.tensor([[0.0, 0.0, 1.0]] * 3, dtype=torch.float64)
    o = fm.combine(none, pF, rule)
    assert torch.allclose(o[:, 0], pF) and torch.allclose(o[:, 1], torch.zeros(3, dtype=torch.float64))


def test_rule_values():
    R, pF = hippo(0.2, 0.5, 0.3), torch.tensor([0.4], dtype=torch.float64)
    a = fm.combine(R, pF, "A")[0]
    assert torch.allclose(a, torch.tensor([0.4 + 0.6 * 0.2, 0.6 * 0.5, 0.6 * 0.3], dtype=torch.float64))
    b = fm.combine(R, pF, "B")[0]
    assert torch.allclose(b, torch.tensor([0.2 + 0.3 * 0.4, 0.5, 0.3 * 0.6], dtype=torch.float64))


def test_familiarity_criterion_anchors():
    g = torch.Generator().manual_seed(1)
    rep = torch.randn(1000, generator=g).round(decimals=1) + 1.0   # ties on purpose
    foil = torch.randn(1000, generator=g).round(decimals=1)
    thr = fm.criterion(rep, foil, "repeat")
    assert abs(fm.p_pass(rep, thr).mean().item() - 0.812) < 1e-9
    thr = fm.criterion(rep, foil, "foil")
    assert abs(fm.p_pass(foil, thr).mean().item() - 0.026) < 1e-9


def test_sign_test_one_sided():
    assert fm.sign_test_less(10, 0) < 0.002
    assert fm.sign_test_less(5, 5) > 0.5
    assert math.isclose(fm.sign_test_less(1, 0), 0.5)
    assert fm.sign_test_less(0, 0) == 1.0


def test_falls_rule():
    assert fm.falls([0.5, 0.4, 0.3, 0.2, 0.1])
    assert fm.falls([0.5, 0.54, 0.3, 0.2, 0.1])
    assert not fm.falls([0.5, 0.6, 0.3, 0.2, 0.1])
    assert not fm.falls([0.1, 0.1, 0.1, 0.1, 0.1])


def test_settings_declared():
    s = fm.SETTINGS
    assert s["anchor"] == {"ratio": 1.66, "share": 0.25, "k_share": pytest.approx(3750 / 108000),
                           "delta": 0.44}
    assert set(s) == {"anchor", "rat", "f9.7", "d22", "s20", "s24", "s20_d22"}
    assert s["s20"]["response_share"] == 0.20 and s["s24"]["response_share"] == 0.24
    assert s["s20_d22"]["delta"] == 0.22 and "response_share" not in s["anchor"]
    assert s["rat"]["ratio"] == 0.47 and s["f9.7"]["share"] == 0.097
    assert s["d22"]["delta"] == 0.22
    assert fm.SUPPRESSED_RANGE == (0.097, 0.25)


def test_drop_over_familiarity_cells_and_all():
    ms = [toy(seed=s) for s in range(2)]
    xs = [[picture(seed=10 * s + j) for j in range(4)] for s in range(2)]
    eta = pr.calibrate_eta(ms, xs, delta=0.44)
    assert abs(pr.immediate_drop(ms, xs, eta) - 0.44) < 1e-4
    grand = pr.immediate_drop(ms, xs, eta, cells="all")
    assert 0.0 < grand < 0.44


# ---------------------------------------------------------------- one list

def toy_list(n_in=200, n_study=16, seed=5):
    study = torch.stack([picture(n_in, seed=100 + j) for j in range(n_study)])
    foils = torch.stack([picture(n_in, seed=900 + j) for j in range(n_study // 2)])
    reps = list(range(0, n_study, 2))
    test = torch.cat([study[reps], foils])
    types = torch.tensor([0] * len(reps) + [2] * len(foils))
    paired = torch.tensor(reps + [-1] * len(foils))
    return study, test, types, paired


def test_physiology_on_a_toy_list():
    m = toy()
    study, test, types, paired = toy_list()
    r_study = fm.study_list(m, study, eta=2.0)
    row = fm.physiology(m, r_study, test, types, paired, 7, fm._tail_table(32))
    assert row["suppressed_fixed_cells"] == 0
    assert row["increased_share"] == 0.0
    assert 0.0 <= row["suppressed_share_of_all_cells"] <= m.plastic.double().mean().item() + 1e-12
    assert 0.0 < row["drop_at_test"] < 1.0
    assert row["largest_single_viewing_depression"] <= 1 - pr.LTD_FLOOR + 1e-9
    sig = fm.test_signals(m, test)
    assert len(sig["p1"]) == len(test)
    # repeats are more familiar than foils on average under every readout
    for k in pr.READOUTS:
        v = torch.tensor(sig[k])
        assert v[types == 0].mean() > v[types == 2].mean()


def test_tail_table_matches_sign_test():
    t = fm._tail_table(10)
    for n in range(11):
        for k in range(n + 1):
            assert math.isclose(t[n, k].item(), fm.sign_test_less(k, n - k))


def test_module_for_settings():
    m = fm.module_for("anchor", 2000, 0)
    assert m.n_cells == pr.cell_count(2000, 1.66) and m.k_in == pr.half_up(3750 / 108000 * 2000)
    m2 = fm.module_for("anchor", 2000, 0)
    assert torch.equal(m.idx, m2.idx)


def test_e11b_checks_on_a_toy_list():
    m = pr.Perirhinal(200, 300, 0.25, 40, seed=3, response_share=0.2)
    study, test, types, paired = toy_list(n_study=128)
    s1 = fm.specificity(m, study, 2.0, 1, pairs=5)
    assert s1["s1_same_loss"] >= 0 and torch.all(m.w == 1.0)
    fm.study_list(m, study, 2.0)
    s2 = fm.extra_loss_by_quartile(m, test, types, paired)
    assert len(s2["s2_extra_loss_by_quartile"]) == 4
    assert 0.0 <= s2["foil_loss_after_list"] <= 1.0
