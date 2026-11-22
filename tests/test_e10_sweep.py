"""E10 sweep (thirteenth amendment): the code scramble, the one-response inhibition, the cues and
the recall states it reads."""

import importlib.util
import json
from pathlib import Path

import pytest
import torch

from trisynapsnet.eval import foundations as fd

from test_e10_storage_check import small  # noqa: F401  (fixture)

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e10_sweep", REPO / "scripts" / "e10_sweep.py")
sw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sw)


def code(d=6, n=2000, on=124, seed=0):
    g = torch.Generator().manual_seed(seed)
    X = torch.zeros(d, n)
    hub = torch.randperm(n, generator=g)[:on]
    for i in range(d):
        own = torch.randperm(n, generator=g)[:on // 2]
        X[i, hub[:on // 2]] = 1.0
        X[i, own] = 1.0 + torch.rand(len(own), generator=g)
    return X


def test_a_share_of_one_is_the_code_and_smaller_shares_keep_its_values():
    X = code()
    assert torch.equal(sw.scramble(X, 1.0, 3), X)
    for share in (0.75, 0.5, 0.0):
        Y = sw.scramble(X, share, 3)
        assert torch.equal(Y.sort(dim=1).values, X.sort(dim=1).values)
        assert torch.equal(Y, sw.scramble(X, share, 3))
        assert not torch.equal(Y, X)
    assert torch.equal(sw.scramble(X, 0.5, 3), sw.scramble(X, 0.5, 3))
    assert not torch.equal(sw.scramble(X, 0.5, 3), sw.scramble(X, 0.5, 4))


def test_scrambling_lowers_the_overlap_toward_chance():
    X = code(d=40)
    r = [fd.overlap_ratio(sw.scramble(X, s, 1) > 0) for s in (1.0, 0.5, 0.0)]
    assert r[0] > r[1] > r[2]
    assert r[2] == pytest.approx(1.0, abs=0.15)


def test_the_similarity_score_matches_the_arithmetic():
    assert sw.similarity(6.64, 0.062) == pytest.approx(0.373, abs=0.002)
    assert sw.similarity(1.0, 0.062) == 0.0
    assert sw.similarity(1 / 0.062, 0.062) == pytest.approx(1.0)


def test_one_response_does_not_grow_with_the_inputs_and_is_removed_again():
    counts = torch.tensor([[0.0, 3.0, 5.0], [0.0, 0.0, 0.0]])
    thorny = torch.tensor([True, True, False])
    f = sw.group_inhibition(counts, 5.44, "even", thorny)
    assert torch.allclose(f, torch.tensor([[5.44, 5.44, 0.0], [0.0, 0.0, 0.0]]))
    assert fd.feedforward_inhibition is sw._original_ffi
    with sw.sweep_rules(sw.settings(9.6, 0.353)):
        assert fd.feedforward_inhibition is sw.group_inhibition
        assert sw.NAME in fd.SETTINGS
    assert fd.feedforward_inhibition is sw._original_ffi
    assert sw.NAME not in fd.SETTINGS


def test_the_rules_are_removed_after_an_error():
    with pytest.raises(RuntimeError):
        with sw.sweep_rules(sw.settings(9.6, 0.353)):
            raise RuntimeError("stop")
    assert fd.feedforward_inhibition is sw._original_ffi and sw.NAME not in fd.SETTINGS


def test_the_settings_enter_both_rates_and_drop_the_burst_ratio():
    s = sw.settings(9.6, 0.353)
    assert s["mossy"] == pytest.approx(9.6 / fd.RECURRENT_EPSP_MV)
    assert s["facilitation"] == (1.0, 1.0, 1.0)
    assert s["event_f"] == 0.353 and fd.perforant_fraction(s) == 0.353


def test_a_cue_drops_only_active_units():
    X = code()
    g = torch.Generator().manual_seed(1)
    assert torch.equal(sw.cue(X, 1.0, g), X)
    c = sw.cue(X, 0.5, g)
    assert ((c > 0).float().sum() / (X > 0).float().sum()).item() == pytest.approx(0.5, abs=0.1)
    assert torch.equal(c[X <= 0], X[X <= 0])


def test_the_gain_calibration_runs_at_a_point(small):  # noqa: F811
    cfg, lists, gains = small
    g = sw.set_gain(sw.settings(9.6, 0.353), cfg, lists, gains)
    assert g["gain"] > 0 and g["cells"] > 0


def test_the_merge_writes_one_row_per_point(tmp_path):
    d = {k: 0.5 for k in ("cells", "own", "others", "best", "active")}
    w = {"{}|{}|{}".format(a, b, c): dict(d) for a in ("learned", "none")
         for b in ("intact", "no_dg") for c in sw.KEEPS}
    point = {"mv": 9.6, "f": 0.353, "share": 0.5, "ec_ratio": 2.4, "ec_similarity": 0.09,
             "distinct": {"ratio": 2.0, "first": 1.9, "last": 2.2, "verdict": {"pass": True}},
             "rows": w}
    part = tmp_path / "a.json"
    part.write_text(json.dumps({"points": {"9.6:0.353:0.5": point}, "peak_rss_gb": 1.0}))
    args = sw.parser().parse_args(["--merge", str(part), "--out-json", str(tmp_path / "o.json"),
                                   "--out-md", str(tmp_path / "o.md")])
    sw.merge(args)
    text = (tmp_path / "o.md").read_text()
    assert text.count("| 9.6 |") == 1 and "pass" in text
