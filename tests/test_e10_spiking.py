"""E10 seventeenth amendment: the spiking CA3 cell (spike response model)."""

import importlib.util
import json
from pathlib import Path

import pytest
import torch

from trisynapsnet.eval import foundations as fd

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e10_spiking", REPO / "scripts" / "e10_spiking.py")
sp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sp)


def one_cell(theta_units, thorny=True, n=1):
    t = torch.full((n, 1), thorny)
    cells = fd.Cells(torch.full((n, 1), float(theta_units)), t, adapt=None)
    cells.burst_hz = torch.zeros(n, 1)
    return fd.Fire(0.0, cells)


def test_one_mossy_input_peaks_at_its_size():
    for x in (0.5, 3.0, 17.1):
        fire = one_cell(1e6)
        out = sp.simulate(fd.State(torch.zeros(1, 1)), torch.zeros(1, 1), sp._NoRecurrent(), fire,
                          100, arrivals={0: torch.full((1, 1), x)}, trace=True)
        assert out[4].max().item() == pytest.approx(x, rel=1e-5)


def test_one_recurrent_spike_peaks_at_the_weight_and_decays_with_54_ms():
    W = torch.tensor([[0.0, 1.78], [0.0, 0.0]])
    t = torch.ones(1, 2, dtype=torch.bool)
    cells = fd.Cells(torch.tensor([[0.5, 1e6]]), t, adapt=None)
    cells.burst_hz = torch.zeros(1, 2)
    ext = torch.tensor([[1.0, 0.0]])
    with sp.spiking(refractory_ms=1e4):        # cell 0 spikes once, at step 0
        out = sp.simulate(fd.State(torch.zeros(1, 2)), ext, fd.DenseRecurrent(W), fd.Fire(0.0, cells),
                          40, trace=True)
    v = out[4][:, 0, 1]
    assert v.max().item() == pytest.approx(1.78, rel=1e-5)
    k = int(v.argmax())
    assert k == 1                                  # one step after the spike
    assert v[k + 10].item() == pytest.approx(1.78 * torch.exp(torch.tensor(-20 / 54.4)).item(),
                                             rel=1e-4)


def test_a_cell_spikes_at_its_threshold_and_not_below():
    for held, expect in ((4.0, True), (4.0 - 1e-4, False)):
        fire = one_cell(4.0)
        _, _, _, fired = sp.simulate(fd.State(torch.zeros(1, 1)), torch.full((1, 1), held),
                                     sp._NoRecurrent(), fire, 5)
        assert bool(fired[0, 0]) is expect


def test_no_second_spike_within_the_refractory_period():
    for ref, steps in ((4.0, 2), (2.0, 1)):
        with sp.spiking(refractory_ms=ref):
            fire = one_cell(1.0)
            st, _, _, _ = sp.simulate(fd.State(torch.zeros(1, 1)), torch.full((1, 1), 1e4),
                                      sp._NoRecurrent(), fire, 20)
        assert st.spikes.item() == 20 // steps


def test_afterhyperpolarization_sums_and_decays():
    with sp.spiking(refractory_ms=1e4):
        fire = one_cell(1.0)
        st, _, _, _ = sp.simulate(fd.State(torch.zeros(1, 1)), torch.full((1, 1), 2.0),
                                  sp._NoRecurrent(), fire, 11)
    assert st.w.item() == pytest.approx(6.2 / 0.56 * torch.exp(torch.tensor(-20 / 84.93)).item(),
                                        rel=1e-4)


def test_thresholds_follow_the_rule_and_stay_above_rest():
    n = 200_000
    thorny = torch.ones(n, dtype=torch.bool)
    th = sp.threshold_mv(thorny, 3, "vivo")
    assert th.min().item() > 0
    assert th.median().item() == pytest.approx(13.21, abs=0.1)   # the normal cut at rest: 13 + 6.67 x 0.032
    a = sp.threshold_mv(torch.zeros(n, dtype=torch.bool), 3, "slice")
    assert a.min().item() > 0 and a.median().item() == pytest.approx(15.0, abs=0.2)
    assert torch.equal(th, sp.threshold_mv(thorny, 3, "vivo"))


def test_patch_is_removed_after_an_error():
    keep = (fd.step_dynamics, fd.Fire.start, fd.cell_thresholds)
    with pytest.raises(RuntimeError):
        with sp.spiking("slice", 2.0, 50.0):
            assert fd.step_dynamics is sp.step and fd.cell_thresholds is sp.cell_thresholds
            assert sp.CONFIG["end"] == "slice"
            raise RuntimeError("stop")
    assert (fd.step_dynamics, fd.Fire.start, fd.cell_thresholds) == keep
    assert sp.CONFIG == sp.DEFAULT


def test_nested_inside_the_cortical_rules_and_removed_in_order():
    s = sp.ci.settings("built", 0.0785)
    orig = (fd.step_dynamics, fd.Fire.start)
    with sp.ci.rules(s, sp.ci.RHO_AT_REST, sp.ci.RECALL_REDUCTION):
        mid = (fd.step_dynamics, fd.Fire.start)
        with sp.spiking():
            ext = torch.tensor([[2.0, 0.0]])
            st = fd.Fire.start(fd.Fire(0.0, None), ext)
            assert torch.allclose(st.V, ext - sp.ci.RHO_AT_REST * 1.0)
        assert (fd.step_dynamics, fd.Fire.start) == mid
    assert (fd.step_dynamics, fd.Fire.start) == orig


def test_study_and_recall_sets_agree_under_the_plateau_rule(monkeypatch):
    """The synapses the spiking study switches are the ones recall reads (potentiated_set)."""
    torch.manual_seed(0)
    n, d, deg, ec = 30, 6, 5, 8
    s = dict(fd.SETTINGS["full"], event_f=0.0785, pp_f=None)
    thorny = torch.ones(1, n, dtype=torch.bool)
    C = (torch.rand(1, n, n) < 0.5) & ~torch.eye(n, dtype=torch.bool)[None]
    mossy = torch.zeros(1, d, n)
    for i in range(d):
        mossy[0, i, torch.randperm(n)[:8]] = 40.0
    act = torch.rand(1, d, ec) < 0.5
    idx = torch.stack([torch.randperm(ec)[:deg] for _ in range(n)])[None]
    made = []

    class Capture(fd.StudyRecurrent):
        def __init__(self, *a, **k):
            super().__init__(*a, **k)
            self.W0 = self.W.clone()
            made.append(self)

    monkeypatch.setattr(fd, "StudyRecurrent", Capture)
    with sp.pl.plateau_rule(0.5), sp.spiking():
        cells = fd.make_cells(s, sp.cell_thresholds(None, thorny, None, seed=5), thorny, "study")
        out, _, _, _ = fd.study_sequence(mossy, None, act, idx, thorny, fd.Fire(0.5, cells), s, C,
                                         seeds=[5])
        stored = out[0] > 0
        ps = fd.potentiated_set(stored, act[0], C[0], idx[0], s, 5)
    assert stored.sum().item() > 0
    changed = made[0].W[0] != made[0].W0[0]
    assert changed.any() and torch.equal(changed, ps["rec_set"])


def test_points_and_merge(tmp_path):
    assert len(sp.POINTS) == 7 and len(set(sp.POINTS)) == 7
    keys = ["learned|no_dg_reset|1.0", "learned|no_dg_reset|0.75", "learned|no_dg_reset|0.5",
            "none|no_dg_reset|1.0", "learned|no_dg|1.0", "learned|intact|0.5", "none|intact|0.5",
            "learned|intact|1.0"]
    r = {"end": "vivo", "p": 0.3, "share": 0.5, "ec_similarity": 0.09,
         "study": {"reached": True}, "recall": {"reached": True},
         "distinct": {"ratio": 1.5, "first": 1.4, "last": 1.6, "verdict": {"pass": True}},
         "rows": {k: {"best": 0.5, "own": 0.2, "others": 0.05, "active": 0.1, "cells": 60.0}
                  for k in keys}}
    part = tmp_path / "a.json"
    part.write_text(json.dumps({"points": {"x": r}, "peak_rss_gb": None}))
    cell = tmp_path / "c.json"
    cell.write_text(json.dumps({"check1_vyleta_slice_end": {"pass": True},
                                "check2_zucca_main": {"pass": False}}))
    sp.main(["--merge", str(part), "--out-json", str(tmp_path / "o.json"),
             "--out-md", str(tmp_path / "o.md"), "--cell-json", str(cell)])
    text = (tmp_path / "o.md").read_text()
    assert "| 13.0 mV above −57 | 0.3 | 0.09 |" in text and "check 2" in text and "failed" in text
