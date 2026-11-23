"""E10 nineteenth amendment: the spiking CA3 cell with a rising perforant input, the in-vivo
distance to threshold and the network's own mossy weights in check 1."""

import importlib.util
import json
import math
from pathlib import Path

import pytest
import torch

from trisynapsnet.eval import foundations as fd

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e10_spiking2", REPO / "scripts" / "e10_spiking2.py")
s2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s2)
sp = s2.sp


def one_cell(n=1, thorny=True):
    t = torch.full((n,), thorny)
    cells = fd.Cells(torch.full((n,), 1e6), t, adapt=None)
    cells.burst_hz = torch.zeros(n)
    return fd.Fire(0.0, cells)


def test_distance_follows_the_fit_and_is_cut_at_zero():
    n = 400_000
    d = s2.distance_mv(torch.ones(n, dtype=torch.bool), ("t", 1))
    assert d.min().item() > 0
    mu, sd = s2.DISTANCE_MV
    a = -mu / sd
    lo = 0.5 * math.erfc(-a / math.sqrt(2))
    mean = mu + sd * math.exp(-a * a / 2) / math.sqrt(2 * math.pi) / (1 - lo)
    assert d.mean().item() == pytest.approx(mean, abs=0.01)
    a_ = s2.distance_mv(torch.zeros(n, dtype=torch.bool), ("t", 1))
    assert a_.mean().item() == pytest.approx(fd.ATHORNY_THETA * mean, abs=0.01)
    assert torch.equal(d, s2.distance_mv(torch.ones(n, dtype=torch.bool), ("t", 1)))
    assert not torch.equal(d, s2.distance_mv(torch.ones(n, dtype=torch.bool), ("t", 2)))


def test_a_uniform_draw_of_zero_gives_a_distance_above_zero(monkeypatch):
    real = torch.rand

    def zeros(*a, **k):
        return torch.zeros_like(real(*a, **k))

    monkeypatch.setattr(torch, "rand", zeros)
    for thorny in (True, False):
        d = s2.distance_mv(torch.full((10,), thorny), ("t", 0))
        assert (d > 0).all()


def test_the_fitted_shares_come_back_for_zuccas_inputs():
    """Check 2 can only test the entry: one input of x mV fires the share P(d <= x | d > 0)."""
    n = 200_000
    nd = torch.distributions.Normal(*s2.DISTANCE_MV)
    p0 = nd.cdf(torch.tensor(0.0)).item()
    for mv in (0.89, 1.69):
        got = s2.zucca_share(n, mv, seed=3)
        want = (nd.cdf(torch.tensor(mv)).item() - p0) / (1 - p0)
        assert got == pytest.approx(want, abs=0.005)


def test_draws_are_per_event_or_per_cell():
    th = torch.ones(1, 50, dtype=torch.bool)
    with s2.context(phase="study", seeds=[7000], i=0):
        a = s2.event_thetas(th, 1)
        b = s2.event_thetas(th, 1)
    with s2.context(phase="study", seeds=[7000], i=0):
        a2 = s2.event_thetas(th, 1)
    assert torch.equal(a, a2) and not torch.equal(a, b)
    s2.CONFIG["draw"] = "cell"
    try:
        with s2.context(phase="study", seeds=[7000], i=0):
            c = s2.event_thetas(th, 1)
            d = s2.event_thetas(th, 1)
        with s2.context(phase="recall", ls=7000, row=0):
            e = s2.event_thetas(th, 1)
    finally:
        s2.CONFIG.update(s2.DEFAULT)
    assert torch.equal(c, d) and torch.equal(c, e)


def test_recall_rows_get_the_same_draw_in_every_call():
    th = torch.ones(50, dtype=torch.bool)
    with s2.context(phase="recall", ls=5000, row=0):
        x = torch.cat([s2.event_thetas(th, 3), s2.event_thetas(th, 2)])
    with s2.context(phase="recall", ls=5000, row=0):
        y = s2.event_thetas(th, 5)
    assert torch.equal(x, y)


def test_perforant_input_rises_straight_to_its_time_to_peak():
    for ttp in (10.48, 23.85):
        s2.CONFIG["ttp_ms"] = ttp
        try:
            fire = one_cell()
            out = s2.simulate(fd.State(torch.zeros(1, 1)), torch.full((1, 1), 5.0), sp._NoRecurrent(),
                              fire, 20, theta=torch.full((1, 1), 1e6), trace=True)
        finally:
            s2.CONFIG.update(s2.DEFAULT)
        v = out[4][:, 0, 0]
        for k in range(20):
            assert v[k].item() == pytest.approx(5.0 * min(1.0, 2.0 * k / ttp), rel=1e-5, abs=1e-6)
    s2.CONFIG["ttp_ms"] = 0.0
    try:
        out = s2.simulate(fd.State(torch.zeros(1, 1)), torch.full((1, 1), 5.0), sp._NoRecurrent(),
                          one_cell(), 3, theta=torch.full((1, 1), 1e6), trace=True)
    finally:
        s2.CONFIG.update(s2.DEFAULT)
    assert out[4][0, 0, 0].item() == pytest.approx(5.0)


def test_the_same_as_the_seventeenth_simulate_with_no_rise():
    torch.manual_seed(1)
    W = (torch.rand(30, 30) < 0.3).float() * 1.78
    t = torch.ones(4, 30, dtype=torch.bool)
    theta = torch.rand(4, 30) * 6 + 1
    cells = fd.Cells(theta, t, adapt=None)
    cells.burst_hz = torch.zeros(4, 30)
    ext = torch.rand(4, 30) * 6
    s2.CONFIG["ttp_ms"] = 0.0
    try:
        with sp.spiking():
            a = sp.simulate(fd.State(torch.zeros(4, 30)), ext, fd.DenseRecurrent(W), fd.Fire(0.3, cells), 28)
            b = s2.simulate(fd.State(torch.zeros(4, 30)), ext, fd.DenseRecurrent(W), fd.Fire(0.3, cells), 28,
                            theta=theta)
    finally:
        s2.CONFIG.update(s2.DEFAULT)
    assert torch.equal(a[0].spikes, b[0].spikes) and torch.equal(a[3], b[3])


def test_first_step_spikes_are_counted():
    s2.FIRST.clear()
    with s2.context(phase="recall", ls=1, row=0):
        fire = one_cell(3)
        ext = torch.tensor([[0.0, 0.0, 0.0]] * 2)
        s2.CONFIG["ttp_ms"] = 0.0
        try:
            s2.step(fd.State(torch.zeros(2, 3)), ext + torch.tensor([[100.0, 0.0, 100.0]]), sp._NoRecurrent(),
                    fire, 3)
        finally:
            s2.CONFIG.update(s2.DEFAULT)
    assert torch.equal(torch.cat(s2.FIRST), torch.tensor([2.0, 2.0]))


def test_check1_network_weights_have_the_network_mean_and_spread():
    w = s2.network_mossy_mv(200_000, seed=2)
    assert w.mean().item() == pytest.approx(9.6, rel=1e-6)
    assert w.std().item() == pytest.approx(19.2 / math.sqrt(12), rel=0.01)
    assert w.min().item() >= 0 and w.max().item() <= 19.3


def test_the_single_cell_rate_fit_is_made_outside_every_patch():
    fd._ADAPTED_RULES.clear()
    s2.fit_rate_rule()
    keep = {k: json.dumps(v, sort_keys=True, default=str) for k, v in fd._ADAPTED_RULES.items()}
    s = sp.ci.settings("built", sp.pl.BASE_F)
    with sp.pl.plateau_rule(0.3), sp.ci.rules(s, sp.ci.RHO_AT_REST, sp.ci.RECALL_REDUCTION), s2.spiking2():
        fit = fd.adapted_rule(fd.ADAPT, fd.REARM_MS)
    assert {k: json.dumps(v, sort_keys=True, default=str) for k, v in fd._ADAPTED_RULES.items()} == keep
    assert fit["thorny"]["K"] == pytest.approx(12.0, abs=0.05)
    assert fit["athorny"]["K"] == pytest.approx(8.85, abs=0.05)


def test_patches_are_removed_after_an_error():
    keep = (fd.step_dynamics, fd.Fire.start, fd.cell_thresholds, fd.study_sequence, fd.recall)
    with pytest.raises(RuntimeError):
        with s2.spiking2(ttp_ms=23.85, draw="cell", athorny=1.0):
            assert fd.step_dynamics is s2.step and s2.CONFIG["draw"] == "cell"
            raise RuntimeError("stop")
    assert (fd.step_dynamics, fd.Fire.start, fd.cell_thresholds, fd.study_sequence, fd.recall) == keep
    assert s2.CONFIG == s2.DEFAULT and not s2.CTX


def test_study_without_seeds_is_refused():
    with s2.spiking2():
        with pytest.raises(ValueError):
            with s2.context(phase="study", seeds=None, i=0):
                s2.event_thetas(torch.ones(1, 5, dtype=torch.bool), 1)


def test_study_and_recall_sets_agree_under_the_plateau_rule(monkeypatch):
    torch.manual_seed(0)
    n, d, deg, ec = 30, 6, 5, 8
    s = dict(fd.SETTINGS["full"], event_f=0.0785, pp_f=None)
    thorny = torch.ones(1, n, dtype=torch.bool)
    C = (torch.rand(1, n, n) < 0.5) & ~torch.eye(n, dtype=torch.bool)[None]
    mossy = torch.zeros(1, d, n)
    for i in range(d):
        mossy[0, i, torch.randperm(n)[:8]] = 10.0
    act = torch.rand(1, d, ec) < 0.5
    idx = torch.stack([torch.randperm(ec)[:deg] for _ in range(n)])[None]
    made = []

    class Capture(fd.StudyRecurrent):
        def __init__(self, *a, **k):
            super().__init__(*a, **k)
            self.W0 = self.W.clone()
            made.append(self)

    monkeypatch.setattr(fd, "StudyRecurrent", Capture)
    with sp.pl.plateau_rule(0.5), s2.spiking2():
        cells = fd.make_cells(s, fd.cell_thresholds(None, thorny, None, seed=5), thorny, "study")
        out, _, _, _ = fd.study_sequence(mossy, None, act, idx, thorny, fd.Fire(0.5, cells), s, C,
                                         seeds=[5])
        stored = out[0] > 0
        ps = fd.potentiated_set(stored, act[0], C[0], idx[0], s, 5)
    assert stored.sum().item() > 0
    changed = made[0].W[0] != made[0].W0[0]
    assert changed.any() and torch.equal(changed, ps["rec_set"])


def test_points_and_merge(tmp_path):
    assert len(s2.POINTS) == 11 and len(set(s2.POINTS)) == 11
    keys = ["learned|no_dg_reset|1.0", "learned|no_dg_reset|0.75", "learned|no_dg_reset|0.5",
            "none|no_dg_reset|1.0", "learned|no_dg|1.0", "learned|intact|0.5", "none|intact|0.5",
            "learned|intact|1.0"]
    r = {"ttp_ms": 10.48, "p": 0.3, "share": 0.36, "draw": "event", "athorny": 0.4,
         "ec_similarity": 0.05, "study": {"reached": True, "cells": 68.0},
         "recall": {"reached": True, "cells": 68.0},
         "distinct": {"ratio": 1.5, "first": 1.4, "last": 1.6, "verdict": {"pass": True}},
         "rows": {k: {"best": 0.5, "own": 0.2, "others": 0.05, "active": 0.1, "cells": 60.0,
                      "same": 0.25, "first": 3.0} for k in keys}, "seconds": 900.0}
    part = tmp_path / "a.json"
    part.write_text(json.dumps({"points": {"x": r}, "peak_rss_gb": None}))
    cell = tmp_path / "c.json"
    cell.write_text(json.dumps({"check1_vyleta_slice_end": {"pass": True},
                                "check1_as_seventeenth": {"pass": False},
                                "check2_zucca_main": {"pass": True}}))
    s2.main(["--merge", str(part), "--out-json", str(tmp_path / "o.json"),
             "--out-md", str(tmp_path / "o.md"), "--cell-json", str(cell)])
    text = (tmp_path / "o.md").read_text()
    assert "| 10.48 | 0.3 | 0.05 |" in text and "check 1" in text and "passed" in text
