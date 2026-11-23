"""E10 sixteenth amendment: the plateau rule's time window."""

import importlib.util
from pathlib import Path

import pytest
import torch

from trisynapsnet.eval import foundations as fd

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e10_window", REPO / "scripts" / "e10_window.py")
wn = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wn)


def study(mode, p, n=8, d=4, seed=5):
    """Study W changes and the recall-side set for a small list."""
    g = torch.Generator().manual_seed(1)
    thorny = torch.ones(1, n, dtype=torch.bool)
    C = (torch.rand(n, n, generator=g) < 0.7) & ~torch.eye(n, dtype=torch.bool)
    s = dict(fd.SETTINGS["full"], event_f=0.0785, pp_f=None)
    stored = torch.zeros(d, n)
    for i in range(d):
        stored[i, torch.randperm(n, generator=g)[:4]] = 1
    idx = torch.arange(3).repeat(n, 1)
    act = torch.ones(d, 3, dtype=torch.bool)
    with wn.window_rule(p, mode):
        r = fd.StudyRecurrent(thorny, s, C[None])
        w0 = r.W.clone()
        for i in range(d):
            fd.StudyRecurrent.potentiate(r, 0, stored[i].nonzero().flatten(), event=i, f=0.0785,
                                         seed=seed)
        ps = fd.potentiated_set(stored, act, C, idx, s, seed)
    return (r.W[0] != w0[0]), ps["rec_set"]


@pytest.mark.parametrize("mode", ["none", "depotentiate", "potentiate"])
def test_study_and_recall_sets_agree(mode):
    for p in (0.3, 1.0):
        changed, rec_set = study(mode, p)
        assert torch.equal(changed, rec_set), (mode, p)


def test_the_window_changes_the_set_in_the_declared_direction():
    none = study("none", 1.0)[1].sum().item()
    dep = study("depotentiate", 1.0)[1].sum().item()
    pot = study("potentiate", 1.0)[1].sum().item()
    assert dep < none < pot


def test_rules_are_removed_after_an_error():
    keep = (fd.StudyRecurrent.potentiate, fd.perforant_hits, fd.potentiated_set)
    with pytest.raises(RuntimeError):
        with wn.window_rule(0.3, "depotentiate"):
            raise RuntimeError("stop")
    assert (fd.StudyRecurrent.potentiate, fd.perforant_hits, fd.potentiated_set) == keep
    assert wn.WINDOW["mode"] == "none" and not wn.STATE


def test_six_points():
    assert len(wn.POINTS) == 6 and len(set(wn.POINTS)) == 6
