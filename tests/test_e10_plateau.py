"""E10 fifteenth amendment: the one-shot plateau rule."""

import importlib.util
import json
from pathlib import Path

import pytest
import torch

from trisynapsnet.eval import foundations as fd

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e10_plateau", REPO / "scripts" / "e10_plateau.py")
pl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pl)


def test_plateau_draws_repeat_and_follow_p():
    with pl.plateau_rule(0.3):
        a = pl.plateau(7, 3, 5000)
        b = pl.plateau(7, 3, 5000)
        c = pl.plateau(7, 4, 5000)
    assert torch.equal(a, b) and not torch.equal(a, c)
    assert a.float().mean().item() == pytest.approx(0.3, abs=0.03)
    assert not pl.plateau(7, 3, 10).any()        # outside the rule p is 0


def test_rule_is_removed_after_an_error():
    keep = (fd.StudyRecurrent.potentiate, fd.perforant_hits, fd.potentiated_set)
    with pytest.raises(RuntimeError):
        with pl.plateau_rule(1.0):
            assert fd.potentiated_set is pl.potentiated_set
            raise RuntimeError("stop")
    assert (fd.StudyRecurrent.potentiate, fd.perforant_hits, fd.potentiated_set) == keep


def test_plateau_cells_take_every_eligible_input():
    eligible = torch.tensor([[True, False, True], [True, True, False]])
    with pl.plateau_rule(1.0):
        assert torch.equal(pl.hits(eligible, 0.0, 1, 0), eligible)
    with pl.plateau_rule(0.0):
        assert not pl.hits(eligible, 0.0, 1, 0).any()


def test_study_and_recall_sets_agree():
    """potentiate (study) and potentiated_set (the memory read at recall) switch the same pairs."""
    n = 6
    thorny = torch.ones(1, n, dtype=torch.bool)
    C = (~torch.eye(n, dtype=torch.bool))[None]
    s = dict(fd.SETTINGS["full"], event_f=0.0785, pp_f=None)
    stored = torch.zeros(2, n)
    stored[0, [0, 1, 2]] = 1
    stored[1, [2, 3, 4]] = 1
    idx = torch.arange(4).repeat(n, 1)
    act = torch.ones(2, 4, dtype=torch.bool)
    with pl.plateau_rule(0.5):
        r = fd.StudyRecurrent(thorny, s, C)
        before = r.W.clone()
        for i in range(2):
            pl.potentiate(r, 0, stored[i].nonzero().flatten(), event=i, f=0.0785, seed=11)
        changed = r.W[0] != before[0]
        ps = pl.potentiated_set(stored, act, C[0], idx, s, 11)
    assert torch.equal(changed, ps["rec_set"])


def test_twelve_points_and_merge(tmp_path):
    assert len(pl.POINTS) == 12 and len(set(pl.POINTS)) == 12
    keys = ["learned|no_dg_reset|1.0", "learned|no_dg_reset|0.75", "learned|no_dg_reset|0.5",
            "none|no_dg_reset|1.0", "learned|intact|0.5", "none|intact|0.5", "learned|intact|1.0"]
    r = {"p": 0.3, "share": 0.5, "ec_similarity": 0.09,
         "distinct": {"ratio": 1.5, "first": 1.4, "last": 1.6, "verdict": {"pass": True}},
         "rows": {k: {"best": 0.5, "own": 0.2, "others": 0.05, "active": 0.1} for k in keys}}
    part = tmp_path / "a.json"
    part.write_text(json.dumps({"points": {"x": r}, "peak_rss_gb": None}))
    pl.main(["--merge", str(part), "--out-json", str(tmp_path / "o.json"),
             "--out-md", str(tmp_path / "o.md")])
    assert "| 0.3 | 0.09 |" in (tmp_path / "o.md").read_text()
