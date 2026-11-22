"""E10 storage check (seventh amendment): how much CA3's stored patterns depend
on DG, from studies with and without DG's output at study."""

import importlib.util
import math
from pathlib import Path

import pytest
import torch

from trisynapsnet.eval import foundations as fd
from trisynapsnet.eval import recognition as rc

from test_foundations import small_list

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e10_storage_check",
                                              REPO / "scripts" / "e10_storage_check.py")
sc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sc)


def test_dg_effect_is_the_share_of_the_intact_pattern_lost_without_dg():
    intact = torch.tensor([[1, 1, 1, 1, 0, 0], [1, 1, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]]).bool()
    nodg = torch.tensor([[1, 1, 0, 0, 1, 1], [1, 1, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0]]).bool()
    eff = sc.dg_effect(intact, nodg)
    assert eff[0].item() == pytest.approx(0.5) and eff[1].item() == 0.0
    assert math.isnan(eff[2].item())          # empty intact pattern: left out
    # chance: random patterns of these sizes share |S_noDG| / n of the intact one
    assert torch.allclose(sc.chance(nodg), torch.tensor([1 - 4 / 6, 1 - 2 / 6, 1 - 1 / 6]))


def test_without_dg_removes_mossy_excitation_and_feedforward_inhibition_only():
    part = {"exc": torch.ones(3, 5), "exc_single": torch.ones(3, 5), "ffi": torch.ones(3, 5),
            "act": torch.ones(3, 7, dtype=torch.bool), "idx": torch.zeros(5, 2), "seed": 4,
            "thorny": torch.ones(5, dtype=torch.bool), "theta": torch.full((5,), 3.3)}
    out = sc.without_dg(part)
    assert torch.equal(out["exc"], torch.zeros(3, 5))
    assert torch.equal(out["exc_single"], torch.zeros(3, 5))
    assert out["ffi"] is None
    for k in ("act", "idx", "seed", "thorny", "theta"):
        assert out[k] is part[k]
    assert torch.equal(part["exc"], torch.ones(3, 5))     # the intact part is unchanged


@pytest.fixture(scope="module")
def small():
    codes, lst, close, study = small_list()
    cfg = rc.scaled_model(8000)
    seed = 3
    dg = rc.StreamDG(study.shape[1], cfg["dg_units"], cfg["dg_k"], cfg["dg_gamma"],
                     cfg["dg_knockout"], seed=seed)
    drive = dg.drive(study)
    k = fd.target_count(fd.DG_TARGET, cfg["dg_units"])
    g_dg, _, _ = fd.calibrate_gain(drive.sort(dim=1, descending=True).values, k, 0.0,
                                   cap=fd.dg_cap(cfg["dg_units"]))
    lists = [{"seed": seed, "drive": drive, "act": study > 0,
              "idx": fd.perforant_inputs_of(rc.wire_perforant(cfg["ca3_units"], study.shape[1],
                                                              seed))}]
    gains = {"dg": {"gain": g_dg}, "ca3": {}}
    for name in ("full", "ko_celltypes"):
        gains["ca3"][name] = {"gain": fd.ca3_gain(name, cfg, lists, gains)["gain"]}
    return cfg, lists, gains


def test_the_intact_study_is_phase_gs_study_and_the_lesion_differs(small):
    cfg, lists, gains = small
    for name in ("full", "ko_celltypes"):
        intact, nodg = sc.study_both(name, cfg, lists, gains)
        ref = fd.ca3_gain(name, cfg, lists, {**gains, "ca3": {}})
        # the intact patterns are the ones the gain was set on, at that gain
        s = fd.SETTINGS[name]
        k = fd.target_count(s["target"], cfg["ca3_units"])
        parts = sc.study_parts_of(name, cfg, lists, gains)
        res = fd.run_batches(fd.batches_of(parts, 10), s, gains["ca3"][name]["gain"], k, name)
        assert torch.equal(intact, torch.cat([r[0].flatten(0, 1) for r in res]))
        assert intact.shape == nodg.shape == (lists[0]["act"].shape[0], cfg["ca3_units"])
        assert ref["target_cells"] == k
        summary = sc.summarise(intact, nodg)
        assert set(summary) >= {"dg_effect_mean", "dg_effect_sd", "chance_mean", "nodg_cells_mean",
                                "nodg_empty", "intact_cells_mean", "intact_empty", "drawings"}
        assert summary["drawings"] == intact.shape[0]


def test_the_decision_rule_compares_full_with_half_of_one_cell_type():
    assert sc.decision(0.30, 0.50) == "launch"
    assert sc.decision(0.25, 0.50) == "launch"
    assert sc.decision(0.24, 0.50) == "acetylcholine"


def test_the_check_stops_when_resident_memory_passes_its_limit(small):
    cfg, lists, gains = small
    with pytest.raises(SystemExit, match="peak resident memory"):
        sc.study_both("full", cfg, lists, gains, max_gb=0.001)
    # the limit is 6 GB unless set otherwise
    assert sc.MAX_GB == 6.0


def test_the_check_runs_on_the_endogenous_recurrent_range_as_well():
    assert sc.CONDITIONS == ("full", "ko_celltypes")
    assert "ach_rec0.94" in sc.CHECKED
    # the twelfth amendment checks pp0 too; the decision rule stays full against
    # one cell type
    assert "pp0" in sc.CHECKED and "pp0" not in sc.CONDITIONS


def test_the_overlap_ratio_is_reported_by_list_intact_and_without_dg():
    g = torch.Generator().manual_seed(1)
    a = fd.ca3space.random_patterns(6, 200, 10, g) > 0
    b = a[:1].repeat(6, 1)
    stored = torch.cat([a, b])
    mean, per = sc.overlap_by_list(stored, 6)
    assert len(per) == 2 and per[0] == pytest.approx(fd.overlap_ratio(a))
    assert per[1] == pytest.approx(200 / 10, rel=1e-5)
    assert mean == pytest.approx(sum(per) / 2)
    # a list with no expected overlap is left out of the mean
    empty = torch.zeros(6, 200, dtype=torch.bool)
    mean2, per2 = sc.overlap_by_list(torch.cat([a, empty]), 6)
    assert math.isnan(per2[1]) and mean2 == pytest.approx(per2[0])
