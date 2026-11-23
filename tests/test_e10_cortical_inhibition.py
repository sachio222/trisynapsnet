"""E10 fourteenth amendment: feedforward inhibition from the perforant path and its reduction at
recall, installed around the model's dynamics and removed afterwards."""

import importlib.util
import json
from pathlib import Path

import pytest
import torch

from trisynapsnet.eval import foundations as fd

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e10_ci", REPO / "scripts" / "e10_cortical_inhibition.py")
ci = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ci)


def test_inhibition_is_rho_times_the_pooled_mean_and_scaled_at_recall():
    ext = torch.tensor([[1.0, 2.0, 3.0, 6.0], [0.0, 0.0, 0.0, 0.0]])
    with ci.rules(ci.settings("built", 0.0785), rho=0.5, recall_factor=0.68):
        study = ci.inhibited(ext)
        ci.STATE["phase"] = "recall"
        recall = ci.inhibited(ext)
        ci.STATE["phase"] = "study"
    assert torch.allclose(study[0], ext[0] - 0.5 * 3.0)
    assert torch.allclose(recall[0], ext[0] - 0.5 * 0.68 * 3.0)
    assert torch.equal(study[1], ext[1])


def test_rules_install_and_remove_every_patch_even_after_an_error():
    originals = (fd.step_dynamics, fd.recall, fd.Fire.start, fd.feedforward_inhibition)
    with pytest.raises(RuntimeError):
        with ci.rules(ci.settings(21, 0.353), rho=2.7, recall_factor=1.0):
            assert fd.step_dynamics is not originals[0] and fd.recall is not originals[1]
            assert fd.Fire.start is not originals[2]
            raise RuntimeError("stop")
    assert (fd.step_dynamics, fd.recall, fd.Fire.start, fd.feedforward_inhibition) == originals
    assert ci.STATE["phase"] == "study" and ci.NAME not in fd.SETTINGS


def test_recall_runs_in_the_recall_phase_and_returns_to_study():
    seen = []

    def fake(*a, **k):
        seen.append(ci.STATE["phase"])
        return "done"

    keep = ci._recall
    ci._recall = fake
    try:
        assert ci.recall_in_phase() == "done"
    finally:
        ci._recall = keep
    assert seen == ["recall"] and ci.STATE["phase"] == "study"


def test_the_single_cell_rate_fit_is_not_made_under_the_network_inhibition():
    """The rate rule's fit (adapted_rule) is a single-cell fit to the in-vivo f-I curve; the pooled
    perforant inhibition must not act on it, even when it is first computed inside the rules."""
    fd._ADAPTED_RULES.clear()
    s = ci.settings("built", 0.0785)
    with ci.rules(s, 2.7, ci.RECALL_REDUCTION):
        ci.STATE["phase"] = "recall"
        inside = fd.adapted_rule(s["adapt"], s["rearm"])
        ci.STATE["phase"] = "study"
    fd._ADAPTED_RULES.clear()
    outside = fd.adapted_rule(s["adapt"], s["rearm"])
    assert inside["thorny"]["K"] == outside["thorny"]["K"]
    assert inside["athorny"]["K"] == outside["athorny"]["K"]


def test_rho_zero_changes_nothing():
    ext = torch.rand(3, 5)
    with ci.rules(ci.settings("built", 0.0785), rho=0.0, recall_factor=0.68):
        assert torch.equal(ci.inhibited(ext), ext)


def test_settings_follow_the_amendment():
    s = ci.settings(21, 0.353)
    assert s["mossy"] == pytest.approx(9.6 / fd.RECURRENT_EPSP_MV)
    assert s["facilitation"] == fd.FACILITATION
    assert s["theta"] == pytest.approx(21 / fd.RECURRENT_EPSP_MV)
    assert ci.settings("built", 0.0785)["theta"] == fd.THETA_IN_VIVO
    assert len(ci.POINTS) == 16 and len(set(ci.POINTS)) == 16
    assert ci.RHO_AT_REST == pytest.approx(2.7 * 18 / 57)


def test_merge_writes_one_row_per_point(tmp_path):
    keys = ["learned|{}|{}".format(a, k) for a in ("intact", "no_dg", "no_dg_reset")
            for k in (1.0, 0.75, 0.5)]
    rows = {k: {"cells": 60.0, "own": 0.3, "others": 0.1, "best": 0.5, "active": 0.0}
            for k in keys + ["none|no_dg_reset|1.0", "none|intact|1.0", "none|no_dg|1.0"]}
    point = {"label": "x", "distinct": {"ratio": 2.0, "first": 1.9, "last": 2.1,
                                       "verdict": {"pass": True}}, "rows": rows,
             "study": {"gain": 1.0, "cells": 68.0, "reached": True},
             "recall": {"gain": 1.5, "cells": 68.0, "reached": True}}
    part = tmp_path / "a.json"
    part.write_text(json.dumps({"points": {"x": point}, "peak_rss_gb": 1.0}))
    ci.main(["--merge", str(part), "--out-json", str(tmp_path / "o.json"),
             "--out-md", str(tmp_path / "o.md")])
    assert "| x |" in (tmp_path / "o.md").read_text()
