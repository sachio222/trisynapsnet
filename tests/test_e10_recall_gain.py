"""E10 twenty-second amendment: the recall gain set on the learned recall circuit."""

import contextlib
import importlib.util
from pathlib import Path

import pytest
import torch

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e10_recall_gain", REPO / "scripts" / "e10_recall_gain.py")
rg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rg)


def test_bisect_finds_the_target_on_a_falling_curve():
    g, m, ok = rg.bisect_gain(lambda x: 400.0 / (1.0 + x), 68.0)
    assert ok and m == pytest.approx(68.0, abs=1.0) and g == pytest.approx(400 / 68 - 1, rel=0.03)


def test_bisect_reports_a_floor_as_not_reached():
    g, m, ok = rg.bisect_gain(lambda x: max(683.0, 3400.0 / (1 + x)), 68.0)
    assert not ok and m == 683.0 and g > 1e4


def test_the_recall_gain_is_set_with_dentate_input_on_and_the_learned_weights(monkeypatch):
    seen = []

    class St:
        def __init__(self):
            self.gains = None

    def circuit(X, sd, cfg, gains, name, baseline, items=64):
        st = St()
        st.gains = gains
        return st, "pp{}".format(sd), "w{}".format(sd), X, sd * 1000

    def recall(mem, cues, name, st, arm, w):
        g = st.gains["ca3_recall"][name]["gain"]
        seen.append((arm, mem.pp, w, g))
        n = int(round(300.0 / (1.0 + g)))
        final = torch.zeros(cues.shape[0], 400)
        final[:, :n] = 1.0
        return None, final, None, None

    monkeypatch.setattr(rg, "learned_recall_circuit", circuit)
    monkeypatch.setattr(rg.fd, "recall", recall)
    out = rg.set_recall_gain({0: torch.ones(4, 3), 1: torch.ones(4, 3)}, {}, {"ca3": {}}, "_x", None, 68.0,
                             lambda ls: contextlib.nullcontext())
    assert out["reached"] and out["cells"] == pytest.approx(68.0, abs=1.0)
    assert {a for a, _, _, _ in seen} == {"intact"}
    assert {(p, w) for _, p, w, _ in seen} == {("pp0", "w0"), ("pp1", "w1")}
