"""E31 rule algebra and thresholds (scripts/e31_rules.py)."""

import importlib.util
from pathlib import Path

import numpy as np

spec = importlib.util.spec_from_file_location("e31", Path(__file__).resolve().parents[1] / "scripts" / "e31_rules.py")
e31 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e31)


def _R(n=200, seed=0):
    g = np.random.default_rng(seed)
    R = g.dirichlet([1, 1, 1], size=n)
    return R, g.uniform(size=n)


def test_threshold_hits_rate_with_ties():
    s = np.array([0, 0, 1, 1, 1, 2, 2, 3, 3, 3], dtype=float)
    for rate in (0.026, 0.1, 0.3, 0.55, 0.82):
        thr = e31.threshold_for(s, rate)
        assert abs(e31.p_above(s, thr).mean() - rate) < 1e-12
        thr = e31.threshold_for(s, rate, above=False)
        assert abs(e31.p_below(s, thr).mean() - rate) < 1e-12


def test_weighted_threshold():
    g = np.random.default_rng(1)
    s, w = g.normal(size=500).round(1), g.uniform(size=500)
    thr = e31.weighted_threshold(s, w, 0.05)
    assert abs((w * e31.p_above(s, thr)).mean() - 0.05) < 1e-12


def test_rules_are_distributions_and_match_coefficients():
    R, pF = _R()
    for rule in ("A", "B", "b", "c"):
        P = e31.combine(rule, R, pF)
        assert np.allclose(P.sum(axis=1), 1) and (P >= -1e-12).all()
        a, w = e31.coefficients(rule, R)
        assert np.allclose(P[:, 0], a + w * pF)


def test_c_equals_A():
    R, pF = _R(seed=3)
    assert np.abs(e31.combine("A", R, pF) - e31.combine("c", R, pF)).max() < 1e-12


def test_B_keeps_hippocampal_similar_and_b_vetoes():
    R, pF = _R(seed=4)
    assert np.allclose(e31.combine("B", R, pF)[:, 1], R[:, 1])
    assert np.allclose(e31.combine("b", R, np.ones_like(pF))[:, 0], 1 - R[:, 1])


def test_no_hippocampus_every_rule_is_familiarity():
    n = 50
    R = np.tile([0.0, 0.0, 1.0], (n, 1))
    pF = np.linspace(0, 1, n)
    for rule in ("A", "B", "b", "c"):
        assert np.allclose(e31.combine(rule, R, pF)[:, 0], pF)


def test_respond_matches_e10_thresholds():
    h = np.array([0.95, 0.914324, 0.8, 0.639567, 0.5])
    P = e31.respond(h)
    assert np.allclose(P.sum(axis=1), 1)
    assert P[0, 0] == 1 and P[2, 1] == 1 and P[4, 2] == 1
    assert abs(P[1, 0] - e31.HTHR["q_old"]) < 1e-12
