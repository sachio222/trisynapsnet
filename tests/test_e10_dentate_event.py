"""E10 twentieth amendment: active mossy inputs per CA3 cell per event set from recordings."""

import importlib.util
import json
from pathlib import Path

import pytest
import torch

from trisynapsnet.eval import foundations as fd
from trisynapsnet.eval import recognition as rc

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e10_dentate_event", REPO / "scripts" / "e10_dentate_event.py")
de = importlib.util.module_from_spec(spec)
spec.loader.exec_module(de)


def pattern(items=40, n_dg=3000, share=0.02, seed=0):
    g = torch.Generator().manual_seed(seed)
    D = torch.zeros(items, n_dg)
    for i in range(items):
        D[i, torch.randperm(n_dg, generator=g)[:int(share * n_dg)]] = torch.rand(int(share * n_dg),
                                                                                 generator=g) + 0.5
    return D


def test_only_pattern_cells_fire_and_the_draw_is_fixed_by_its_key():
    D = pattern()
    with de.dentate_events(0.34):
        a = de.thin(D, 280, 7000, "study")
        b = de.thin(D, 280, 7000, "study")
        c = de.thin(D, 280, 7000, "test")
    assert torch.equal(a, b) and not torch.equal(a, c)
    assert ((a > 0) <= (D > 0)).all()
    assert torch.equal(a[a > 0], D[a > 0])          # values of the firing cells unchanged


def test_expected_active_inputs_per_ca3_cell_is_E():
    n_dg, n_ca3 = 3000, 400
    mossy = rc.MossyFibres(n_dg, n_ca3, 280, seed=3)
    D = pattern(items=200, n_dg=n_dg)
    for E in (0.34, 2.0):
        with de.dentate_events(E):
            Dt = de.thin(D, 280, 5000, "study")
        counts = fd.mossy_counts(mossy, Dt)
        assert counts.mean().item() == pytest.approx(E, rel=0.1)
    full = fd.mossy_counts(mossy, D).mean().item()
    assert full == pytest.approx(280 * 0.02, rel=0.05)


def test_no_change_without_the_rule_and_patches_removed():
    keep = (fd.study_parts, fd.Study.__init__)
    D = pattern()
    assert torch.equal(de.thin(D, 280, 1, "study"), D)        # no rule installed
    with pytest.raises(RuntimeError):
        with de.dentate_events(0.01):
            assert fd.study_parts is de.study_parts and fd.Study.__init__ is de.study_init
            raise RuntimeError("stop")
    assert (fd.study_parts, fd.Study.__init__) == keep and de.DENTATE["E"] is None


def test_study_parts_thins_the_study_drive(monkeypatch):
    seen = {}

    def fake(s, n_ca3, mossy, D, seed, bursts):
        seen["D"] = D
        return "ok"

    monkeypatch.setattr(de, "_study_parts", fake)
    D = pattern()
    with de.dentate_events(0.01):
        assert fd.study_parts({}, 10, type("M", (), {"in_degree": 280})(), D, 9000, None) == "ok"
    assert (seen["D"] > 0).sum() < (D > 0).sum()
    with de.dentate_events(0.01):
        want = de.thin(D, 280, 9000, "study")
    assert torch.equal(seen["D"], want)


def test_points_and_merge(tmp_path):
    assert len(de.POINTS) == 4 and len(set(de.POINTS)) == 4
    keys = ["learned|no_dg_reset|1.0", "learned|no_dg_reset|0.75", "learned|no_dg_reset|0.5",
            "none|no_dg_reset|1.0", "learned|no_dg|1.0", "learned|intact|0.5", "none|intact|0.5",
            "learned|intact|1.0"]
    r = {"E": 0.01, "p": 0.3, "share": 0.36, "ec_similarity": 0.05,
         "study": {"reached": True, "cells": 68.2, "gain": 3.0}, "recall": {"reached": True, "gain": 2.0},
         "distinct": {"ratio": 1.5, "first": 1.4, "last": 1.6, "verdict": {"pass": True}},
         "dentate": {"study_inputs": 0.01, "test_inputs": 0.01, "study_silent": 0.3, "test_silent": 0.3},
         "rows": {k: {"best": 0.5, "own": 0.2, "others": 0.05, "active": 0.1, "cells": 60.0,
                      "same": 0.25, "first": 0.0} for k in keys}, "seconds": 900.0}
    part = tmp_path / "a.json"
    part.write_text(json.dumps({"points": {"x": r}, "peak_rss_gb": None}))
    cell = tmp_path / "c.json"
    cell.write_text(json.dumps({"check1_vyleta_slice_end": {"pass": True},
                                "check1_as_seventeenth": {"pass": False},
                                "check2_zucca_main": {"pass": True}}))
    de.main(["--merge", str(part), "--out-json", str(tmp_path / "o.json"),
             "--out-md", str(tmp_path / "o.md"), "--cell-json", str(cell)])
    text = (tmp_path / "o.md").read_text()
    assert "| 0.01 | 0.3 | 0.05 | 68.2 |" in text and "check 1" in text
